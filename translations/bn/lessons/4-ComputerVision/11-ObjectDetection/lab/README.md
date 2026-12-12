# Hollywood Heads Dataset ব্যবহার করে মাথা শনাক্তকরণ

ল্যাব অ্যাসাইনমেন্ট [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## কাজ

ভিডিও নজরদারি ক্যামেরার স্ট্রিমে মানুষের সংখ্যা গণনা করা একটি গুরুত্বপূর্ণ কাজ, যা আমাদের দোকানে দর্শনার্থীর সংখ্যা, রেস্তোরাঁর ব্যস্ত সময় ইত্যাদি অনুমান করতে সাহায্য করে। এই কাজটি সমাধান করতে হলে, আমাদের বিভিন্ন কোণ থেকে মানুষের মাথা শনাক্ত করতে সক্ষম হতে হবে। মানুষের মাথা শনাক্ত করার জন্য অবজেক্ট ডিটেকশন মডেল প্রশিক্ষণ দিতে আমরা ব্যবহার করতে পারি [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ডেটাসেট

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) -এ হলিউডের সিনেমার ২২৪,৭৪০টি ফ্রেমে চিহ্নিত ৩৬৯,৮৪৬টি মানুষের মাথা রয়েছে। এটি [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ফরম্যাটে দেওয়া হয়েছে, যেখানে প্রতিটি ছবির জন্য এই ধরনের একটি XML বিবরণ ফাইলও রয়েছে:

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

এই ডেটাসেটে অবজেক্টের মাত্র একটি শ্রেণি রয়েছে `head`, এবং প্রতিটি মাথার জন্য আপনি বাউন্ডিং বক্সের স্থানাঙ্ক পাবেন। আপনি Python লাইব্রেরি ব্যবহার করে XML পার্স করতে পারেন, অথবা সরাসরি PASCAL VOC ফরম্যাট নিয়ে কাজ করতে ব্যবহার করতে পারেন [এই লাইব্রেরি](https://pypi.org/project/pascal-voc/) .

## অবজেক্ট ডিটেকশন প্রশিক্ষণ 

নিচের যেকোনো একটি উপায়ে আপনি অবজেক্ট ডিটেকশন মডেল প্রশিক্ষণ দিতে পারেন:

* ব্যবহার করে [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) এবং ক্লাউডে প্রোগ্রামগতভাবে মডেলটি প্রশিক্ষণ দিতে এর Python API ব্যবহার করে। Custom Vision মডেল প্রশিক্ষণের জন্য কয়েকশোর বেশি ছবি ব্যবহার করতে পারবে না, তাই আপনাকে ডেটাসেটের আকার সীমিত করতে হতে পারে।
* থেকে উদাহরণ ব্যবহার করে [Keras টিউটোরিয়াল](https://keras.io/examples/vision/retinanet/) RetinaNet মডেল প্রশিক্ষণ দিতে।
* ব্যবহার করে [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision-এর অন্তর্নির্মিত মডিউল।
* torchvision থেকে আগে থেকে প্রশিক্ষিত একটি ডিটেক্টর ফাইন-টিউন করা, যেমনটি বর্ণনা করা হয়েছে [TorchVision Object Detection Finetuning টিউটোরিয়ালে](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). ডেটাসেটের একটি ছোট অংশে ভালো ফল পাওয়ার এটিই দ্রুততম উপায়; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) নোটবুকে এমন একটি ডিটেক্টর কীভাবে লোড ও চালাতে হয় তা দেখানো হয়েছে।

## মূল কথা

শিল্পক্ষেত্রে অবজেক্ট ডিটেকশন প্রায়ই প্রয়োজন হয়। অবজেক্ট ডিটেকশন করার জন্য ব্যবহার করা যায় এমন কিছু পরিষেবা থাকলেও (যেমন [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), অবজেক্ট ডিটেকশন কীভাবে কাজ করে তা বোঝা এবং নিজের মডেল প্রশিক্ষণ দিতে পারা গুরুত্বপূর্ণ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->