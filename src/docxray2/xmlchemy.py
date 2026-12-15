"""Main module for creating XML-elements"""

from __future__ import annotations

from abc import abstractmethod
from typing import Any, ClassVar, Literal, Self, TypeVar

from lxml import etree
from xsdkit import AttributeUse, Child, Element, SchemaSet, Type
from xsdkit.typing import XsdValue

from .exceptions import (
    OxmlAttrOptionalError,
    OxmlAttrRequiredError,
    OxmlChoiceManyAtLeastOneError,
    OxmlChoiceOneError,
    OxmlContentError,
    OxmlExactlyOneError,
    OxmlOneOrMoreError,
    OxmlSequenceError,
)
from .xsd.exceptions import XsdStringifyError, XsdValidationError
from .xsd.primitives import XsdAnySimpleType
from .xsd.simple_type import SimpleType

T = TypeVar("T")
ELM_T = TypeVar("ELM_T", bound="BaseOxmlElement")

type Nsmap = dict[str | None, str]
type NsmapMode = Literal["single_ns_no_prefix", "single_ns", "full_nsmap"]
type Attrib = dict[str | etree.QName, Any]


class _Registry:
    _attrs_map: dict[type[BaseOxmlElement], dict[str, Attr]] = {}
    _elm_schemas: dict[type[BaseOxmlElement], Type | Element | Child] = {}

    @classmethod
    def attrs(cls, elm_cls: type[BaseOxmlElement]) -> dict[str, Attr]:
        merged: dict[str, Attr] = {}
        for base in reversed(elm_cls.__mro__):
            merged.update(cls._attrs_map.get(base, {}))
        return merged

    @classmethod
    def register_attr(
        cls, elm_cls: type[BaseOxmlElement], name: str, attr: Attr
    ) -> None:
        attr_map = cls._attrs_map.get(elm_cls)
        if attr_map:
            attr_map[name] = attr
        else:
            cls._attrs_map[elm_cls] = {name: attr}

    @classmethod
    def set_schema(
        cls, elm_cls: type[BaseOxmlElement], schema: Element | Child | Type
    ) -> None:
        cls._elm_schemas[elm_cls] = schema

    @classmethod
    def get_schema(
        cls, elm_cls: type[BaseOxmlElement]
    ) -> Type | Element | Child | None:
        return cls._elm_schemas.get(elm_cls)


