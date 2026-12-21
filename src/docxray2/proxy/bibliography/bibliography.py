# mypy: disable-error-code="var-annotated"
# TODO: refac candidate (future); if no need - del this toDo
from __future__ import annotations

import locale
import types
from copy import deepcopy
from functools import cached_property
from pathlib import Path, PureWindowsPath
from typing import TYPE_CHECKING, Any, Union, get_args, get_origin
from uuid import uuid4

from lxml import etree
from pydantic import BaseModel

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.oxml.shared_bibliography import (
    E_LCID,
    NSMAP,
    E_Author,
    E_Author2,
    E_Guid,
    E_RefOrder,
    E_Source,
    E_Sources,
    E_SourceType,
    E_Tag,
)
from docxray2.parts.types import ProvidesDocxXmlPart
from docxray2.proxy.base import DocxElementProxy, DocxParentedElementProxy
from docxray2.proxy.enums import WD_CITATION_OPTION, WD_SOURCE_TYPE
from docxray2.resources.bibilography.xslt import (
    load_default_1033_locals,
    load_style,
)
from docxray2.xmlchemy import BaseOxmlElement

from .source_containers import (
    MODEL_BY_SOURCE_TYPE,
    SOURCE_MODELS,
    AuthorModel,
    SourceTypeModel,
)

if TYPE_CHECKING:
    # docxray stuff
    from docxray2.parts.bibliography import (  # noqa: F401
        BibliographyPart,
    )


_SOURCE_SERVICE_ELMS: tuple[type[BaseOxmlElement], ...] = (
    E_Tag,
    E_LCID,
    E_SourceType,
    E_Guid,
    E_RefOrder,
)


def _collect_elm_by_name() -> dict[str, type[BaseOxmlElement]]:
    registry: dict[str, type[BaseOxmlElement]] = {}
    stack = list(BaseOxmlElement.__subclasses__())
    while stack:
        cls = stack.pop()
        stack.extend(cls.__subclasses__())
        if (
            cls._qname is not None
            and cls._qname.namespace == NAMESPACE.BIBLIOGRAPHY
        ):
            registry[cls._tagname or ""] = cls
    return registry


_ELM_BY_NAME: dict[str, type[BaseOxmlElement]] = _collect_elm_by_name()


def _build_elm(name: str, val: Any) -> etree._Element:
    if isinstance(val, BaseModel):
        children = _create_source_type_elms(val)
        if name == "Author":
            elm_cls = E_Author if isinstance(val, AuthorModel) else E_Author2
        else:
            elm_cls = _ELM_BY_NAME.get(name)  # type: ignore[assignment]
        if elm_cls is None:
            raise ValueError(
                f"No element class for field `{name}` "
                f"and model {type(val).__name__}"
            )
        return elm_cls.new(*children)  # type: ignore
    elm_cls = _ELM_BY_NAME.get(name)  # type: ignore[assignment]
    if elm_cls is not None:
        return elm_cls.new(content=val)  # type: ignore[unused-ignore]
    elm = etree.Element(f"{{{NAMESPACE.BIBLIOGRAPHY}}}{name}", nsmap=NSMAP)
    elm.text = val
    return elm


def _create_source_type_elms(
    source_container: BaseModel,
) -> list[etree._Element]:
    elms: list[etree._Element] = []
    for name in source_container.__class__.model_fields:
        val = getattr(source_container, name)
        if not val:
            continue
        if isinstance(val, list):
            for item in val:
                elms.append(_build_elm(name, item))
        else:
            elms.append(_build_elm(name, val))
    return elms


def _children_by_name(
    parent: etree._Element, name: str
) -> list[etree._Element]:
    return [c for c in parent if etree.QName(c).localname == name]


def _elm_to_value(elm: etree._Element) -> Any:
    children = list(elm)
    if not children:
        return elm.text if elm.text is not None else ""
    data: dict[str, Any] = {}
    for child in children:
        name = etree.QName(child).localname
        value = _elm_to_value(child)
        if name in data:
            if not isinstance(data[name], list):
                data[name] = [data[name]]
            data[name].append(value)
        else:
            data[name] = value
    return data


