"""مولّد تلقائياً — مكتبة rustup لـ APL.

مكتبة rustup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rustup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUSTUP_FUNCS = {
    "روستوب_شيم_رلس": "rustup.shim.rls",
    "روستوب_شيم_روست_اناليزير": "rustup.shim.rust_analyzer",
    "روستوب_شيم_روست_جدب": "rustup.shim.rust_gdb",
    "روستوب_شيم_روست_جدبجوي": "rustup.shim.rust_gdbgui",
    "روستوب_شيم_روست_لدب": "rustup.shim.rust_lldb",
    "روستوب_شيم_روستدوك": "rustup.shim.rustdoc",
    "روستوب_شيم_روستفمت": "rustup.shim.rustfmt",
    "روستوب_شيم_روستك": "rustup.shim.rustc",
    "روستوب_شيم_كارجو": "rustup.shim.cargo",
    "روستوب_شيم_كارجو_فمت": "rustup.shim.cargo_fmt",
    "روستوب_شيم_كارجو_كليبي": "rustup.shim.cargo_clippy",
    "روستوب_شيم_كارجو_ميري": "rustup.shim.cargo_miri",
    "روستوب_شيم_كليبي_دريفير": "rustup.shim.clippy_driver",
    "روستوب_شيم_ينيت": "rustup.shim.init",
}

RUSTUP_CONSTS = {
}

IMPORT_MODULES = ['rustup', 'rustup.shim']
IMPORT_CHECK = r"(?<![\w.])(?:rustup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUSTUP_HELP = [
    "# rustup - مكتبة rustup للغة APL",
]

_RUSTUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rustup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUSTUP_CONSTS:
        return RUSTUP_CONSTS[word]
    if word in RUSTUP_FUNCS:
        return RUSTUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUSTUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUSTUP_TOKEN.sub(_rustup_replace, text)