class BaseOxmlElement(etree.ElementBase):
    _nslookup: ClassVar[etree.ElementNamespaceClassLookup | None] = None
    _nsmap: ClassVar[Nsmap | None] = None
    _namespace: ClassVar[str | None] = None
    _tagname: ClassVar[str | None] = None
    _qname: ClassVar[etree.QName | None] = None
    _attrs: ClassVar[dict[str, Attr] | None] = None
    _schemas: ClassVar[SchemaSet | None] = None

    def __init_subclass__(
        cls,
        nslookup: etree.ElementNamespaceClassLookup | None = None,
        nsmap: Nsmap | None = None,
        ns: str | None = None,
        tag: str | None = None,
        schemas: SchemaSet | None = None,
    ) -> None:
        super().__init_subclass__()
        cls._register_elm(nslookup, nsmap, ns, tag)
        cls._register_attrs()
        cls._resolve_schemas(schemas)

    def __repr__(self) -> str:
        # Now we can watch right cls name in debug
        return super().__repr__().replace("Element", type(self).__name__, 1)

    def tag_content(
        self, simple_type: type[SimpleType[T]] = XsdAnySimpleType[str]  # type: ignore[assignment]
    ) -> T | None:
        content = self.text
        if content is None:
            return None
        return simple_type.validate_schema(content)

    def tag_full_content(self, simple_type: type[SimpleType[T]] = XsdAnySimpleType[str]) -> T:  # type: ignore[assignment]
        full_content = "".join(self.itertext())
        return simple_type.validate_schema(full_content)

    def all(self, *elements: type[ELM_T]) -> list[ELM_T]:
        return list(self.iterchildren(*[e.qname() for e in elements]))  # type: ignore[arg-type]

    def one_or_none(
        self, element: type[ELM_T], get_last: bool = False
    ) -> ELM_T | None:
        return next(self.iterchildren(element.qname(), reversed=get_last), None)  # type: ignore[return-value]

    def one(self, element: type[ELM_T], get_last: bool = False) -> ELM_T:
        found_elm = next(
            self.iterchildren(element.qname(), reversed=get_last), None
        )
        if found_elm is None:
            raise OxmlExactlyOneError(
                f"Must be at least one element: `{element.qname()}`!"
            )
        return found_elm  # type: ignore[return-value]

    def one_or_more(self, element: type[ELM_T]) -> list[ELM_T]:
        found_elms = self.all(element)
        if len(found_elms) < 1:
            raise OxmlOneOrMoreError(
                f"Must be at least one element: `{element.qname()}`!"
            )
        return found_elms

    def sequence(
        self,
        *content: tuple[
            type[ELM_T],
            int,
            int | Literal["unbounded"],
        ],
    ) -> list[ELM_T]:
        hits: dict[type[BaseOxmlElement], dict[str, Any]] = {}
        selectors: set[etree.QName] = set()
        sequence_indexes: dict[type[BaseOxmlElement], int] = {}
        for i, desc in enumerate(content):
            elm_cls, min_occurs, max_occurs = desc
            hits[elm_cls] = {
                "min": min_occurs,
                "max": max_occurs,
                "result": [],
            }
            selectors.add(elm_cls.qname())
            sequence_indexes[elm_cls] = i
        for curr in self.iterchildren(*selectors):
            prev = curr.getprevious()
            if prev is not None:
                # Normally it will never reach this clause, only in
                # situation if you will forget to add tag description
                # in method or schema is invalid
                if prev.__class__ not in sequence_indexes:
                    raise OxmlSequenceError(
                        f"Element `{prev.qname()}` followed by `{curr.qname()}` while not passed in method or encountered in schema"
                    )
                if (
                    sequence_indexes[prev.__class__]
                    > sequence_indexes[curr.__class__]
                ):
                    raise OxmlSequenceError(
                        f"Element `{prev.qname()}` followed by `{curr.qname()}` in wrong sequence"
                    )
            curr_hit = hits[curr.__class__]
            if curr_hit["max"] == len(curr_hit["result"]):
                raise OxmlSequenceError(
                    f"Element `{curr.qname()}` reached maximum of occurencies but appeared more than {curr_hit["max"]}"
                )
            hits[curr.__class__]["result"].append(curr)
        for elm_cls, hit in hits.items():  # type: ignore[assignment]
            if hit["min"] > len(hit["result"]):
                raise OxmlSequenceError(
                    f"Element `{elm_cls.qname()}` must appear at least `{hit["min"]}`, got `{len(hit["result"])}`"
                )
        return [elm for hit in hits.values() for elm in hit["result"]]

    def choice_one(self, *choices: type[ELM_T]) -> ELM_T:
        found_elm = next(
            self.iterchildren(*[ch.qname() for ch in choices], reversed=True),
            None,
        )
        if found_elm is None:
            raise OxmlChoiceOneError(
                f"Must be at least one chosen element: `{[e.qname() for e in choices]}`"
            )
        return found_elm  # type: ignore[return-value]

    def choice_many_at_least_one(self, *choices: type[ELM_T]) -> list[ELM_T]:
        found_lst = list(self.iterchildren(*[ch.qname() for ch in choices]))
        if not found_lst:
            raise OxmlChoiceManyAtLeastOneError(
                f"Must be at least one chosen element in choice list: `{[e.qname() for e in choices]}`"
            )
        return found_lst  # type: ignore[return-value]

    def to_string(self) -> bytes:
        return etree.tostring(self)

    def append_child(self, element: BaseOxmlElement) -> None:
        return self.append(element)  # pyright: ignore[reportArgumentType]

    def insert_child(self, index: int, element: BaseOxmlElement) -> None:
        return self.insert(
            index, element  # pyright: ignore[reportArgumentType]
        )

    def replace_child(
        self, old_element: BaseOxmlElement, new_element: BaseOxmlElement
    ) -> None:
        return self.replace(
            old_element, new_element  # pyright: ignore[reportArgumentType]
        )

    def upsert_child(
        self, old_element: BaseOxmlElement | None, new_element: BaseOxmlElement
    ) -> None:
        if old_element is None:
            self.append_child(new_element)
        else:
            self.replace_child(old_element, new_element)

    def remove_child(self, element: BaseOxmlElement) -> None:
        return self.remove(element)  # pyright: ignore[reportArgumentType]

    def _attr_required(self, attr: AttrRequired) -> XsdValue:
        lexical = self.get(attr.qname)
        if lexical is None:
            raise OxmlAttrRequiredError(
                f"Cannot get required attribute `{attr.name}` from `{self.__class__}`: missing"
            )
        if attr.fixed is not None and lexical != attr.fixed:
            raise OxmlAttrRequiredError(
                f"Cannot get required attribute `{attr.name}` from `{self.__class__}`: value must equals to `{attr.fixed}`, got `{lexical}`"
            )
        if attr.schema:
            try:
                return attr.schema.type.validate(lexical)
            except ValueError as e:
                raise OxmlAttrRequiredError(
                    f"Cannot get required attribute `{attr.name}` from `{self.__class__}`: `{e}`"
                )
        return lexical

    def _attr_optional(self, attr: AttrOptional) -> XsdValue | None:
        lexical = self.get(attr.qname)
        if lexical is None:
            if attr.default is None:
                return None
            lexical = attr.default
        if attr.schema:
            try:
                return attr.schema.type.validate(lexical)
            except ValueError as e:
                raise OxmlAttrOptionalError(
                    f"Cannot get optional attribute `{attr.name}` from `{self.__class__}`: `{e}`"
                )
        return lexical

    @classmethod
    def qname(cls) -> etree.QName:
        if not cls._qname:
            raise ValueError("No qualified name provided")
        return cls._qname

    @classmethod
    def parse(cls, text: str | bytes, parser: etree.XMLParser) -> Self:
        return etree.fromstring(text, parser)  # type: ignore[return-value]

    @classmethod
    def new_element(
        cls,
        *children: BaseOxmlElement,
        parser: etree.XMLParser[ELM_T],
        nsmap_override: Nsmap | None = None,
        nsmap_mode: NsmapMode = "single_ns",
        attrib_update: Attrib | None = None,
    ) -> Self:
        # Create attributes
        attrib: Attrib = {}
        for attr in cls.attributes().values():
            if isinstance(attr, AttrRequired):
                attrib[attr.qname] = (
                    attr.fixed if attr.fixed is not None else ""
                )
        if attrib_update:
            attrib.update(attrib_update)
        # Names
        qname = cls.qname()
        uri = qname.namespace
        # Nsmap init
        if nsmap_override is not None:
            nsmap = nsmap_override
        elif cls._nsmap is not None:
            nsmap = cls._nsmap
        else:
            nsmap = {}
        if nsmap_mode == "single_ns" and cls._namespace in nsmap:
            nsmap = {cls._namespace: nsmap[cls._namespace]}
        elif nsmap_mode == "single_ns_no_prefix" and uri:
            nsmap = {None: uri}
        # Create element
        elm = parser.makeelement(qname, nsmap=nsmap, attrib=attrib)
        # Append children
        for child in children:
            elm.append_child(child)
        # Return
        return elm  # type: ignore[return-value]

    @classmethod
    @abstractmethod
    def new(
        cls,
        *children: BaseOxmlElement,
        nsmap_override: Nsmap,
        nsmap_mode: NsmapMode = "single_ns",
        attrib_update: Attrib | None = None,
    ) -> Self: ...

    @classmethod
    @abstractmethod
    def from_xml(cls, text: str | bytes) -> Self: ...

    @classmethod
    def attributes(cls) -> dict[str, Attr]:
        if cls._attrs is None:
            cls._attrs = {}
        return cls._attrs

    @classmethod
    def _register_elm(
        cls,
        nslookup: etree.ElementNamespaceClassLookup | None = None,
        nsmap: Nsmap | None = None,
        namespace: str | None = None,
        tagname: str | None = None,
    ) -> None:
        cls._nsmap = nsmap if nsmap is not None else cls._resolve_nsmap()
        if tagname:
            cls._tagname = tagname
        if nslookup:
            cls._nslookup = nslookup
        if namespace:
            cls._namespace = namespace
        if not (cls._nslookup and cls._nsmap and cls._tagname):
            return
        uri = cls._nsmap[cls._namespace]
        ns = cls._nslookup.get_namespace(uri)
        ns[cls._tagname] = cls
        cls._qname = etree.QName(uri, cls._tagname)

    @classmethod
    def _resolve_nsmap(cls) -> Nsmap | None:
        for parent_cls in cls.__mro__:
            if not issubclass(parent_cls, BaseOxmlElement):
                continue
            if parent_cls._nsmap:
                return parent_cls._nsmap
        return None

    @classmethod
    def _register_attrs(cls) -> None:
        if cls._qname is not None:
            for attr_name, attr in _Registry.attrs(cls).items():
                attr.compute_qname()
                if cls._attrs is None:
                    cls._attrs = {}
                cls._attrs[attr_name] = attr

    @classmethod
    def _resolve_schemas(cls, schemas: SchemaSet | None = None) -> None:
        if schemas is not None:
            cls._schemas = schemas
        if cls._schemas is None:
            return
        schemas = cls._schemas
        current_schema: Type | Element | Child | None = None
        if cls._tagname is None:
            name = cls.__name__
            if not name.startswith("CT_"):
                return
            nsmap = cls._nsmap or {}
            ns = nsmap.get(cls._namespace)
            tuple_name = (ns, name)
            for type_schema in schemas.types:
                if type_schema.name == tuple_name:
                    current_schema = type_schema
                    break
        else:
            qn = cls.qname()
            tuple_name = (qn.namespace, qn.localname)
            for element_schema in schemas.elements:
                if element_schema.name == tuple_name:
                    current_schema = element_schema
                    break
            for type_schema in schemas.types:
                for child_schema in type_schema.children:
                    if child_schema.name == tuple_name:
                        current_schema = child_schema
                        break
        if current_schema is None:
            return
        _Registry.set_schema(cls, current_schema)
        attr_schemas = {a.name: a for a in current_schema.attributes}
        for attr in cls.attributes().values():
            if attr._qname is None:
                continue
            attr_qn = attr._qname
            attr_schema = attr_schemas.get(
                (attr_qn.namespace, attr_qn.localname)
            )
            if attr_schema:
                attr.set_schema(attr_schema)


