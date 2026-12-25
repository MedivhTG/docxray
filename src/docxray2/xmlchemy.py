"""Main module for creating XML-elements"""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Callable
from typing import TYPE_CHECKING, Any, ClassVar, Literal, Self, TypeVar

from lxml import etree
from xsdkit import AttributeUse, Element, Type
from xsdkit.typing import XsdValue

from .exceptions import (
    OxmlAttrOptionalError,
    OxmlAttrRequiredError,
    OxmlContentError,
    OxmlSchemaValidationError,
)
from .serializers import xs_any

if TYPE_CHECKING:
    from .resources.schemas.mapping import SchemaMapping


T = TypeVar("T")
ELM_T = TypeVar("ELM_T", bound="BaseOxmlElement")

type Nsmap = dict[str | None, str]
type NsmapMode = Literal["single_ns_no_prefix", "single_ns", "full_nsmap"]
type Attrib = dict[str | etree.QName, Any]


class Content[T = str]:
    __slots__ = ("serializer",)

    def __init__(
        self,
        serializer: Callable[[Any], str] = xs_any,
    ) -> None:
        self.serializer = serializer

    def __get__(
        self, element: BaseOxmlElement | None, owner: type | None = None
    ) -> T:
        if element is None:
            return self  # type: ignore[return-value]
        return element._text()  # type: ignore[return-value]

    def __set__(self, element: BaseOxmlElement | None, py_value: Any) -> None:
        if element is None:
            return
        if py_value is None:
            element.text = ""
            return
        try:
            lexical = self.serializer(py_value)
            type_schema = _Registry.get_type_schema(element.__class__)
            if type_schema is None:
                element.text = lexical
                return
            if type_schema.is_simple:
                type_schema.validate(lexical)
        except ValueError as e:
            raise OxmlContentError(
                f"Cannot set content (text) to `{element.__class__}`: `{e}`"
            )
        element.text = lexical


