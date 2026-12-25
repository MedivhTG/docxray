from xsdkit import Element, SchemaSet


class SchemaMapping:
    def __init__(self, schemas: SchemaSet) -> None:
        self.schemas = schemas
        self._globals: dict[tuple, Element] = {}
        self._locals: dict[tuple, Element] = {}
        self.remap()

    def get_schema(self, key: tuple) -> Element | None:
        schema = self._globals.get(key)
        if schema is not None:
            return schema
        return self._locals.get(key)

    def remap(self) -> None:
        for element_schema in self.schemas.elements:
            key = self._get_key(element_schema)
            self._globals[key] = element_schema
        for type_schema in self.schemas.types:
            for child_schema in type_schema.children:
                element_schema = child_schema.element
                key = self._get_key(element_schema)
                self._locals[key] = element_schema

    def _get_key(self, element_schema: Element) -> tuple:
        key: tuple = element_schema.name
        elm_type_name = element_schema.type.name
        if elm_type_name is None:
            raise ValueError("Is anon type")
        key += elm_type_name
        return key
