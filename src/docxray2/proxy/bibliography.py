from __future__ import annotations

from typing import TYPE_CHECKING

# docxray stuff
from docxray2.oxml.shared_bibliography import E_Sources

from .base import DocxElementProxy

if TYPE_CHECKING:

    # docxray stuff
    from docxray2.parts.bibliography import (  # noqa: F401
        BibliographyPart,
    )


class Bibliography(DocxElementProxy[E_Sources, "BibliographyPart"]):
    pass
