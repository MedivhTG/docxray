from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING, Self, TypeVar

from .pkg_uri import PkgURI
from .rel import Relationship, Relationships

if TYPE_CHECKING:
    from .package import Package

PART_T = TypeVar("PART_T", bound="Part")


class Part[PACK_T: Package]:
    PART_NAME_DEFAULT: PkgURI
    CONTENT_TYPE_DEFAULT: str
    RELATIONSHIP_TYPE_DEFAULT: str

    def __init__(
        self,
        part_name: PkgURI,
        content_type: str,
        blob: bytes | None = None,
        package: PACK_T | None = None,
    ) -> None:
        self._part_name = part_name
        self._content_type = content_type
        self._blob = blob
        self._package = package

    @property
    def part_name(self) -> PkgURI:
        return self._part_name

    @property
    def blob(self) -> bytes:
        return self._blob or b""

    @property
    def content_type(self) -> str:
        return self._content_type

    @property
    def package(self) -> PACK_T | None:
        return self._package

    @cached_property
    def rels(self) -> Relationships:
        return Relationships(self._part_name.baseURI)

    def part_related_by(
        self, rel_type: str, part_type: type[PART_T] = Self  # type: ignore[assignment]
    ) -> PART_T | None:
        part = self.rels.part_with_rel_type(rel_type)
        if part is None:
            return None
        assert isinstance(part, part_type)
        return part

    def parts_related_by(
        self, rel_type: str, part_type: type[PART_T] = Self  # type: ignore[assignment]
    ) -> list[PART_T]:
        parts = self.rels.parts_with_rel_type(rel_type)
        for part in parts:
            assert isinstance(part, part_type)
        return parts  # type: ignore[return-value]

    def load_rel(
        self,
        rel_type: str,
        target: Part | str,
        rel_id: str,
        is_external: bool = False,
    ) -> Relationship:
        return self.rels.add_relationship(
            rel_type, target, rel_id, is_external
        )

    def target_ref(self, rel_id: str) -> str:
        return self.rels[rel_id].target_ref

    def before_marshal(self) -> None:
        pass

    def after_unmarshal(self) -> None:
        pass

    @classmethod
    def load(
        cls,
        part_name: PkgURI,
        content_type: str,
        blob: bytes,
        package: PACK_T,
    ) -> Self:
        return cls(part_name, content_type, blob, package)
