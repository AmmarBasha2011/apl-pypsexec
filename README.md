# مكتبة pypsexec للغة APL

مكتبة pypsexec للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pypsexec`.

## التثبيت

```
عمار مكتبة تحميل pypsexec
```

أو من داخل مشروعك:

```apl
استورد pypsexec
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pypsexec`، فلازم تكون متسطبة:

```
pip install pypsexec
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 17، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبسيكسيك_بيب_اوتبوت_بيب` | `pypsexec.pipe.OutputPipe` | دالة |
| `بيبسيكسيك_بيب_اوتبوت_بيب_بايتات` | `pypsexec.pipe.OutputPipeBytes` | دالة |
| `بيبسيكسيك_بيب_اوتبوت_بيب_بايتات_جلب_اوتبوت` | `pypsexec.pipe.OutputPipeBytes.get_output` | دالة |
| `بيبسيكسيك_بيب_اوتبوت_بيب_بايتات_هاندل_اوتبوت` | `pypsexec.pipe.OutputPipeBytes.handle_output` | دالة |
| `بيبسيكسيك_بيب_اوتبوت_بيب_جلب_اوتبوت` | `pypsexec.pipe.OutputPipe.get_output` | دالة |
| `بيبسيكسيك_بيب_اوتبوت_بيب_هاندل_اوتبوت` | `pypsexec.pipe.OutputPipe.handle_output` | دالة |
| `بيبسيكسيك_كلينت_كلينت` | `pypsexec.client.Client` | دالة |
| `بيبسيكسيك_كلينت_كلينت_إنشاء_سيرفيك` | `pypsexec.client.Client.create_service` | دالة |
| `بيبسيكسيك_كلينت_كلينت_احذف_سيرفيك` | `pypsexec.client.Client.remove_service` | دالة |
| `بيبسيكسيك_كلينت_كلينت_ديسكونيكت` | `pypsexec.client.Client.disconnect` | دالة |
| `بيبسيكسيك_كلينت_كلينت_شغّل_يكسيكوتابل` | `pypsexec.client.Client.run_executable` | دالة |
| `بيبسيكسيك_كلينت_كلينت_كلينوب` | `pypsexec.client.Client.cleanup` | دالة |
| `بيبسيكسيك_كلينت_كلينت_كونيكت` | `pypsexec.client.Client.connect` | دالة |
| `بيبسيكسيك_يكسيبتيونس_PA_يكسيك_استثناء` | `pypsexec.exceptions.PAExecException` | دالة |
| `بيبسيكسيك_يكسيبتيونس_PDU_استثناء` | `pypsexec.exceptions.PDUException` | دالة |
| `بيبسيكسيك_يكسيبتيونس_SCMR_استثناء` | `pypsexec.exceptions.SCMRException` | دالة |
| `بيبسيكسيك_يكسيبتيونس_بيبسيكسيك_استثناء` | `pypsexec.exceptions.PypsexecException` | دالة |
