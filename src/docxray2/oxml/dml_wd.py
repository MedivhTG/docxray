# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.resources.schemas.schemas import DRAWING_SCHEMAS
from docxray2.xmlchemy import Nsmap

from .parser import Oxml

NSMAP: Nsmap = {"wp": NAMESPACE.DRAWING}


class OxmlNSDrawing(Oxml, ns="wp", nsmap=NSMAP, schemas=DRAWING_SCHEMAS):
    pass


# -------------------- COMPLEX TYPES --------------------


# TODO: end
class CT_Inline(OxmlNSDrawing):
    pass


# TODO: end
class CT_Anchor(OxmlNSDrawing):
    pass


# -------------------- ELEMENTS --------------------


class E_Inline(CT_Inline, tag="inline"):
    pass


class E_Anchor(CT_Anchor, tag="anchor"):
    pass
