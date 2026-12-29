Last updated: 2026-12-06

# مكتبة f5_icontrol_rest للغة APL

مكتبة icontrol للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `icontrol`.

## التثبيت

```
عمار مكتبة تحميل f5_icontrol_rest
```

أو من داخل مشروعك:

```apl
استورد icontrol
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `icontrol`، فلازم تكون متسطبة:

```
pip install f5-icontrol-rest
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 23، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكونترول_اوثتوكين_ي_كونترول_REST_توكين_اوث` | `icontrol.authtoken.iControlRESTTokenAuth` | دالة |
| `يكونترول_اوثتوكين_ي_كونترول_REST_توكين_اوث_جلب_اوث_بروفيديرس` | `icontrol.authtoken.iControlRESTTokenAuth.get_auth_providers` | دالة |
| `يكونترول_اوثتوكين_ي_كونترول_REST_توكين_اوث_جلب_جديد_توكين` | `icontrol.authtoken.iControlRESTTokenAuth.get_new_token` | دالة |
| `يكونترول_سيسيون_جلب_ريكويست_ارجس` | `icontrol.session.get_request_args` | دالة |
| `يكونترول_سيسيون_جلب_سيند_ارجس` | `icontrol.session.get_send_args` | دالة |
| `يكونترول_سيسيون_جينيرات_بيجيب_وري` | `icontrol.session.generate_bigip_uri` | دالة |
| `يكونترول_سيسيون_ديبوج_بريباريد_ريكويست` | `icontrol.session.debug_prepared_request` | دالة |
| `يكونترول_سيسيون_ديكورات_HTTP_فيرب_ميثود` | `icontrol.session.decorate_HTTP_verb_method` | دالة |
| `يكونترول_سيسيون_ي_كونترول_REST_سيسيون` | `icontrol.session.iControlRESTSession` | دالة |
| `يكونترول_سيسيون_ي_كونترول_REST_سيسيون_ألحق_وسير_اجينت` | `icontrol.session.iControlRESTSession.append_user_agent` | دالة |
| `يكونترول_سيسيون_ي_كونترول_REST_سيسيون_احذف` | `icontrol.session.iControlRESTSession.delete` | دالة |
| `يكونترول_سيسيون_ي_كونترول_REST_سيسيون_باتش` | `icontrol.session.iControlRESTSession.patch` | دالة |
| `يكونترول_سيسيون_ي_كونترول_REST_سيسيون_بوت` | `icontrol.session.iControlRESTSession.put` | دالة |
| `يكونترول_سيسيون_ي_كونترول_REST_سيسيون_بوست` | `icontrol.session.iControlRESTSession.post` | دالة |
| `يكونترول_سيسيون_ي_كونترول_REST_سيسيون_جلب` | `icontrol.session.iControlRESTSession.get` | دالة |
| `يكونترول_يكسيبتيونس_بيج_IP_ينفاليد_URL` | `icontrol.exceptions.BigIPInvalidURL` | دالة |
| `يكونترول_يكسيبتيونس_ي_كونترول_ونيكسبيكتيد_HTTP_خطأ` | `icontrol.exceptions.iControlUnexpectedHTTPError` | دالة |
| `يكونترول_يكسيبتيونس_ينفاليد_URI_كومبونينت_جزء` | `icontrol.exceptions.InvalidURIComponentPart` | دالة |
| `يكونترول_يكسيبتيونس_ينفاليد_بريفيكس_كوليكتيون` | `icontrol.exceptions.InvalidPrefixCollection` | دالة |
| `يكونترول_يكسيبتيونس_ينفاليد_بيج_IP_يكروري` | `icontrol.exceptions.InvalidBigIP_ICRURI` | دالة |
| `يكونترول_يكسيبتيونس_ينفاليد_ستشيم` | `icontrol.exceptions.InvalidScheme` | دالة |
| `يكونترول_يكسيبتيونس_ينفاليد_سوفيكس_كوليكتيون` | `icontrol.exceptions.InvalidSuffixCollection` | دالة |
| `يكونترول_يكسيبتيونس_ينفاليد_ينستانك_اسم_ور_فولدير` | `icontrol.exceptions.InvalidInstanceNameOrFolder` | دالة |
