from pathlib import Path

from lxml import etree

_STYLES_DIR = Path(__file__).parent / "styles"
_CACHE: dict[str, etree.XSLT] = {}

# There is no functional differences
_MSXSL_OLD = 'xmlns:msxsl="urn:schemas-microsoft-com:xslt"'
_MSXSL_NEW = 'xmlns:msxsl="http://exslt.org/common"'


def _patch_msxsl(text: str) -> str:
    return text.replace(_MSXSL_OLD, _MSXSL_NEW)


def load_style(name: str) -> etree.XSLT:
    if name in _CACHE:
        return _CACHE[name]
    text = (_STYLES_DIR / name).read_text(encoding="utf-8")
    text = _patch_msxsl(text)
    xslt_tree = etree.XSLT(etree.fromstring(text.encode("utf-8")))
    _CACHE[name] = xslt_tree
    return xslt_tree