class Attr:
    def __init__(self, attr_name: str) -> None:
        self._attr_name = attr_name

    def __set_name__(self, owner: type[BaseOxmlElement], name: str) -> None:
        if not issubclass(owner, BaseOxmlElement):
            raise TypeError(
                f"Derived {self.__class__} must be {BaseOxmlElement} subclass!"
            )
        self.owner = owner
        self.name = name
        self._qname: etree.QName | None = None
        self._schema: AttributeUse | None = None
        _Registry.register_attr(owner, name, self)

    @property
    def schema(self) -> AttributeUse | None:
        return self._schema

    @property
    def qname(self) -> etree.QName:
        if self._qname is None:
            self._qname = qname(self.owner._nsmap or {}, self._attr_name)
        return self._qname

    def set_schema(self, schema: AttributeUse) -> None:
        self._schema = schema

    def compute_qname(self) -> None:
        self._compute_qname(self._attr_name)

    def _compute_qname(self, attr_name: str) -> None:
        if self._qname is None and self.owner._nsmap is not None:
            self._qname = qname(self.owner._nsmap, attr_name)


class AttrRequired[T](Attr):
    def __init__(
        self,
        attr_name: str,
        simple_type: type[SimpleType[T]] = XsdAnySimpleType[str],  # type: ignore[assignment]
        fixed: str | None = None,
    ) -> None:
        super().__init__(attr_name)
        self.simple_type = simple_type
        self.fixed = fixed

    def __get__(
        self, element: BaseOxmlElement | None, owner: type | None = None
    ) -> T:
        if element is None:
            return self  # type: ignore[return-value]
        return element._attr_required(self)  # type: ignore[return-value]

    def __set__(self, element: BaseOxmlElement | None, py_value: Any) -> None:
        if element is None:
            return
        if py_value is None:
            raise ValueError("Required attribute cannot be set as None!")
        try:
            lexical = self.simple_type.stringify(py_value)
            if self.schema:
                self.schema.type.validate(lexical)
        except (ValueError, XsdStringifyError) as e:
            raise OxmlAttrRequiredError(
                f"Cannot set required attribute `{self.qname}` to `{element.__class__}`: `{e}`"
            )
        element.set(self.qname, lexical)


