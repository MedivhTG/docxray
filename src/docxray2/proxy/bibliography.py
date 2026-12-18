from __future__ import annotations

import locale
from copy import deepcopy
from functools import cached_property
from pathlib import Path, PureWindowsPath
from typing import TYPE_CHECKING, Any, Literal

from lxml import etree

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.oxml.shared_bibliography import (
    E_LCID,
    E_Source,
    E_Sources,
    E_Tag,
)
from docxray2.parts.types import ProvidesDocxXmlPart
from docxray2.proxy.enums import WD_CITATION_OPTION
from docxray2.resources.bibilography.xslt import load_style
from docxray2.xmlchemy import BaseOxmlElement

from .base import DocxElementProxy, DocxParentedElementProxy

if TYPE_CHECKING:

    # docxray stuff
    from docxray2.parts.bibliography import (  # noqa: F401
        BibliographyPart,
    )


class Bibliography(DocxElementProxy[E_Sources, "BibliographyPart"]):
    def __init__(
        self, element: E_Sources, parent: ProvidesDocxXmlPart
    ) -> None:
        super().__init__(element, parent)
        self._src_map: dict[str, Source] = {}
        for source_elm in self.element.sources:
            source = Source(source_elm, self)
            self._src_map[source.tag] = source

    @property
    def selected_style(self) -> str | None:
        return self.element.SelectedStyle

    @property
    def documentation_style_name(self) -> str | None:
        return self.element.StyleName

    @property
    def uniform_resource_identifier(self) -> str | None:
        return self.element.URI

    def render_source(
        self,
        tag: str,
        locals_file: str | Path,
        mode: Literal["Bibliography", "Citation"] = "Citation",
        *citation_options: WD_CITATION_OPTION | str,
    ) -> str:
        selected_style = self.element.SelectedStyle
        if selected_style is None:
            raise ValueError("Selected style not defined fo rendering source")
        source = self._src_map.get(tag)
        if source is None:
            raise ValueError(f"Source by tag {tag} does not exist")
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
        source.lcid = self._lcid_map.get(source.lcid, source.lcid)
        source_elm = deepcopy(source.element)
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


class Source(
    DocxParentedElementProxy[E_Source, Bibliography, "BibliographyPart"]
):
    def __init__(self, element: E_Source, parent: Bibliography) -> None:
        super().__init__(element, parent)
        self._lcid = ""
        for src_type_elm in element.source_types:
            if isinstance(src_type_elm, E_Tag):
                self._tag = src_type_elm.content
            if isinstance(src_type_elm, E_LCID):
                self._lcid = src_type_elm.content

    @property
    def tag(self) -> str:
        return self._tag

    @tag.setter
    def tag(self, value: str) -> None:
        self._set_source_type_content(E_Tag, value)

    @property
    def lcid(self) -> str:
        return self._lcid

    @lcid.setter
    def lcid(self, value: str) -> None:
        self._set_source_type_content(E_LCID, value)

    def _set_source_type_content(
        self, elm: type[BaseOxmlElement], value: Any, for_last: bool = True
    ) -> None:
        found = self.element.one_or_none(elm, get_last=for_last)
        if found is None:
            return
        found.content = value