class BaseOxmlElement(etree.ElementBase):
    _nslookup: ClassVar[etree.ElementNamespaceClassLookup | None] = None
    _nsmap: ClassVar[Nsmap | None] = None
    _namespace: ClassVar[str | None] = None
    _tagname: ClassVar[str | None] = None
    _qname: ClassVar[etree.QName | None] = None
    _attrs: ClassVar[dict[str, Attr] | None] = None
    _schemas: ClassVar[SchemaMapping | None] = None

    def __init_subclass__(
        cls,
        nslookup: etree.ElementNamespaceClassLookup | None = None,
        nsmap: Nsmap | None = None,
        ns: str | None = None,
        tag: str | None = None,
        schemas: SchemaMapping | None = None,
        schema_type: tuple[str | None, str] | None = None,
    ) -> None:
        super().__init_subclass__()
        cls._register_elm(nslookup, nsmap, ns, tag)
        cls._register_attrs()
        cls._resolve_schemas(schemas, schema_type)

    def __repr__(self) -> str:
        # Now we can watch right cls name in debug
        return super().__repr__().replace("Element", type(self).__name__, 1)

    content = Content()

    def full_text(self) -> str:
        return "".join(self.itertext())

    def many(self, *elements: type[ELM_T]) -> list[ELM_T]:
        return list(self.iterchildren(*[e.qname() for e in elements]))  # type: ignore[arg-type]

    def one(
        self,
        element: type[ELM_T],
        get_last: bool = False,
    ) -> ELM_T:
        return next(self.iterchildren(element.qname(), reversed=get_last))  # type: ignore[return-value]

    def one_or_none(
        self,
        element: type[ELM_T],
        get_last: bool = False,
    ) -> ELM_T | None:
        return next(self.iterchildren(element.qname(), reversed=get_last), None)  # type: ignore[return-value]

    def one_of(
        self,
        *elements: type[ELM_T],
        get_last: bool = False,
    ) -> ELM_T:
        return next(
            self.iterchildren(
                *[ch.qname() for ch in elements], reversed=get_last
            )
        )  # type: ignore[return-value]

    def one_of_or_none(
        self,
        *elements: type[ELM_T],
        get_last: bool = False,
    ) -> ELM_T | None:
        return next(
            self.iterchildren(
                *[ch.qname() for ch in elements], reversed=get_last
            ),
            None,
        )  # type: ignore[return-value]

    def to_string(self) -> bytes:
        return etree.tostring(self)

    def append_child(
        self, element: BaseOxmlElement, force_validation: bool = True
    ) -> None:
        self.append(element)  # pyright: ignore[reportArgumentType]
        try:
            self._validate_children(force_validation)
        except OxmlSchemaValidationError:
            self.remove_child(element, False)
            raise

    def insert_child(
        self,
        index: int,
        element: BaseOxmlElement,
        force_validation: bool = True,
    ) -> None:
        self.insert(index, element)  # pyright: ignore[reportArgumentType]
        try:
            self._validate_children(force_validation)
        except OxmlSchemaValidationError:
            self.remove_child(element, False)
            raise

    def replace_child(
        self,
        old_element: BaseOxmlElement,
        new_element: BaseOxmlElement,
        force_validation: bool = True,
    ) -> None:
        self.replace(
            old_element, new_element  # pyright: ignore[reportArgumentType]
        )
        try:
            self._validate_children(force_validation)
        except OxmlSchemaValidationError:
            self.replace(
                new_element, old_element  # pyright: ignore[reportArgumentType]
            )
            raise

    def upsert_child(
        self, old_element: BaseOxmlElement | None, new_element: BaseOxmlElement
    ) -> None:
        if old_element is None:
            self.append_child(new_element)
        else:
            self.replace_child(old_element, new_element)

    def remove_child(
        self, element: BaseOxmlElement, force_validation: bool = True
    ) -> None:
        idx = self.index(element)  # pyright: ignore[reportArgumentType]
        self.remove(element)  # pyright: ignore[reportArgumentType]
        try:
            self._validate_children(force_validation)
        except OxmlSchemaValidationError:
            self.insert_child(idx, element, False)
            raise

    def _validate_children(self, once: bool = True) -> None:
        if not hasattr(self, "_validated"):
            self._validated = False
        if once is True and self._validated is True:
            return
        type_schema = _Registry.get_type_schema(self.__class__)
        if type_schema is None:
            self._validated = True
            return
        names = []
        for child in self.iterchildren():
            qn = child.qname()
            names.append((qn.namespace, qn.localname))
        try:
            type_schema.accepts(names)
        except ValueError as e:
            raise OxmlSchemaValidationError(f"Schema validation fail: {e}")
        self._validated = True

    def _attr_required(self, attr: AttrReq) -> XsdValue:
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

    def _attr_optional(self, attr: AttrOpt) -> XsdValue | None:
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

    def _text(self) -> XsdValue:
        content = self.text
        if content is None:
            return ""
        type_schema = _Registry.get_type_schema(self.__class__)
        if type_schema is None:
            return content
        if type_schema.is_simple:
            return type_schema.validate(content)
        return content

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
        content: Any = None,
        parser: etree.XMLParser[ELM_T],
        nsmap_override: Nsmap | None = None,
        nsmap_mode: NsmapMode = "single_ns",
        attrib_update: Attrib | None = None,
    ) -> Self:
        # Create attributes
        attrib: Attrib = {}
        for attr in cls.attributes().values():
            if isinstance(attr, AttrReq):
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
        elm.content = content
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
    def _resolve_schemas(
        cls,
        schemas: SchemaMapping | None = None,
        schema_type: tuple[str | None, str] | None = None,
    ) -> None:
        if schemas is not None:
            cls._schemas = schemas
        if cls._schemas is None:
            return
        schemas = cls._schemas
        current_schema: Element | None = None
        qn = cls._qname
        if qn is None:
            return
        type_key = None
        if schema_type:
            type_key = schema_type
        else:
            base_cls = cls.__base__
            if (
                base_cls is not None
                and issubclass(base_cls, BaseOxmlElement)
                and base_cls._qname is None
            ):
                nsmap = base_cls._nsmap or {}
                type_key = (
                    nsmap.get(base_cls._namespace),
                    base_cls.__name__,
                )
        if type_key is not None:
            tuple_name = (qn.namespace, qn.localname) + type_key
        else:
            return
        current_schema = schemas.get_schema(tuple_name)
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
    def __init__(self, attr_name: str | None = None) -> None:
        self._attr_name = attr_name

    def __set_name__(self, owner: type[BaseOxmlElement], name: str) -> None:
        if not issubclass(owner, BaseOxmlElement):
            raise TypeError(
                f"Derived {self.__class__} must be {BaseOxmlElement} subclass!"
            )
        self.owner = owner
        self.name = name
        if self._attr_name is None:
            self._attr_name = name
        self._qname: etree.QName | None = None
        self._schema: AttributeUse | None = None
        _Registry.register_attr(owner, name, self)

    @property
    def attr_name(self) -> str:
        if self._attr_name is None:
            raise ValueError("Attribute name vas None")
        return self._attr_name

    @property
    def schema(self) -> AttributeUse | None:
        return self._schema

    @property
    def qname(self) -> etree.QName:
        if self._qname is None:
            self._qname = qname(self.owner._nsmap or {}, self.attr_name)
        return self._qname

    def set_schema(self, schema: AttributeUse) -> None:
        self._schema = schema

    def compute_qname(self) -> None:
        self._compute_qname(self.attr_name)

    def _compute_qname(self, attr_name: str) -> None:
        if self._qname is None and self.owner._nsmap is not None:
            self._qname = qname(self.owner._nsmap, attr_name)