def _sync_field(parent: etree._Element, name: str, value: Any) -> None:
    existing = _children_by_name(parent, name)
    if value is None:
        for elm in existing:
            parent.remove(elm)
        return
    if isinstance(value, list):
        for elm in existing:
            parent.remove(elm)
        for item in value:
            parent.append(_build_elm(name, item))
    elif isinstance(value, BaseModel):
        for elm in existing[:-1]:
            parent.remove(elm)
        if existing:
            elm = existing[-1]
        else:
            if not value.model_fields_set:
                return
            elm = etree.Element(
                f"{{{NAMESPACE.BIBLIOGRAPHY}}}{name}", nsmap=NSMAP
            )
            parent.append(elm)
        for field_name in value.model_fields_set:
            _sync_field(elm, field_name, getattr(value, field_name))
    else:
        if existing:
            for extra in existing[:-1]:
                parent.remove(extra)
            existing[-1].content = value  # type: ignore
        else:
            parent.append(_build_elm(name, value))


def _unwrap_optional(ann: Any) -> Any:
    origin = get_origin(ann)
    if origin in (Union, types.UnionType):
        args = [a for a in get_args(ann) if a is not type(None)]
        if len(args) == 1:
            return args[0]
    return ann


def _coerce(
    data: dict[str, Any], model_cls: type[BaseModel]
) -> dict[str, Any]:
    fields = model_cls.model_fields
    out: dict[str, Any] = {}
    for key, value in data.items():
        info = fields.get(key)
        if info is None:
            continue
        ann = _unwrap_optional(info.annotation)
        if get_origin(ann) is list:
            item_cls = get_args(ann)[0]
            values = value if isinstance(value, list) else [value]
            out[key] = [
                _coerce(v, item_cls) if isinstance(v, dict) else v
                for v in values
            ]
        elif (
            isinstance(value, dict)
            and isinstance(ann, type)
            and issubclass(ann, BaseModel)
        ):
            out[key] = _coerce(value, ann)
        else:
            out[key] = value
    return out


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
            raise ValueError("Selected style not defined for rendering source")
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
            nsmap=NSMAP,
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

    def del_source(self, tag_or_source: str | Source) -> None:
        source = None
        if isinstance(tag_or_source, str):
            source = self.source_by_tag(tag_or_source)
        else:
            source = tag_or_source
        if source is None:
            return
        self.element.remove_child(source.element)
        self._unlink_source(source)

    def add_source(
        self,
        tag: str,
        source_container: SourceTypeModel,
        lcid: str = "en-US",
        ref_order: str | None = None,
    ) -> Source:
        source_type = SOURCE_MODELS[source_container.__class__]
        source_elm = E_Source.new(
            E_Tag.new(content=tag),
            E_SourceType.new(content=source_type),
            E_Guid.new(content=f"{{{str(uuid4()).upper()}}}"),
            E_LCID.new(content=lcid),
        )
        if ref_order:
            source_elm.append_child(E_RefOrder.new(content=ref_order))
        for source_type_elm in _create_source_type_elms(source_container):
            source_elm.append_child(source_type_elm)  # type: ignore[arg-type]
        self.element.append_child(source_elm)
        source = Source(source_elm, self)
        self._link_source(source)
        return source

    def _link_source(self, source: Source) -> None:
        source_tag = source.tag
        if source_tag in self._src_map:
            raise ValueError(f"Source tag {source_tag} must be unique!")
        self._src_map[source_tag] = source

    def _unlink_source(self, source: Source) -> None:
        self._src_map.pop(source.tag, None)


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
    def container(self) -> SourceTypeModel:
        model_cls = self._model_cls_for_current_type()
        data: dict[str, Any] = {}
        for elm in self.element.source_types:
            name = etree.QName(elm).localname
            if isinstance(elm, _SOURCE_SERVICE_ELMS):
                continue
            value = _elm_to_value(elm)
            if name in data:
                if not isinstance(data[name], list):
                    data[name] = [data[name]]
                data[name].append(value)
            else:
                data[name] = value
        return model_cls.model_validate(_coerce(data, model_cls))

    @container.setter
    def container(self, value: SourceTypeModel) -> None:
        self._sync_source_type(value)
        for name in value.model_fields_set:
            _sync_field(self.element, name, getattr(value, name))

    def _sync_source_type(self, value: SourceTypeModel) -> None:
        source_type = SOURCE_MODELS[type(value)]
        if self.element.one_or_none(E_SourceType) is None:
            self.element.append_child(E_SourceType.new(content=source_type))
        else:
            self._set_source_type_content(E_SourceType, source_type)

    def _model_cls_for_current_type(self) -> type[SourceTypeModel]:
        raw = ""
        for elm in self.element.source_types:
            if isinstance(elm, E_SourceType):
                raw = elm.content
                break
        try:
            st = WD_SOURCE_TYPE(raw)
        except ValueError:
            st = WD_SOURCE_TYPE.MISC
        return MODEL_BY_SOURCE_TYPE[st]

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
