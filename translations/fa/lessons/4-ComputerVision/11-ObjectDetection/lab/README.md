# تشخیص سر با استفاده از مجموعه‌دادهٔ Hollywood Heads

تکلیف آزمایشگاهی از [برنامهٔ درسی هوش مصنوعی برای مبتدیان](https://github.com/microsoft/ai-for-beginners).

## وظیفه

شمارش تعداد افراد در جریان ویدئویی دوربین نظارتی، وظیفه‌ای مهم است که به ما امکان می‌دهد تعداد بازدیدکنندگان یک فروشگاه، ساعات شلوغی یک رستوران و مواردی از این دست را تخمین بزنیم. برای انجام این کار، باید بتوانیم سر انسان‌ها را از زاویه‌های مختلف تشخیص دهیم. برای آموزش یک مدل تشخیص اشیا به‌منظور شناسایی سر انسان‌ها، می‌توانیم از [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## مجموعه‌داده

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) شامل ۳۶۹٬۸۴۶ سر انسان است که در ۲۲۴٬۷۴۰ فریم از فیلم‌های هالیوودی حاشیه‌نویسی شده‌اند. این مجموعه‌داده با قالب [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ارائه شده است؛ در این قالب، برای هر تصویر یک فایل توصیف XML نیز وجود دارد که به این شکل است:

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

در این مجموعه‌داده فقط یک کلاس از اشیا وجود دارد `head`، و برای هر سر، مختصات کادر مرزی را دریافت می‌کنید. می‌توانید XML را با استفاده از کتابخانه‌های پایتون تجزیه کنید، یا از [این کتابخانه](https://pypi.org/project/pascal-voc/) برای کار مستقیم با قالب PASCAL VOC استفاده کنید.

## آموزش تشخیص اشیا 

می‌توانید با یکی از روش‌های زیر یک مدل تشخیص اشیا آموزش دهید:

* استفاده از نمونهٔ موجود در [آموزش Keras](https://keras.io/examples/vision/retinanet/) برای آموزش مدل RetinaNet.
* استفاده از [مدل RetinaNet در torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* تنظیم دقیق یک آشکارساز ازپیش‌آموزش‌دیده از torchvision، همان‌طور که در آموزش [تنظیم دقیق تشخیص اشیا در TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)شرح داده شده است. نوت‌بوک [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) نحوهٔ بارگیری و اجرای یک آشکارساز ازپیش‌آموزش‌دیده را نشان می‌دهد.

Azure Custom Vision گزینهٔ ابری دیگری بود، اما مایکروسافت آن را در ۲۵ سپتامبر ۲۰۲۸ بازنشسته خواهد کرد. اگر هم‌اکنون از آن استفاده می‌کنید، راهنمای [مهاجرت](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) را ببینید. روش‌های محلی بالا به اشتراک ابری نیاز ندارند.

## نکتهٔ پایانی

تشخیص اشیا اغلب در صنعت موردنیاز است. درک نحوهٔ کار آن به شما کمک می‌کند مدل‌ها را ارزیابی کنید و برای داده‌های خودتان آموزش دهید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->