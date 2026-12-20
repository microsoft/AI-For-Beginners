# Hollywood Heads Dataset ব্যবহার করে মাথা শনাক্তকরণ

ল্যাব অ্যাসাইনমেন্ট: [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## কাজ

ভিডিও নজরদারি ক্যামেরার স্ট্রিমে মানুষের সংখ্যা গণনা করা একটি গুরুত্বপূর্ণ কাজ, যা দোকানে আসা দর্শনার্থীর সংখ্যা, রেস্তোরাঁর ব্যস্ত সময় ইত্যাদি অনুমান করতে সাহায্য করে। এই কাজটি সমাধান করতে হলে, বিভিন্ন কোণ থেকে মানুষের মাথা শনাক্ত করতে পারা দরকার। মানুষের মাথা শনাক্ত করার জন্য অবজেক্ট ডিটেকশন মডেল প্রশিক্ষণ দিতে আমরা ব্যবহার করতে পারি [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ডেটাসেট

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) হলিউডের সিনেমার ২২৪,৭৪০টি ফ্রেমে চিহ্নিত ৩৬৯,৮৪৬টি মানুষের মাথা রয়েছে। এটি [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ফরম্যাটে দেওয়া হয়েছে, যেখানে প্রতিটি ছবির জন্য এমন একটি XML বর্ণনা ফাইলও রয়েছে:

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

এই ডেটাসেটে অবজেক্টের মাত্র একটি শ্রেণি রয়েছে `head`, এবং প্রতিটি মাথার জন্য আপনি বাউন্ডিং বক্সের স্থানাঙ্ক পাবেন। আপনি Python লাইব্রেরি ব্যবহার করে XML পার্স করতে পারেন, অথবা সরাসরি PASCAL VOC ফরম্যাট নিয়ে কাজ করতে ব্যবহার করতে পারেন [এই লাইব্রেরিটি](https://pypi.org/project/pascal-voc/) .

## অবজেক্ট ডিটেকশন প্রশিক্ষণ 

নিচের যেকোনো একটি উপায়ে আপনি অবজেক্ট ডিটেকশন মডেল প্রশিক্ষণ দিতে পারেন:

* এর উদাহরণ ব্যবহার করে [Keras টিউটোরিয়াল](https://keras.io/examples/vision/retinanet/) RetinaNet মডেল প্রশিক্ষণ দিতে।
* ব্যবহার করে [torchvision RetinaNet মডেল](https://pytorch.org/vision/stable/models/retinanet.html).
* Torchvision থেকে প্রি-ট্রেইন করা ডিটেক্টর ফাইন-টিউন করতে, যেমন বর্ণনা করা হয়েছে [TorchVision অবজেক্ট ডিটেকশন ফাইন-টিউনিং টিউটোরিয়ালে](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) নোটবুকে প্রি-ট্রেইন করা ডিটেক্টর লোড ও চালানোর পদ্ধতি দেখানো হয়েছে।

Azure Custom Vision-ও একটি ক্লাউড বিকল্প ছিল, তবে Microsoft ২৫ সেপ্টেম্বর, ২০২৮ তারিখে এটি বন্ধ করে দেবে। দেখে নিন [মাইগ্রেশনের নির্দেশিকা](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) যদি আপনি ইতিমধ্যে এটি ব্যবহার করে থাকেন। উপরের স্থানীয় পদ্ধতিগুলোর জন্য ক্লাউড সাবস্ক্রিপশনের প্রয়োজন নেই।

## মূল কথা

শিল্পক্ষেত্রে প্রায়ই অবজেক্ট ডিটেকশন প্রয়োজন হয়। এটি কীভাবে কাজ করে তা বুঝলে নিজের ডেটার জন্য মডেল মূল্যায়ন ও প্রশিক্ষণ দিতে সুবিধা হয়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->