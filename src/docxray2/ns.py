"""XML namespace URIs for OOXML/Word documents, grouped by OPC part."""


# TODO: add other for all
class NAMESPACE_URI:
    """Namespace URIs for OOXML/Word package parts (class-level str constants)."""

    MEDIA_TYPES_STREAM = (
        "http://schemas.openxmlformats.org/package/2006/content-types"
    )
    CORE_PROPERTIES = "http://schemas.openxmlformats.org/package/2006/metadata/coreproperties"
    DIGITAL_SIGNATURES = (
        "http://schemas.openxmlformats.org/package/2006/digitalsignature"
    )
    RELATIONSHIPS = (
        "http://schemas.openxmlformats.org/package/2006/relationships"
    )


class MEDIA_TYPE:
    # Package-wide media types
    CORE_PROPERTIES = (
        "application/vnd.openxmlformats-package.core-properties+xml"
    )
    DIGITAL_SIGNATURE_CERTIFICATE = (
        "application/vnd.openxmlformats-package.digital-signature-certificate"
    )
    DIGITAL_SIGNATURE_ORIGIN = (
        "application/vnd.openxmlformats-package.digital-signature-origin"
    )
    DIGITAL_SIGNATURE_XML_SIGNATURE = "application/vnd.openxmlformats-package.digital-signature-xmlsignature+xml"
    RELATIONSHIPS = "application/vnd.openxmlformats-package.relationships+xml"
    # Fundamentals
    MAIN_DOCUMENT = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"
    EXTENDED_PROPERTIES = (
        "application/vnd.openxmlformats-officedocument.extended-properties+xml"
    )
    CUSTOM_PROPERTIES = (
        "application/vnd.openxmlformats-officedocument.custom-properties+xml"
    )
    CUSTOM_XML = (
        "application/vnd.openxmlformats-officedocument.customXmlProperties+xml"
    )
    # Other
    XML = "application/xml"
    PNG = "image/png"


class RELATIONSHIP_TYPE:
    MAIN_DOCUMENT = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"
    # This is a known erratum in ECMA-376 Part 4: URI defined wrong, here is real URI
    CORE_PROPERTIES = "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties"
    EXTENDED_PROPERTIES = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties"
    CUSTOM_PROPERTIES = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/custom-properties"
    CUSTOM_XML_DATA_STORAGE = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXml"
    CUSTOM_XML_DATA_STORAGE_PROPERTIES = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXmlProps"


class NAMESPACE:
    MAIN_DOCUMENT = (
        "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    )
    CORE_PROPERTIES = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
    EXTENDED_PROPERTIES = "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
    VARIANT_TYPES = (
        "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
    )
    CUSTOM_PROPERTIES = "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties"
    CUSTOM_XML = (
        "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
    )
    BIBLIOGRAPHY = (
        "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
    )
    MATH = "http://schemas.openxmlformats.org/officeDocument/2006/math"
    RELATIOSHIPS = (
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    )
    SCHEMA_LIBRARY = (
        "http://schemas.openxmlformats.org/schemaLibrary/2006/main"
    )
    DRAWING = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
    SHARED_TYPES = (
        "http://schemas.openxmlformats.org/officeDocument/2006/sharedTypes"
    )
    # W3C
    XML = "http://www.w3.org/XML/1998/namespace"
    XML_SCHEMA = "http://www.w3.org/2001/XMLSchema"
    XML_SCHEMA_INSTANCE = "http://www.w3.org/2001/XMLSchema-instance"
    # Dublin Core
    DUBLIN_CORE = "http://purl.org/dc/elements/1.1/"
    DUBLIN_CORE_TERMS = "http://purl.org/dc/terms/"
