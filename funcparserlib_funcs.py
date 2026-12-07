"""مولّد تلقائياً — مكتبة funcparserlib لـ APL.

مكتبة funcparserlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية funcparserlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUNCPARSERLIB_FUNCS = {
    "فونكبارسيرليب_بارسير_ا": "funcparserlib.parser.a",
    "فونكبارسيرليب_بارسير_بارسير": "funcparserlib.parser.Parser",
    "فونكبارسيرليب_بارسير_بارسير_بارس": "funcparserlib.parser.Parser.parse",
    "فونكبارسيرليب_بارسير_بارسير_بيند": "funcparserlib.parser.Parser.bind",
    "فونكبارسيرليب_بارسير_بارسير_ديفين": "funcparserlib.parser.Parser.define",
    "فونكبارسيرليب_بارسير_بارسير_شغّل": "funcparserlib.parser.Parser.run",
    "فونكبارسيرليب_بارسير_بارسير_ناميد": "funcparserlib.parser.Parser.named",
    "فونكبارسيرليب_بارسير_بور": "funcparserlib.parser.pure",
    "فونكبارسيرليب_بارسير_توك": "funcparserlib.parser.tok",
    "فونكبارسيرليب_بارسير_حالة": "funcparserlib.parser.State",
    "فونكبارسيرليب_بارسير_سكيب": "funcparserlib.parser.skip",
    "فونكبارسيرليب_بارسير_سوم": "funcparserlib.parser.some",
    "فونكبارسيرليب_بارسير_فوروارد_ديكل": "funcparserlib.parser.forward_decl",
    "فونكبارسيرليب_بارسير_كثير": "funcparserlib.parser.many",
    "فونكبارسيرليب_بارسير_ميب": "funcparserlib.parser.maybe",
    "فونكبارسيرليب_بارسير_نو_بارس_خطأ": "funcparserlib.parser.NoParseError",
    "فونكبارسيرليب_بارسير_ونيبلوس": "funcparserlib.parser.oneplus",
    "فونكبارسيرليب_بارسير_ويث_فوروارد_ديكلس": "funcparserlib.parser.with_forward_decls",
    "فونكبارسيرليب_ليكسير_توكين": "funcparserlib.lexer.Token",
    "فونكبارسيرليب_ليكسير_توكين_بفورمات": "funcparserlib.lexer.Token.pformat",
    "فونكبارسيرليب_ليكسير_توكين_سبيك": "funcparserlib.lexer.TokenSpec",
    "فونكبارسيرليب_ليكسير_ليكسير_خطأ": "funcparserlib.lexer.LexerError",
    "فونكبارسيرليب_ليكسير_ماك_توكينيزير": "funcparserlib.lexer.make_tokenizer",
    "فونكبارسيرليب_وتيل_بريتي_تري": "funcparserlib.util.pretty_tree",
}

FUNCPARSERLIB_CONSTS = {
}

IMPORT_MODULES = ['funcparserlib', 'funcparserlib.lexer', 'funcparserlib.parser', 'funcparserlib.util']
IMPORT_CHECK = r"(?<![\w.])(?:funcparserlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUNCPARSERLIB_HELP = [
    "# funcparserlib - مكتبة funcparserlib للغة APL",
]

_FUNCPARSERLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _funcparserlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUNCPARSERLIB_CONSTS:
        return FUNCPARSERLIB_CONSTS[word]
    if word in FUNCPARSERLIB_FUNCS:
        return FUNCPARSERLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUNCPARSERLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUNCPARSERLIB_TOKEN.sub(_funcparserlib_replace, text)
