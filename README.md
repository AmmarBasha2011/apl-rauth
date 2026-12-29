Last updated: 2026-12-04

# مكتبة rauth للغة APL

مكتبة rauth للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rauth`.

## التثبيت

```
عمار مكتبة تحميل rauth
```

أو من داخل مشروعك:

```apl
استورد rauth
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rauth`، فلازم تكون متسطبة:

```
pip install rauth
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 45، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `راوث_سيرفيك_O_اوث_1_سيرفيك` | `rauth.service.OAuth1Service` | دالة |
| `راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_اكسيس_توكين` | `rauth.service.OAuth1Service.get_access_token` | دالة |
| `راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_اوث_سيسيون` | `rauth.service.OAuth1Service.get_auth_session` | دالة |
| `راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_اوثوريز_ورل` | `rauth.service.OAuth1Service.get_authorize_url` | دالة |
| `راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_راو_اكسيس_توكين` | `rauth.service.OAuth1Service.get_raw_access_token` | دالة |
| `راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_راو_ريكويست_توكين` | `rauth.service.OAuth1Service.get_raw_request_token` | دالة |
| `راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_ريكويست_توكين` | `rauth.service.OAuth1Service.get_request_token` | دالة |
| `راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_سيسيون` | `rauth.service.OAuth1Service.get_session` | دالة |
| `راوث_سيرفيك_O_اوث_2_سيرفيك` | `rauth.service.OAuth2Service` | دالة |
| `راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_اكسيس_توكين` | `rauth.service.OAuth2Service.get_access_token` | دالة |
| `راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_اوث_سيسيون` | `rauth.service.OAuth2Service.get_auth_session` | دالة |
| `راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_اوثوريز_ورل` | `rauth.service.OAuth2Service.get_authorize_url` | دالة |
| `راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_راو_اكسيس_توكين` | `rauth.service.OAuth2Service.get_raw_access_token` | دالة |
| `راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_سيسيون` | `rauth.service.OAuth2Service.get_session` | دالة |
| `راوث_سيرفيك_بروسيس_توكين_ريكويست` | `rauth.service.process_token_request` | دالة |
| `راوث_سيرفيك_سيرفيك` | `rauth.service.Service` | دالة |
| `راوث_سيرفيك_وفلي_سيرفيك` | `rauth.service.OflyService` | دالة |
| `راوث_سيرفيك_وفلي_سيرفيك_جلب_اوث_سيسيون` | `rauth.service.OflyService.get_auth_session` | دالة |
| `راوث_سيرفيك_وفلي_سيرفيك_جلب_اوثوريز_ورل` | `rauth.service.OflyService.get_authorize_url` | دالة |
| `راوث_سيرفيك_وفلي_سيرفيك_جلب_سيسيون` | `rauth.service.OflyService.get_session` | دالة |
| `راوث_سيسيون_O_اوث_1_سيسيون` | `rauth.session.OAuth1Session` | دالة |
| `راوث_سيسيون_O_اوث_1_سيسيون_ريكويست` | `rauth.session.OAuth1Session.request` | دالة |
| `راوث_سيسيون_O_اوث_2_سيسيون` | `rauth.session.OAuth2Session` | دالة |
| `راوث_سيسيون_O_اوث_2_سيسيون_ريكويست` | `rauth.session.OAuth2Session.request` | دالة |
| `راوث_سيسيون_راوث_سيسيون` | `rauth.session.RauthSession` | دالة |
| `راوث_سيسيون_وفلي_سيسيون` | `rauth.session.OflySession` | دالة |
| `راوث_سيسيون_وفلي_سيسيون_ريكويست` | `rauth.session.OflySession.request` | دالة |
| `راوث_سيسيون_وفلي_سيسيون_سيجن` | `rauth.session.OflySession.sign` | دالة |
| `راوث_كومبات_هل_باسيسترينج` | `rauth.compat.is_basestring` | دالة |
| `راوث_كومبات_يتيريتيمس` | `rauth.compat.iteritems` | دالة |
| `راوث_وتيلس_O_اوث_1_اوث` | `rauth.utils.OAuth1Auth` | دالة |
| `راوث_وتيلس_O_اوث_2_اوث` | `rauth.utils.OAuth2Auth` | دالة |
| `راوث_وتيلس_ابسولوت_ورل` | `rauth.utils.absolute_url` | دالة |
| `راوث_وتيلس_بارس_وتف_8_قسل` | `rauth.utils.parse_utf8_qsl` | دالة |
| `راوث_وتيلس_جلب_مرتب_بارامس` | `rauth.utils.get_sorted_params` | دالة |
| `راوث_وتيلس_كاس_ينسينسيتيف_قاموس` | `rauth.utils.CaseInsensitiveDict` | دالة |
| `راوث_وتيلس_كاس_ينسينسيتيف_قاموس_حدّث` | `rauth.utils.CaseInsensitiveDict.update` | دالة |
| `راوث_وتيلس_كاس_ينسينسيتيف_قاموس_ضبط_افتراضي` | `rauth.utils.CaseInsensitiveDict.setdefault` | دالة |
| `راوث_وث_بلينتيكست_سيجناتور` | `rauth.oauth.PlaintextSignature` | دالة |
| `راوث_وث_بلينتيكست_سيجناتور_سيجن` | `rauth.oauth.PlaintextSignature.sign` | دالة |
| `راوث_وث_رسا_شا_1_سيجناتور` | `rauth.oauth.RsaSha1Signature` | دالة |
| `راوث_وث_رسا_شا_1_سيجناتور_سيجن` | `rauth.oauth.RsaSha1Signature.sign` | دالة |
| `راوث_وث_سيجناتور_ميثود` | `rauth.oauth.SignatureMethod` | دالة |
| `راوث_وث_هماك_شا_1_سيجناتور` | `rauth.oauth.HmacSha1Signature` | دالة |
| `راوث_وث_هماك_شا_1_سيجناتور_سيجن` | `rauth.oauth.HmacSha1Signature.sign` | دالة |
| `راوث_سيرفيك_بروسيس_TOKEN_ERROR` | `rauth.service.PROCESS_TOKEN_ERROR` | ثابت |
| `راوث_سيسيون_FORM_ورلينكوديد` | `rauth.session.FORM_URLENCODED` | ثابت |
| `راوث_سيسيون_OFLY_افتراضي_مهلة` | `rauth.session.OFLY_DEFAULT_TIMEOUT` | ثابت |
| `راوث_سيسيون_O_اوث_1_سيسيون_فيرسيون` | `rauth.session.OAuth1Session.VERSION` | ثابت |
| `راوث_سيسيون_وث1_افتراضي_مهلة` | `rauth.session.OAUTH1_DEFAULT_TIMEOUT` | ثابت |
| `راوث_سيسيون_وث2_افتراضي_مهلة` | `rauth.session.OAUTH2_DEFAULT_TIMEOUT` | ثابت |
| `راوث_وتيلس_FORM_ورلينكوديد` | `rauth.utils.FORM_URLENCODED` | ثابت |
| `راوث_وث_FORM_ورلينكوديد` | `rauth.oauth.FORM_URLENCODED` | ثابت |
| `راوث_وث_بلينتيكست_سيجناتور_NAME` | `rauth.oauth.PlaintextSignature.NAME` | ثابت |
| `راوث_وث_رسا_شا_1_سيجناتور_NAME` | `rauth.oauth.RsaSha1Signature.NAME` | ثابت |
| `راوث_وث_هماك_شا_1_سيجناتور_NAME` | `rauth.oauth.HmacSha1Signature.NAME` | ثابت |