class AttrReq[T = str](Attr):
    def __init__(
        self,
        attr_name: str | None = None,
        serializer: Callable[[Any], str] = xs_any,
        fixed: str | None = None,
    ) -> None:
        super().__init__(attr_name)
        self.serializer = serializer
        self.fixed = fixed

    def __get__(
        self, element: BaseOxmlElement | None, owner: type | None = None
    ) -> T:
        if element is None:
            return self  # type: ignore[return-value]
        return element._attr_required(self)  # type: ignore[return-value, arg-type]

    def __set__(self, element: BaseOxmlElement | None, py_value: Any) -> None:
        if element is None:
            return
        if py_value is None:
            raise ValueError("Required attribute cannot be set as None!")
        try:
            lexical = self.serializer(py_value)
            if self.schema:
                self.schema.type.validate(lexical)
        except ValueError as e:
            raise OxmlAttrRequiredError(
                f"Cannot set required attribute `{self.qname}` to `{element.__class__}`: `{e}`"
            )
        element.set(self.qname, lexical)


class AttrOpt[T = str](Attr):
    def __init__(
        self,
        attr_name: str | None = None,
        serializer: Callable[[Any], str | None] = xs_any,
        default: str | None = None,
    ) -> None:
        super().__init__(attr_name)
        self.serializer = serializer
        self.default = default

    def __get__(
        self, element: BaseOxmlElement | None, owner: type | None = None
    ) -> T | None:
        if element is None:
            return self  # type: ignore[return-value]
        return element._attr_optional(self)  # type: ignore[return-value, arg-type]

    def __set__(self, element: BaseOxmlElement | None, py_value: Any) -> None:
        if element is None:
            return
        if py_value is None:
            element.attrib.pop(self.qname, None)
            return
        try:
            lexical = self.serializer(py_value)
            if lexical is None:
                return
            if self.schema:
                self.schema.type.validate(lexical)
        except ValueError as e:
            raise OxmlAttrOptionalError(
                f"Cannot set optional attribute `{self.qname}` to `{element.__class__}`: `{e}`"
            )
        element.set(self.qname, lexical)


class _Registry:
    _attrs_map: dict[type[BaseOxmlElement], dict[str, Attr]] = {}
    _elm_schemas: dict[type[BaseOxmlElement], Element] = {}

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
        cls, elm_cls: type[BaseOxmlElement], schema: Element
    ) -> None:
        cls._elm_schemas[elm_cls] = schema

    @classmethod
    def get_schema(cls, elm_cls: type[BaseOxmlElement]) -> Element | None:
        return cls._elm_schemas.get(elm_cls)

    @classmethod
    def get_type_schema(cls, elm_cls: type[BaseOxmlElement]) -> Type | None:
        schema = cls.get_schema(elm_cls)
        if schema is None:
            return None
        return schema.type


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