class AttrOptional[T](Attr):
    def __init__(
        self,
        attr_name: str,
        simple_type: type[SimpleType[T]] = XsdAnySimpleType[str],  # type: ignore[assignment]
        default: str | None = None,
    ) -> None:
        super().__init__(attr_name)
        self.simple_type = simple_type
        self.default = default

    def __get__(
        self, element: BaseOxmlElement | None, owner: type | None = None
    ) -> T | None:
        if element is None:
            return self  # type: ignore[return-value]
        return element._attr_optional(self)  # type: ignore[return-value]

    def __set__(self, element: BaseOxmlElement | None, py_value: Any) -> None:
        if element is None:
            return
        if py_value is None:
            element.attrib.pop(self.qname, None)
            return
        try:
            lexical = self.simple_type.stringify(py_value)
            if self.schema:
                self.schema.type.validate(lexical)
        except (ValueError, XsdStringifyError) as e:
            raise OxmlAttrOptionalError(
                f"Cannot set optional attribute `{self.qname}` to `{element.__class__}`: `{e}`"
            )
        element.set(self.qname, lexical)


class Content[T]:
    __slots__ = ("simple_type",)

    def __init__(
        self,
        simple_type: type[SimpleType[T]] = XsdAnySimpleType[str],  # type: ignore[assignment]
    ) -> None:
        self.simple_type = simple_type

    def __get__(
        self, element: BaseOxmlElement | None, owner: type | None = None
    ) -> T | None:
        if element is None:
            return self  # type: ignore[return-value]
        return element.tag_content(self.simple_type)

    def __set__(self, element: BaseOxmlElement | None, py_value: Any) -> None:
        if element is None:
            return
        if py_value is None:
            element.text = py_value
            return
        try:
            xml_value = self.simple_type.stringify(py_value)
            self.simple_type.validate_schema(xml_value)
        except (XsdValidationError, XsdStringifyError) as e:
            raise OxmlContentError(
                f"Cannot set content (text) to `{element.__class__}`: `{e}`"
            )
        element.text = xml_value


def elm_ns_cls_lookup(
    fallback_elm: type[BaseOxmlElement] = BaseOxmlElement,
) -> etree.ElementNamespaceClassLookup:
    """Build a namespace-aware class lookup with a default fallback.

    Args:
        fallback_elm (type[BaseOxmlElement]): Element class used for unknown
            namespaces/tags. Defaults to ``BaseOxmlElement``.

    Returns:
        etree.ElementNamespaceClassLookup: Lookup ready to be passed as
        ``nslookup=`` to element subclasses.
    """
    nslookup: etree.ElementNamespaceClassLookup = (
        etree.ElementNamespaceClassLookup()
    )
    nsfallback = etree.ElementDefaultClassLookup(element=fallback_elm)
    nslookup.set_fallback(nsfallback)
    return nslookup


def qname(nsmap: Nsmap, qn: str) -> etree.QName:
    tag_parts = qn.split(":")
    if len(tag_parts) == 2:
        tag_root, tag_name = tag_parts
        return etree.QName(nsmap[tag_root], tag_name)
    elif len(tag_parts) == 1:
        return etree.QName(None, tag_parts[0])
    raise ValueError(f"Not parsed tagname: {qn}")
