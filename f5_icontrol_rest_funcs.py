"""مولّد تلقائياً — مكتبة f5_icontrol_rest لـ APL.

مكتبة icontrol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icontrol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

F5_ICONTROL_REST_FUNCS = {
    "يكونترول_اوثتوكين_ي_كونترول_REST_توكين_اوث": "icontrol.authtoken.iControlRESTTokenAuth",
    "يكونترول_اوثتوكين_ي_كونترول_REST_توكين_اوث_جلب_اوث_بروفيديرس": "icontrol.authtoken.iControlRESTTokenAuth.get_auth_providers",
    "يكونترول_اوثتوكين_ي_كونترول_REST_توكين_اوث_جلب_جديد_توكين": "icontrol.authtoken.iControlRESTTokenAuth.get_new_token",
    "يكونترول_سيسيون_جلب_ريكويست_ارجس": "icontrol.session.get_request_args",
    "يكونترول_سيسيون_جلب_سيند_ارجس": "icontrol.session.get_send_args",
    "يكونترول_سيسيون_جينيرات_بيجيب_وري": "icontrol.session.generate_bigip_uri",
    "يكونترول_سيسيون_ديبوج_بريباريد_ريكويست": "icontrol.session.debug_prepared_request",
    "يكونترول_سيسيون_ديكورات_HTTP_فيرب_ميثود": "icontrol.session.decorate_HTTP_verb_method",
    "يكونترول_سيسيون_ي_كونترول_REST_سيسيون": "icontrol.session.iControlRESTSession",
    "يكونترول_سيسيون_ي_كونترول_REST_سيسيون_ألحق_وسير_اجينت": "icontrol.session.iControlRESTSession.append_user_agent",
    "يكونترول_سيسيون_ي_كونترول_REST_سيسيون_احذف": "icontrol.session.iControlRESTSession.delete",
    "يكونترول_سيسيون_ي_كونترول_REST_سيسيون_باتش": "icontrol.session.iControlRESTSession.patch",
    "يكونترول_سيسيون_ي_كونترول_REST_سيسيون_بوت": "icontrol.session.iControlRESTSession.put",
    "يكونترول_سيسيون_ي_كونترول_REST_سيسيون_بوست": "icontrol.session.iControlRESTSession.post",
    "يكونترول_سيسيون_ي_كونترول_REST_سيسيون_جلب": "icontrol.session.iControlRESTSession.get",
    "يكونترول_يكسيبتيونس_بيج_IP_ينفاليد_URL": "icontrol.exceptions.BigIPInvalidURL",
    "يكونترول_يكسيبتيونس_ي_كونترول_ونيكسبيكتيد_HTTP_خطأ": "icontrol.exceptions.iControlUnexpectedHTTPError",
    "يكونترول_يكسيبتيونس_ينفاليد_URI_كومبونينت_جزء": "icontrol.exceptions.InvalidURIComponentPart",
    "يكونترول_يكسيبتيونس_ينفاليد_بريفيكس_كوليكتيون": "icontrol.exceptions.InvalidPrefixCollection",
    "يكونترول_يكسيبتيونس_ينفاليد_بيج_IP_يكروري": "icontrol.exceptions.InvalidBigIP_ICRURI",
    "يكونترول_يكسيبتيونس_ينفاليد_ستشيم": "icontrol.exceptions.InvalidScheme",
    "يكونترول_يكسيبتيونس_ينفاليد_سوفيكس_كوليكتيون": "icontrol.exceptions.InvalidSuffixCollection",
    "يكونترول_يكسيبتيونس_ينفاليد_ينستانك_اسم_ور_فولدير": "icontrol.exceptions.InvalidInstanceNameOrFolder",
}

F5_ICONTROL_REST_CONSTS = {
}

IMPORT_MODULES = ['icontrol', 'icontrol.authtoken', 'icontrol.exceptions', 'icontrol.session']
IMPORT_CHECK = r"(?<![\w.])(?:icontrol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

F5_ICONTROL_REST_HELP = [
    "# f5_icontrol_rest - مكتبة icontrol للغة APL",
]

_F5_ICONTROL_REST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _f5_icontrol_rest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in F5_ICONTROL_REST_CONSTS:
        return F5_ICONTROL_REST_CONSTS[word]
    if word in F5_ICONTROL_REST_FUNCS:
        return F5_ICONTROL_REST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def F5_ICONTROL_REST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _F5_ICONTROL_REST_TOKEN.sub(_f5_icontrol_rest_replace, text)
