from pathlib import Path

from xsdkit import SchemaSet

from .mapping import SchemaMapping

_SCHEMAS_DIR = Path(__file__).parent
_OPC_SEARCH_PATH = _SCHEMAS_DIR / "opc"
_XMLT_SEARCH_PATH = _SCHEMAS_DIR / "xmlt"

_CORE_PROPS_MAPPING = {
    "http://dublincore.org/schemas/xmls/qdc/2003/04/02/dc.xsd": _OPC_SEARCH_PATH
    / "dc.xsd",
    "http://dublincore.org/schemas/xmls/qdc/2003/04/02/dcterms.xsd": _OPC_SEARCH_PATH
    / "dcterms.xsd",
    "http://dublincore.org/schemas/xmls/qdc/2003/04/02/dcmitype.xsd": _OPC_SEARCH_PATH
    / "dcmitype.xsd",
    "http://www.w3.org/2001/03/xml.xsd": _OPC_SEARCH_PATH / "xml.xsd",
}


def core_props_resolver(location: str, base: str | None) -> tuple[str, bytes]:
    if location in _CORE_PROPS_MAPPING:
        p = _CORE_PROPS_MAPPING[location]
        return str(p), p.read_bytes()
    if base:
        p = Path(base).parent / location
        if p.is_file():
            return str(p), p.read_bytes()
    p = _OPC_SEARCH_PATH / location
    return str(p), p.read_bytes()


# OPC
CONTENT_TYPES_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "opc-contentTypes.xsd", search_paths=[_OPC_SEARCH_PATH]
    )
)
CORE_PROPERTIES_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "opc-coreProperties.xsd",
        resolver=core_props_resolver,
    )
)
RELATIONSHIPS_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "opc-relationships.xsd", search_paths=[_OPC_SEARCH_PATH]
    )
)
# XMLT
SHARED_BIBLIOGRAPHY_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "shared-bibliography.xsd", search_paths=[_XMLT_SEARCH_PATH]
    )
)
SHARED_CXDP_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "shared-customXmlDataProperties.xsd", search_paths=[_XMLT_SEARCH_PATH]
    )
)
SHARED_DPC_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "shared-documentPropertiesCustom.xsd", search_paths=[_XMLT_SEARCH_PATH]
    )
)
SHARED_DPE_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "shared-documentPropertiesExtended.xsd",
        search_paths=[_XMLT_SEARCH_PATH],
    )
)
SHARED_DPVT_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "shared-documentPropertiesVariantTypes.xsd",
        search_paths=[_XMLT_SEARCH_PATH],
    )
)
WML_SCHEMAS = SchemaMapping(
    SchemaSet.from_file("wml.xsd", search_paths=[_XMLT_SEARCH_PATH])
)
MATH_SCHEMAS = SchemaMapping(
    SchemaSet.from_file("shared-math.xsd", search_paths=[_XMLT_SEARCH_PATH])
)
DRAWING_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "dml-wordprocessingDrawing.xsd", search_paths=[_XMLT_SEARCH_PATH]
    )
)
SCHEMA_LIBRARY_SCHEMAS = SchemaMapping(
    SchemaSet.from_file(
        "shared-customXmlSchemaProperties.xsd",
        search_paths=[_XMLT_SEARCH_PATH],
    )
)
