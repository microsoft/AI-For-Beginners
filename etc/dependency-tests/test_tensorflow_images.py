"""Offline runtime checks for the TensorFlow and image dependency stack."""

import os
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("CUDA_VISIBLE_DEVICES", "-1")
os.environ.setdefault("TF_NUM_INTEROP_THREADS", "1")
os.environ.setdefault("TF_NUM_INTRAOP_THREADS", "1")
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

import imageio.v3 as iio
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import tensorflow as tf
import tensorflow_datasets as tfds
import tensorflow_text as text
import tf_keras
from skimage.io import imread
from skimage.transform import resize
from tensorboard.backend.event_processing.event_accumulator import EventAccumulator


class DependencyRuntimeTests(unittest.TestCase):
    def test_numpy_arrow_parquet_round_trip(self):
        table = pa.table({"value": np.array([1., 2., 3.]), "text": ["a", "b", "c"]})
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.parquet"
            pq.write_table(table, path)
            self.assertTrue(pq.read_table(path).equals(table))

    def test_image_read_resize_and_mask_labels(self):
        image = np.zeros((8, 8, 3), dtype=np.uint8)
        image[2:6, 2:6] = [220, 100, 40]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "image.png"
            iio.imwrite(path, image)
            decoded = imread(path)
            np.testing.assert_array_equal(decoded, image)
            resized = resize(decoded, (16, 16), preserve_range=True)
            self.assertEqual(resized.shape, (16, 16, 3))
            self.assertTrue(np.isfinite(resized).all())
            mask = (decoded[..., 0] > 0).astype(np.uint8)
            enlarged = resize(mask, (16, 16), order=0, preserve_range=True,
                              anti_aliasing=False)
            np.testing.assert_array_equal(np.unique(enlarged), [0, 1])
            self.assertEqual(int(enlarged.sum()), int(mask.sum()) * 4)

    def test_tfds_preparation_training_and_keras_round_trip(self):
        class LocalText(tfds.core.GeneratorBasedBuilder):
            VERSION = tfds.core.Version("1.0.0")

            def _info(self):
                return tfds.core.DatasetInfo(
                    builder=self,
                    features=tfds.features.FeaturesDict({
                        "text": tfds.features.Text(),
                        "label": tfds.features.ClassLabel(names=["negative", "positive"]),
                    }),
                    supervised_keys=("text", "label"),
                )

            def _split_generators(self, dl_manager):
                return {tfds.Split.TRAIN: self._generate_examples()}

            def _generate_examples(self):
                for index, (sentence, label) in enumerate([
                    ("helpful neural network", 1), ("good prediction", 1),
                    ("bad prediction", 0), ("unhelpful result", 0),
                ]):
                    yield index, {"text": sentence, "label": label}

        tf.keras.utils.set_random_seed(42)
        with tempfile.TemporaryDirectory() as directory:
            builder = LocalText(data_dir=directory)
            builder.download_and_prepare(
                download_config=tfds.download.DownloadConfig(try_download_gcs=False)
            )
            dataset = builder.as_dataset(split="train", as_supervised=True)
            options = tf.data.Options()
            options.threading.private_threadpool_size = 1
            dataset = dataset.with_options(options)
            examples, labels = next(iter(dataset.batch(4)))
            vectorizer = tf.keras.layers.TextVectorization(
                max_tokens=32, output_sequence_length=5
            )
            vectorizer.adapt(examples)
            model = tf.keras.Sequential([
                tf.keras.Input(shape=(), dtype=tf.string),
                vectorizer,
                tf.keras.layers.Embedding(32, 4),
                tf.keras.layers.GlobalAveragePooling1D(),
                tf.keras.layers.Dense(2, activation="softmax"),
            ])
            model.compile(optimizer="adam", loss="sparse_categorical_crossentropy")
            for _ in range(3):
                self.assertTrue(np.isfinite(model.train_on_batch(examples, labels)))
            before = model(examples, training=False).numpy()
            model_path = Path(directory) / "classifier.keras"
            model.save(model_path)
            restored = tf.keras.models.load_model(model_path)
            np.testing.assert_allclose(
                restored(examples, training=False).numpy(), before, rtol=1e-6
            )
            self.assertEqual(before.shape, (4, 2))
            np.testing.assert_allclose(before.sum(axis=1), 1, atol=1e-6)

    def test_text_tokenizer_and_legacy_keras_saved_model(self):
        tokens = text.WhitespaceTokenizer().tokenize(
            tf.constant(["neural networks", "text"])
        )
        self.assertEqual(tokens.to_list(), [[b"neural", b"networks"], [b"text"]])

        with tempfile.TemporaryDirectory() as directory:
            model = tf_keras.Sequential([
                tf_keras.Input(shape=(3,)),
                tf_keras.layers.Dense(1, kernel_initializer="ones", use_bias=False),
            ])
            values = tf.constant([[1., 2., 3.], [2., 3., 4.]])
            model.compile(optimizer="sgd", loss="mse")
            targets = tf.constant([[3.], [4.]])
            self.assertTrue(np.isfinite(model.train_on_batch(values, targets)))
            before = model(values, training=False).numpy()
            path = Path(directory) / "legacy.keras"
            model.save(path)
            restored = tf_keras.models.load_model(path)
            np.testing.assert_allclose(
                restored(values, training=False).numpy(), before, rtol=1e-6
            )

    def test_tensorboard_event_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            writer = tf.summary.create_file_writer(directory)
            with writer.as_default():
                tf.summary.scalar("loss", 0.25, step=1)
            writer.close()
            events = EventAccumulator(directory).Reload()
            summaries = events.Tensors("loss")
            self.assertEqual(len(summaries), 1)
            self.assertEqual(summaries[0].step, 1)
            self.assertAlmostEqual(float(tf.make_ndarray(summaries[0].tensor_proto)), 0.25)


if __name__ == "__main__":
    unittest.main()
