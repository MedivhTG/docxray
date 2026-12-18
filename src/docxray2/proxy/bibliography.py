from __future__ import annotations

import locale
from copy import deepcopy
from functools import cached_property
from pathlib import Path, PureWindowsPath
from typing import TYPE_CHECKING, Literal

from lxml import etree

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.oxml.shared_bibliography import E_LCID, E_Sources
from docxray2.proxy.enums import WD_CITATION_OPTION
from docxray2.resources.bibilography.xslt import load_style

from .base import DocxElementProxy

if TYPE_CHECKING:

    # docxray stuff
    from docxray2.parts.bibliography import (  # noqa: F401
        BibliographyPart,
    )


class Bibliography(DocxElementProxy[E_Sources, "BibliographyPart"]):
    def render_source(
        self,
        locals_file: str | Path,
        mode: Literal["Bibliography", "Citation"] = "Citation",
        *citation_options: WD_CITATION_OPTION | str,
    ) -> str:
        selected_style = self.element.SelectedStyle
        if selected_style is None:
            raise ValueError("Selected style not defined fo rendering source")
        transform = load_style(PureWindowsPath(selected_style).name)
        locals_root = etree.parse(locals_file)
        root = etree.Element(
            f"{{{NAMESPACE.BIBLIOGRAPHY}}}{mode}",
            nsmap={"b": NAMESPACE.BIBLIOGRAPHY},
        )
        root.append(locals_root.getroot())
        if mode == "Citation":
            for option in citation_options:
                etree.SubElement(root, f"{{{NAMESPACE.BIBLIOGRAPHY}}}{option}")
        for source_elm in self.element.sources:
            source_elm = deepcopy(source_elm)
            for src in source_elm.source_type:
                if isinstance(src, E_LCID):
                    src.content = self._lcid_map[src.content]
            root.append(source_elm)
        try:
            result = transform(root)
        except etree.XSLTApplyError as e:
            print("XSLT error:", e)
            for err in transform.error_log:
                print("line:", err.line, "msg:", err.message)
            raise
        return str(result)

    @cached_property
    def _lcid_map(self) -> dict[str, str]:
        return {
            posix.replace("_", "-"): str(lcid)
            for lcid, posix in locale.windows_locale.items()
        }
