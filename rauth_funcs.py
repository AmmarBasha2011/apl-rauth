"""مولّد تلقائياً — مكتبة rauth لـ APL.

مكتبة rauth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rauth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAUTH_FUNCS = {
    "راوث_سيرفيك_O_اوث_1_سيرفيك": "rauth.service.OAuth1Service",
    "راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_اكسيس_توكين": "rauth.service.OAuth1Service.get_access_token",
    "راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_اوث_سيسيون": "rauth.service.OAuth1Service.get_auth_session",
    "راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_اوثوريز_ورل": "rauth.service.OAuth1Service.get_authorize_url",
    "راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_راو_اكسيس_توكين": "rauth.service.OAuth1Service.get_raw_access_token",
    "راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_راو_ريكويست_توكين": "rauth.service.OAuth1Service.get_raw_request_token",
    "راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_ريكويست_توكين": "rauth.service.OAuth1Service.get_request_token",
    "راوث_سيرفيك_O_اوث_1_سيرفيك_جلب_سيسيون": "rauth.service.OAuth1Service.get_session",
    "راوث_سيرفيك_O_اوث_2_سيرفيك": "rauth.service.OAuth2Service",
    "راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_اكسيس_توكين": "rauth.service.OAuth2Service.get_access_token",
    "راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_اوث_سيسيون": "rauth.service.OAuth2Service.get_auth_session",
    "راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_اوثوريز_ورل": "rauth.service.OAuth2Service.get_authorize_url",
    "راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_راو_اكسيس_توكين": "rauth.service.OAuth2Service.get_raw_access_token",
    "راوث_سيرفيك_O_اوث_2_سيرفيك_جلب_سيسيون": "rauth.service.OAuth2Service.get_session",
    "راوث_سيرفيك_بروسيس_توكين_ريكويست": "rauth.service.process_token_request",
    "راوث_سيرفيك_سيرفيك": "rauth.service.Service",
    "راوث_سيرفيك_وفلي_سيرفيك": "rauth.service.OflyService",
    "راوث_سيرفيك_وفلي_سيرفيك_جلب_اوث_سيسيون": "rauth.service.OflyService.get_auth_session",
    "راوث_سيرفيك_وفلي_سيرفيك_جلب_اوثوريز_ورل": "rauth.service.OflyService.get_authorize_url",
    "راوث_سيرفيك_وفلي_سيرفيك_جلب_سيسيون": "rauth.service.OflyService.get_session",
    "راوث_سيسيون_O_اوث_1_سيسيون": "rauth.session.OAuth1Session",
    "راوث_سيسيون_O_اوث_1_سيسيون_ريكويست": "rauth.session.OAuth1Session.request",
    "راوث_سيسيون_O_اوث_2_سيسيون": "rauth.session.OAuth2Session",
    "راوث_سيسيون_O_اوث_2_سيسيون_ريكويست": "rauth.session.OAuth2Session.request",
    "راوث_سيسيون_راوث_سيسيون": "rauth.session.RauthSession",
    "راوث_سيسيون_وفلي_سيسيون": "rauth.session.OflySession",
    "راوث_سيسيون_وفلي_سيسيون_ريكويست": "rauth.session.OflySession.request",
    "راوث_سيسيون_وفلي_سيسيون_سيجن": "rauth.session.OflySession.sign",
    "راوث_كومبات_هل_باسيسترينج": "rauth.compat.is_basestring",
    "راوث_كومبات_يتيريتيمس": "rauth.compat.iteritems",
    "راوث_وتيلس_O_اوث_1_اوث": "rauth.utils.OAuth1Auth",
    "راوث_وتيلس_O_اوث_2_اوث": "rauth.utils.OAuth2Auth",
    "راوث_وتيلس_ابسولوت_ورل": "rauth.utils.absolute_url",
    "راوث_وتيلس_بارس_وتف_8_قسل": "rauth.utils.parse_utf8_qsl",
    "راوث_وتيلس_جلب_مرتب_بارامس": "rauth.utils.get_sorted_params",
    "راوث_وتيلس_كاس_ينسينسيتيف_قاموس": "rauth.utils.CaseInsensitiveDict",
    "راوث_وتيلس_كاس_ينسينسيتيف_قاموس_حدّث": "rauth.utils.CaseInsensitiveDict.update",
    "راوث_وتيلس_كاس_ينسينسيتيف_قاموس_ضبط_افتراضي": "rauth.utils.CaseInsensitiveDict.setdefault",
    "راوث_وث_بلينتيكست_سيجناتور": "rauth.oauth.PlaintextSignature",
    "راوث_وث_بلينتيكست_سيجناتور_سيجن": "rauth.oauth.PlaintextSignature.sign",
    "راوث_وث_رسا_شا_1_سيجناتور": "rauth.oauth.RsaSha1Signature",
    "راوث_وث_رسا_شا_1_سيجناتور_سيجن": "rauth.oauth.RsaSha1Signature.sign",
    "راوث_وث_سيجناتور_ميثود": "rauth.oauth.SignatureMethod",
    "راوث_وث_هماك_شا_1_سيجناتور": "rauth.oauth.HmacSha1Signature",
    "راوث_وث_هماك_شا_1_سيجناتور_سيجن": "rauth.oauth.HmacSha1Signature.sign",
}

RAUTH_CONSTS = {
    "راوث_سيرفيك_بروسيس_TOKEN_ERROR": "rauth.service.PROCESS_TOKEN_ERROR",
    "راوث_سيسيون_FORM_ورلينكوديد": "rauth.session.FORM_URLENCODED",
    "راوث_سيسيون_OFLY_افتراضي_مهلة": "rauth.session.OFLY_DEFAULT_TIMEOUT",
    "راوث_سيسيون_O_اوث_1_سيسيون_فيرسيون": "rauth.session.OAuth1Session.VERSION",
    "راوث_سيسيون_وث1_افتراضي_مهلة": "rauth.session.OAUTH1_DEFAULT_TIMEOUT",
    "راوث_سيسيون_وث2_افتراضي_مهلة": "rauth.session.OAUTH2_DEFAULT_TIMEOUT",
    "راوث_وتيلس_FORM_ورلينكوديد": "rauth.utils.FORM_URLENCODED",
    "راوث_وث_FORM_ورلينكوديد": "rauth.oauth.FORM_URLENCODED",
    "راوث_وث_بلينتيكست_سيجناتور_NAME": "rauth.oauth.PlaintextSignature.NAME",
    "راوث_وث_رسا_شا_1_سيجناتور_NAME": "rauth.oauth.RsaSha1Signature.NAME",
    "راوث_وث_هماك_شا_1_سيجناتور_NAME": "rauth.oauth.HmacSha1Signature.NAME",
}

IMPORT_MODULES = ['rauth', 'rauth.compat', 'rauth.oauth', 'rauth.service', 'rauth.session', 'rauth.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rauth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAUTH_HELP = [
    "# rauth - مكتبة rauth للغة APL",
]

_RAUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rauth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAUTH_CONSTS:
        return RAUTH_CONSTS[word]
    if word in RAUTH_FUNCS:
        return RAUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAUTH_TOKEN.sub(_rauth_replace, text)
