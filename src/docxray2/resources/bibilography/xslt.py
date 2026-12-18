from functools import lru_cache
from pathlib import Path

from lxml import etree

_STYLES_DIR = Path(__file__).parent / "styles"
_LOCALS_DIR = Path(__file__).parent / "locals"
_CACHE: dict[str, etree.XSLT] = {}

# There is no functional differences
_MSXSL_OLD = 'xmlns:msxsl="urn:schemas-microsoft-com:xslt"'
_MSXSL_NEW = 'xmlns:msxsl="http://exslt.org/common"'


def _patch_msxsl(text: str) -> str:
    return text.replace(_MSXSL_OLD, _MSXSL_NEW)


def load_style(name: str, style_file: Path | None = None) -> etree.XSLT:
    if name in _CACHE:
        return _CACHE[name]
    style_file = _STYLES_DIR / name if style_file is None else style_file
    text = style_file.read_text(encoding="utf-8")
    text = _patch_msxsl(text)
    xslt_tree = etree.XSLT(etree.fromstring(text.encode("utf-8")))
    _CACHE[name] = xslt_tree
    return xslt_tree


def load_default_1033_locals() -> etree._Element:
    return _load_1033()


@lru_cache
def _load_1033() -> etree._Element:
    return etree.parse(_LOCALS_DIR / "default_1033.xml").getroot()
