# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.resources.schemas.schemas import MATH_SCHEMAS
from docxray2.xmlchemy import Nsmap

from .parser import Oxml

NSMAP: Nsmap = {"m": NAMESPACE.MATH}


class OxmlNSMath(Oxml, ns="m", nsmap=NSMAP, schemas=MATH_SCHEMAS):
    pass


class CT_OMathPara(OxmlNSMath):
    pass


class CT_OMath(OxmlNSMath):
    pass


# -------------------- ELEMENTS --------------------


class E_OMathPara(CT_OMathPara, tag="oMathPara"):
    pass


class E_OMath(CT_OMath, tag="oMath"):
    pass


EG_OMathMathElements: list = []
