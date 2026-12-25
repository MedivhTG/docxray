# docxray stuff
# TODO: end file
# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.resources.schemas.schemas import MATH_SCHEMAS
from docxray2.xmlchemy import Nsmap

from .parser import Oxml

NSMAP: Nsmap = {"m": NAMESPACE.MATH}


class OxmlNSMath(Oxml, ns="m", nsmap=NSMAP, schemas=MATH_SCHEMAS):
    pass


# -------------------- COMPLEX TYPES --------------------


# TODO: end
class CT_OMathPara(OxmlNSMath):
    pass


# TODO: end
class CT_OMath(OxmlNSMath):
    pass


# TODO: end
class CT_Acc(OxmlNSMath):
    pass


# TODO: end
class CT_MathPr(OxmlNSMath):
    pass


# -------------------- ELEMENTS --------------------


class E_OMathPara(CT_OMathPara, tag="oMathPara"):
    pass


class E_OMath(CT_OMath, tag="oMath"):
    pass


class E_Acc(CT_Acc, tag="acc"):
    pass


class E_MathPr(CT_MathPr, tag="mathPr"):
    pass


# TODO: end
EG_OMathMathElements: list = [E_Acc]

# TODO: end
type EG_OMathMathElements_T = E_Acc
