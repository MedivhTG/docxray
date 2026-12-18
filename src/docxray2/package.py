from functools import cached_property
from typing import TypeVar, cast
from uuid import uuid4

from .exceptions import DocxMissingPart
from .ns import NAMESPACE, RELATIONSHIP_TYPE
from .opc.oxml.parser import OpcOxml
from .opc.package import Package
from .opc.part import Part
from .opc.parts.base import OpcXmlPart
from .opc.parts.core_properties import CorePropertiesPart
from .oxml.parser import Oxml
from .parts.base import DocxXmlPart
from .parts.bibliography import BibliographyPart
from .parts.custom_file_properties import CustomFilePropertiesPart
from .parts.custom_xml_data import CustomXmlDataStoragePart
from .parts.custom_xml_data_properties import (
    CustomXmlDataStoragePropertiesPart,
)
from .parts.extended_file_properties import ExtendedFilePropertiesPart
from .parts.main_document import MainDocumentPart

PART_T = TypeVar("PART_T", bound=OpcXmlPart | DocxXmlPart)

NAMESPACE_TO_PART_INF: dict[str, type[DocxXmlPart]] = {
    NAMESPACE.BIBLIOGRAPHY: BibliographyPart
}


class DocxPackage(Package):
    def __init__(self) -> None:
        super().__init__()
        self._custom_xml_map: dict[str, Part] = {}

    @cached_property
    def main_document_part(self) -> MainDocumentPart:
        part = self.part_related_by(
            RELATIONSHIP_TYPE.MAIN_DOCUMENT, MainDocumentPart
        )
        if part is None:
            raise DocxMissingPart(
                f"Part `{RELATIONSHIP_TYPE.MAIN_DOCUMENT}` not found"
            )
        return part

    @property
    def core_properties_part(self) -> CorePropertiesPart | None:
        return self.part_related_by(
            RELATIONSHIP_TYPE.CORE_PROPERTIES, CorePropertiesPart
        )

    @property
    def extended_file_properties_part(
        self,
    ) -> ExtendedFilePropertiesPart | None:
        return self.part_related_by(
            RELATIONSHIP_TYPE.EXTENDED_PROPERTIES, ExtendedFilePropertiesPart
        )

    @property
    def custom_file_properties_part(self) -> CustomFilePropertiesPart | None:
        return self.part_related_by(
            RELATIONSHIP_TYPE.CUSTOM_PROPERTIES, CustomFilePropertiesPart
        )

    @property
    def bibliography_part(self) -> BibliographyPart | None:
        for part in self._custom_xml_map.values():
            if isinstance(part, BibliographyPart):
                return part
        return None

    def after_unmarshal(self) -> None:
        self._resolve_custom_xml_parts()

    def create_core_properties_part(self) -> CorePropertiesPart:
        return self._create_xml_part(CorePropertiesPart)

    def create_extended_file_properties_part(
        self,
    ) -> ExtendedFilePropertiesPart:
        return self._create_xml_part(ExtendedFilePropertiesPart)

    def create_custom_file_properties_part(self) -> CustomFilePropertiesPart:
        return self._create_xml_part(CustomFilePropertiesPart)

    def create_bibliography_part(self) -> BibliographyPart:
        part_num = self._next_custom_xml_part_num()
        bibliography_part = BibliographyPart(
            part_name=BibliographyPart.PART_NAME_DEFAULT.format_numbered(
                part_num
            ),
            content_type=BibliographyPart.CONTENT_TYPE_DEFAULT,
            element=BibliographyPart.ELEMENT.new(nsmap_mode="full_nsmap"),
        )
        self.main_document_part.rels.get_or_add(
            bibliography_part.RELATIONSHIP_TYPE_DEFAULT, bibliography_part
        )

        custom_xml_props_part = CustomXmlDataStoragePropertiesPart(
            part_name=CustomXmlDataStoragePropertiesPart.PART_NAME_DEFAULT.format_numbered(
                part_num
            ),
            content_type=CustomXmlDataStoragePropertiesPart.CONTENT_TYPE_DEFAULT,
            element=CustomXmlDataStoragePropertiesPart.ELEMENT.new(
                nsmap_mode="full_nsmap"
            ),
        )
        custom_xml_props_part.custom_xml_props.element.itemID = (
            self._next_custom_xml_item_id()
        )
        custom_xml_props_part.custom_xml_props._add_schema_ref(
            NAMESPACE.BIBLIOGRAPHY
        )
        bibliography_part.rels.get_or_add(
            custom_xml_props_part.RELATIONSHIP_TYPE_DEFAULT,
            custom_xml_props_part,
        )
        return bibliography_part

    def _next_custom_xml_part_num(self) -> int:
        return len(self._custom_xml_map) + 1

    def _next_custom_xml_item_id(self) -> str:
        while True:
            uuid = f"{{{str(uuid4()).upper()}}}"
            if uuid not in self._custom_xml_map:
                return uuid

    def _create_xml_part(self, part_xml_cls: type[PART_T]) -> PART_T:
        elm_cls = cast(
            "type[OpcOxml | Oxml]",
            part_xml_cls.ELEMENT,  # pyright: ignore[reportGeneralTypeIssues]
        )
        part_xml = part_xml_cls(
            part_name=part_xml_cls.PART_NAME_DEFAULT,
            content_type=part_xml_cls.CONTENT_TYPE_DEFAULT,
            element=elm_cls.new(nsmap_mode="full_nsmap"),
        )
        self.rels.get_or_add(part_xml_cls.RELATIONSHIP_TYPE_DEFAULT, part_xml)
        return part_xml

    def _resolve_custom_xml_parts(self) -> None:
        custom_xml_parts: list[CustomXmlDataStoragePart] = []
        for part in self.parts:
            if isinstance(part, CustomXmlDataStoragePart):
                custom_xml_parts.append(part)

        for custom_xml_part in custom_xml_parts:
            custom_xml_props_part = custom_xml_part.part_related_by(
                RELATIONSHIP_TYPE.CUSTOM_XML_DATA_STORAGE_PROPERTIES,
                CustomXmlDataStoragePropertiesPart,
            )
            if custom_xml_props_part is None:
                custom_xml_part.setup_part_class(Part)
                continue
            custom_xml_props = custom_xml_props_part.custom_xml_props
            item_id = custom_xml_props.item_id
            if item_id in self._custom_xml_map:
                raise ValueError(
                    f"GUID of custom xml part must be unique! Occured twice: {item_id}"
                )
            ns = custom_xml_props.namespaces
            if len(ns) != 1:
                custom_xml_part.setup_part_class(Part)
                continue
            PartClass = NAMESPACE_TO_PART_INF.get(ns[0])
            if PartClass is None:
                custom_xml_part.setup_part_class(Part)
                continue
            custom_xml_part.setup_part_class(PartClass)
            self._custom_xml_map[item_id] = custom_xml_part
