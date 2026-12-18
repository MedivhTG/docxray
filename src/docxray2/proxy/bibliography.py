from __future__ import annotations

import locale
from copy import deepcopy
from functools import cached_property
from pathlib import Path, PureWindowsPath
from typing import TYPE_CHECKING, Any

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
from docxray2.resources.bibilography.xslt import (
    load_default_1033_locals,
    load_style,
)
from docxray2.xmlchemy import BaseOxmlElement

from .base import DocxElementProxy, DocxParentedElementProxy

if TYPE_CHECKING:

    # docxray stuff
    from docxray2.parts.bibliography import (  # noqa: F401
        BibliographyPart,
    )


# TODO: finalize: add/del sources; try create part
class Bibliography(DocxElementProxy[E_Sources, "BibliographyPart"]):
    def __init__(
        self, element: E_Sources, parent: ProvidesDocxXmlPart
    ) -> None:
        super().__init__(element, parent)
        self._src_map: dict[str, Source] = {}
        for source_elm in self.element.sources:
            self._link_source(Source(source_elm, self))

    @property
    def selected_style(self) -> str | None:
        return self.element.SelectedStyle

    @selected_style.setter
    def selected_style(self, value: str | None) -> None:
        self.element.SelectedStyle = value

    @property
    def documentation_style_name(self) -> str | None:
        return self.element.StyleName

    @documentation_style_name.setter
    def documentation_style_name(self, value: str | None) -> None:
        self.element.StyleName = value

    @property
    def uniform_resource_identifier(self) -> str | None:
        return self.element.URI

    @uniform_resource_identifier.setter
    def uniform_resource_identifier(self, value: str | None) -> None:
        self.element.URI = value

    @property
    def tags(self) -> set[str]:
        return set(self._src_map.keys())

    @property
    def sources(self) -> list[Source]:
        return list(self._src_map.values())

    @cached_property
    def _lcid_map(self) -> dict[str, str]:
        return {
            posix.replace("_", "-"): str(lcid)
            for lcid, posix in locale.windows_locale.items()
        }

    def source_by_tag(self, tag: str) -> Source | None:
        return self._src_map.get(tag)

    def render_source_html(
        self,
        *citation_options: WD_CITATION_OPTION | str,
        tag_or_source: str | Source,
        citation: bool = True,
        locals_file: str | Path | None = None,
        style_file: str | Path | None = None,
    ) -> str:
        selected_style = self.element.SelectedStyle
        if selected_style is None:
            raise ValueError("Selected style not defined fo rendering source")
        source = None
        if isinstance(tag_or_source, str):
            source = self._src_map.get(tag_or_source)
        else:
            source = tag_or_source
        if source is None:
            raise ValueError(f"Source by tag {tag_or_source} does not exist")
        if isinstance(style_file, str):
            style_file = Path(style_file)
        transform = load_style(
            PureWindowsPath(selected_style).name, style_file
        )
        if locals_file is None:
            locals_root = load_default_1033_locals()
            effective_lcid = "1033"
        else:
            locals_root = etree.parse(locals_file).getroot()
            effective_lcid = self._lcid_map.get(source.lcid, source.lcid)
        root = etree.Element(
            f"{{{NAMESPACE.BIBLIOGRAPHY}}}{"Citation" if citation else "Bibliography"}",
            nsmap={"b": NAMESPACE.BIBLIOGRAPHY},
        )
        root.append(locals_root)
        if citation:
            for option in citation_options:
                etree.SubElement(root, f"{{{NAMESPACE.BIBLIOGRAPHY}}}{option}")
        source.lcid = effective_lcid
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

    def _link_source(self, source: Source) -> None:
        source_tag = source.tag
        if source_tag in self._src_map:
            raise ValueError(f"Source tag {source_tag} must be unique!")
        self._src_map[source_tag] = source

    def _unlink_source(self, source: Source) -> None:
        self._src_map.pop(source.tag, None)


# TODO: finalize: all props
class Source(
    DocxParentedElementProxy[E_Source, Bibliography, "BibliographyPart"]
):
    def __init__(self, element: E_Source, parent: Bibliography) -> None:
        super().__init__(element, parent)
        self._tag = ""
        self._lcid = ""
        for src_type_elm in element.source_types:
            if isinstance(src_type_elm, E_Tag):
                self._tag = src_type_elm.content
            if isinstance(src_type_elm, E_LCID):
                self._lcid = src_type_elm.content
        if not self._tag:
            raise ValueError("Source init error: b:Tag element not defined")

    @property
    def tag(self) -> str:
        return self._tag

    @tag.setter
    def tag(self, value: str) -> None:
        if value == self._tag:
            return
        self.parent._unlink_source(self)
        self._tag = value
        self._set_source_type_content(E_Tag, value)
        self.parent._link_source(self)

    @property
    def lcid(self) -> str:
        return self._lcid

    @lcid.setter
    def lcid(self, value: str) -> None:
        self._lcid = value
        self._set_source_type_content(E_LCID, value)

    def render_html(
        self,
        *citation_options: WD_CITATION_OPTION | str,
        citation: bool = True,
        locals_file: str | Path | None = None,
        style_file: str | Path | None = None,
    ) -> str:
        return self.parent.render_source_html(
            *citation_options,
            tag_or_source=self,
            locals_file=locals_file,
            citation=citation,
            style_file=style_file,
        )

    def _set_source_type_content(
        self, elm: type[BaseOxmlElement], value: Any, for_last: bool = True
    ) -> None:
        found = self.element.one_or_none(elm, get_last=for_last)
        if found is None:
            return
        found.content = value
