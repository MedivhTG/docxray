# mypy: disable-error-code="arg-type"
# mypy: disable-error-code="return-value"
# ty: ignore[invalid-explicit-return]
from __future__ import annotations

from datetime import datetime

# docxray stuff
import docxray2.enums as E
from docxray2.ns import NAMESPACE
from docxray2.resources.schemas.schemas import WML_SCHEMAS
from docxray2.serializers import (
    UnionSerializer,
    xs_base64_binary,
    xs_boolean,
    xs_datetime,
    xs_hex_binary,
)
from docxray2.xmlchemy import AttrOpt, AttrReq, Nsmap

from .dml_wd import E_Anchor, E_Inline
from .parser import Oxml
from .shared_cxsp import E_SchemaLibrary
from .shared_math import (
    E_MathPr,
    E_OMath,
    E_OMathPara,
    EG_OMathMathElements,
    EG_OMathMathElements_T,
)

NSMAP: Nsmap = {
    "r": NAMESPACE.RELATIOSHIPS,
    "sl": NAMESPACE.SCHEMA_LIBRARY,
    "wp": NAMESPACE.DRAWING,
    "w": NAMESPACE.MAIN_DOCUMENT,
    "m": NAMESPACE.MATH,
    "xml": NAMESPACE.XML,
}


class OxmlNSWml(Oxml, ns="w", nsmap=NSMAP, schemas=WML_SCHEMAS):
    pass


# -------------------- CACHED --------------------

ST_HexColor_SER = UnionSerializer(E.SE_HEX_COLOR_AUTO, xs_hex_binary)
ST_OnOff = UnionSerializer(E.SE_ON_OFF_1, xs_boolean)

# -------------------- COMPLEX TYPES --------------------


class CT_Empty(OxmlNSWml):
    pass


class CT_OnOff(OxmlNSWml):
    val = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)


class CT_LongHexNumber(OxmlNSWml):
    val = AttrReq[bytes](serializer=xs_hex_binary)


class CT_Charset(OxmlNSWml):
    val = AttrOpt[bytes](serializer=xs_hex_binary)
    characterSet = AttrOpt("characterSet", default="ISO-8859-1")


class CT_DocumentBase(OxmlNSWml):
    pass


class CT_Document(CT_DocumentBase):
    pass


class CT_DecimalNumber(OxmlNSWml):
    val = AttrReq[int]()


class CT_UnsignedDecimalNumber(OxmlNSWml):
    val = AttrReq[int]()


class CT_DecimalNumberOrPrecent(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_TwipsMeasure(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_SignedTwipsMeasure(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_PixelsMeasure(OxmlNSWml):
    val = AttrReq[int]()


class CT_HpsMeasure(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_SignedHpsMeasure(OxmlNSWml):
    val = AttrReq[int | str]()


class CT_MacroName(OxmlNSWml):
    val = AttrReq()


class CT_String(OxmlNSWml):
    val = AttrReq()


class CT_TextScale(OxmlNSWml):
    val = AttrOpt[str | int]()


class CT_Highlight(OxmlNSWml):
    val = AttrReq[E.SE_HIGHLIGHT_COLOR]()


class CT_Color(OxmlNSWml):
    val = AttrReq[E.SE_HEX_COLOR_AUTO | bytes](serializer=ST_HexColor_SER)
    themeColor = AttrOpt[E.SE_THEME_COLOR]()
    themeTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeShade = AttrOpt[bytes](serializer=xs_hex_binary)


class CT_Lang(OxmlNSWml):
    val = AttrReq()


class CT_Guid(OxmlNSWml):
    val = AttrReq()


class CT_Underline(OxmlNSWml):
    val = AttrOpt[E.SE_UNDERLINE]()
    color = AttrOpt[E.SE_HEX_COLOR_AUTO | bytes](
        serializer=ST_HexColor_SER, default="auto"
    )
    themeColor = AttrOpt[E.SE_THEME_COLOR]()
    themeTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeShade = AttrOpt[bytes](serializer=xs_hex_binary)


class CT_TextEffect(OxmlNSWml):
    val = AttrReq[E.SE_TEXT_EFFECT]()


class CT_Border(OxmlNSWml):
    val = AttrReq[E.SE_BORDER]()
    color = AttrOpt[E.SE_HEX_COLOR_AUTO | bytes](
        serializer=ST_HexColor_SER, default="auto"
    )
    themeColor = AttrOpt[E.SE_THEME_COLOR]()
    themeTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeShade = AttrOpt[bytes](serializer=xs_hex_binary)
    sz = AttrOpt[int]()
    space = AttrOpt[int]()
    shadow = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    frame = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)


class CT_Shd(OxmlNSWml):
    val = AttrReq[E.SE_SHD]()
    color = AttrOpt[E.SE_HEX_COLOR_AUTO | bytes](serializer=ST_HexColor_SER)
    themeColor = AttrOpt[E.SE_THEME_COLOR]()
    themeTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeShade = AttrOpt[bytes](serializer=xs_hex_binary)
    fill = AttrOpt[E.SE_HEX_COLOR_AUTO | bytes](serializer=ST_HexColor_SER)
    themeFill = AttrOpt[E.SE_THEME_COLOR]()
    themeFillTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeFillShade = AttrOpt[bytes](serializer=xs_hex_binary)


class CT_VerticalAlignRun(OxmlNSWml):
    val = AttrReq[E.SE_VERTICAL_ALIGN_RUN]()


class CT_FitText(OxmlNSWml):
    val = AttrReq[int | str]()
    id = AttrOpt[int]()


class CT_Em(OxmlNSWml):
    val = AttrReq[E.SE_EM]()


class CT_Language(OxmlNSWml):
    val = AttrOpt()
    eastAsia = AttrOpt()
    bidi = AttrOpt()


class CT_EastAsianLayout(OxmlNSWml):
    id = AttrOpt[int]()
    combine = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    combineBrackets = AttrOpt[E.SE_COMBINE_BRACKETS]()
    vert = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    vertCompress = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)


class CT_FramePr(OxmlNSWml):
    dropCap = AttrOpt[E.SE_DROP_CAP]()
    lines = AttrOpt[int]()
    w = AttrOpt[int | str]()
    h = AttrOpt[int | str]()
    vSpace = AttrOpt[int | str]()
    hSpace = AttrOpt[int | str]()
    wrap = AttrOpt[E.SE_WRAP]()
    hAnchor = AttrOpt[E.SE_H_ANCHOR]()
    vAnchor = AttrOpt[E.SE_V_ANCHOR]()
    x = AttrOpt[int | str]()
    xAlign = AttrOpt[E.SE_X_ALIGN]()
    y = AttrOpt[int | str]()
    yAlign = AttrOpt[E.SE_Y_ALIGN]()
    hRule = AttrOpt[E.SE_HEIGHT_RULE]()
    anchorLock = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)


class CT_TabStop(OxmlNSWml):
    val = AttrReq[E.SE_TAB_JC]()
    leader = AttrOpt[E.SE_TAB_TLC]()
    pos = AttrOpt[int | str]()


class CT_Spacing(OxmlNSWml):
    before = AttrOpt[int | str](default="0")
    beforeLines = AttrOpt[int](default="0")
    beforeAutospacing = AttrOpt[bool | E.SE_ON_OFF_1](
        serializer=ST_OnOff, default="off"
    )
    after = AttrOpt[int | str](default="0")
    afterLines = AttrOpt[int](default="0")
    afterAutospacing = AttrOpt[bool | E.SE_ON_OFF_1](
        serializer=ST_OnOff, default="off"
    )
    lines = AttrOpt[int | str](default="0")
    lineRule = AttrOpt[E.SE_LINE_SPACING_RULE](default="auto")


class CT_Ind(OxmlNSWml):
    start = AttrOpt[int | str]()
    startChars = AttrOpt[int]()
    end = AttrOpt[int | str]()
    endChars = AttrOpt[int]()
    left = AttrOpt[int | str]()
    leftChars = AttrOpt[int]()
    right = AttrOpt[int | str]()
    rightChars = AttrOpt[int]()
    hanging = AttrOpt[int | str]()
    hangingChars = AttrOpt[int]()
    firstLine = AttrOpt[int | str]()
    firstLineChars = AttrOpt[int]()


class CT_Jc(OxmlNSWml):
    val = AttrReq[E.SE_JC]()


class CT_JcTable(OxmlNSWml):
    val = AttrReq[E.SE_JC_TABLE]()


class CT_View(OxmlNSWml):
    val = AttrReq[E.SE_VIEW]()


class CT_Zoom(OxmlNSWml):
    val = AttrOpt[E.SE_ZOOM]()
    percent = AttrReq[int | str]()


class CT_WritingStyle(OxmlNSWml):
    lang = AttrReq()
    vendorID = AttrReq()
    dllVersion = AttrReq()
    nlCheck = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff, default="off")
    checkStyle = AttrReq[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    appName = AttrReq()


class CT_Proof(OxmlNSWml):
    spelling = AttrOpt[E.SE_PROOF]()
    grammar = AttrOpt[E.SE_PROOF]()


class CT_DocType(OxmlNSWml):
    val = AttrReq()


class CT_DocProtect(OxmlNSWml):
    edit = AttrOpt[E.SE_DOC_PROTECT]()
    formatting = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    enforcement = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    # AG_Password
    algorithmName = AttrOpt()
    hashValue = AttrOpt[bytes](serializer=xs_base64_binary)
    saltValue = AttrOpt[bytes](serializer=xs_base64_binary)
    spinCount = AttrOpt[int]()
    # AG_TransitionalPassword
    cryptProviderType = AttrOpt[E.SE_CRYPT_PROV]()
    cryptAlgorithmClass = AttrOpt[E.SE_ALG_CLASS]()
    cryptAlgorithmType = AttrOpt[E.SE_ALG_TYPE]()
    cryptAlgorithmSid = AttrOpt[int]()
    cryptSpinCount = AttrOpt[int]()
    cryptProvider = AttrOpt()
    algIdExt = AttrOpt[bytes](serializer=xs_hex_binary)
    algIdExtSource = AttrOpt()
    cryptProviderTypeExt = AttrOpt[bytes](serializer=xs_hex_binary)
    cryptProviderTypeExtSource = AttrOpt()
    hash = AttrOpt[bytes](serializer=xs_base64_binary)
    salt = AttrOpt[bytes](serializer=xs_base64_binary)


class CT_MailMergeDocType(OxmlNSWml):
    val = AttrReq[E.SE_MAIL_MERGE_DOC_TYPE]()


class CT_MailMergeDataType(OxmlNSWml):
    val = AttrReq()


class CT_MailMergeDest(OxmlNSWml):
    val = AttrReq[E.SE_MAIL_MERGE_DEST]()


class CT_MailMergeOdsoFMDFieldType(OxmlNSWml):
    val = AttrReq[E.SE_MAIL_MERGE_ODSO_FMD_FIELD_TYPE]()


class CT_TrackChangesView(OxmlNSWml):
    markup = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    comments = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    insDel = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    formatting = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    inkAnnotations = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)


class CT_Kinsoku(OxmlNSWml):
    lang = AttrReq()
    val = AttrReq()


class CT_TextDirection(OxmlNSWml):
    val = AttrReq[E.SE_TEXT_DIRECTION]()


class CT_TextAlignment(OxmlNSWml):
    val = AttrReq[E.SE_TEXT_ALIGNMENT]()


class CT_Markup(OxmlNSWml):
    id = AttrReq[int]()


class CT_TrackChange(CT_Markup):
    author = AttrReq()
    date = AttrOpt[datetime](serializer=xs_datetime)


class CT_CellMergeTrackChange(CT_TrackChange):
    vMerge = AttrOpt[E.SE_ANNOTATION_V_MERGE]()
    vMergeOrig = AttrOpt[E.SE_ANNOTATION_V_MERGE]()


class CT_TrackChangeRange(CT_TrackChange):
    displacedByCustomXml = AttrOpt[E.SE_DISPLACED_BY_CUSTOM_XML]()


class CT_MarkupRange(CT_Markup):
    displacedByCustomXml = AttrOpt[E.SE_DISPLACED_BY_CUSTOM_XML]()


class CT_BookmarkRange(CT_MarkupRange):
    colFirst = AttrOpt[int]()
    colLast = AttrOpt[int]()


class CT_Bookmark(CT_BookmarkRange):
    name = AttrReq()


class CT_MoveBookmark(CT_Bookmark):
    author = AttrReq()
    date = AttrReq[datetime](serializer=xs_datetime)


class CT_Comment(CT_TrackChange):
    initials = AttrOpt()

    @property
    def comment(self) -> list[EG_BlockLevelElts_T]:
        return self.many(*EG_BlockLevelElts)


class CT_TrackChangeNumbering(CT_TrackChange):
    original = AttrOpt()


class CT_TblPrExChange(CT_TrackChange):
    @property
    def tblPrEx(self) -> E_TblPrExBase:
        return self.one(E_TblPrExBase)


class CT_TcPrChange(CT_TrackChange):
    @property
    def tcPr(self) -> E_TcPrInner:
        return self.one(E_TcPrInner)


class CT_TrPrChange(CT_TrackChange):
    @property
    def trPr(self) -> E_TrPrBase:
        return self.one(E_TrPrBase)


class CT_TblGridChange(CT_Markup):
    @property
    def tblGrid(self) -> E_TblGridBase:
        return self.one(E_TblGridBase)


class CT_TblPrChange(CT_TrackChange):
    @property
    def tblPr(self) -> E_TBlPrBase:
        return self.one(E_TBlPrBase)


class CT_SectPrChange(CT_TrackChange):
    @property
    def sectPr(self) -> E_SectPrBase:
        return self.one(E_SectPrBase)


class CT_PPrChange(CT_TrackChange):
    @property
    def pPr(self) -> E_PPrChangeBase:
        return self.one(E_PPrChangeBase)


class CT_RPrChange(CT_TrackChange):
    @property
    def rPr(self) -> E_RPrOriginal:
        return self.one(E_RPrOriginal)


class CT_ParaRPrChange(CT_TrackChange):
    @property
    def rPr(self) -> E_ParaRPrOriginal:
        return self.one(E_ParaRPrOriginal)


class CT_RunTrackChange(CT_TrackChange):
    @property
    def run_track_changes(
        self,
    ) -> list[EG_ContentRunContent_T | EG_OMathMathElements_T]:
        return self.many(*EG_ContentRunContent, *EG_OMathMathElements)


class CT_NumPr(OxmlNSWml):
    @property
    def ilvl(self) -> E_Ilvl | None:
        return self.one_or_none(E_Ilvl)

    @property
    def numId(self) -> E_NumId | None:
        return self.one_or_none(E_NumId)

    @property
    def numberingChange(self) -> E_NumberingChange | None:
        return self.one_or_none(E_NumberingChange)

    @property
    def ins(self) -> E_InsTrackChange | None:
        return self.one_or_none(E_InsTrackChange)


class CT_PBdr(OxmlNSWml):
    @property
    def top(self) -> E_TopBorder | None:
        return self.one_or_none(E_TopBorder)

    @property
    def left(self) -> E_LeftBorder | None:
        return self.one_or_none(E_LeftBorder)

    @property
    def bottom(self) -> E_BottomBorder | None:
        return self.one_or_none(E_BottomBorder)

    @property
    def right(self) -> E_RightBorder | None:
        return self.one_or_none(E_RightBorder)

    @property
    def between(self) -> E_Between | None:
        return self.one_or_none(E_Between)

    @property
    def bar(self) -> E_Bar | None:
        return self.one_or_none(E_Bar)


class CT_Tabs(OxmlNSWml):
    @property
    def tabs(self) -> list[E_TabStop]:
        return self.many(E_TabStop)


class CT_TextboxTightWrap(OxmlNSWml):
    val = AttrReq[E.SE_TEXTBOX_TIGHT_WRAP]()


class CT_PPrBase(OxmlNSWml):
    @property
    def pStyle(self) -> E_PStyle | None:
        return self.one_or_none(E_PStyle)

    @property
    def keepNext(self) -> E_KeepNext | None:
        return self.one_or_none(E_KeepNext)

    @property
    def keepLines(self) -> E_KeepLines | None:
        return self.one_or_none(E_KeepLines)

    @property
    def pageBreakBefore(self) -> E_PageBreakBefore | None:
        return self.one_or_none(E_PageBreakBefore)

    @property
    def framePr(self) -> E_FramePr | None:
        return self.one_or_none(E_FramePr)

    @property
    def widowControl(self) -> E_WidowControl | None:
        return self.one_or_none(E_WidowControl)

    @property
    def numPr(self) -> E_NumPr | None:
        return self.one_or_none(E_NumPr)

    @property
    def suppressLineNumbers(self) -> E_SuppressLineNumbers | None:
        return self.one_or_none(E_SuppressLineNumbers)

    @property
    def pBdr(self) -> E_PBdr | None:
        return self.one_or_none(E_PBdr)

    @property
    def shd(self) -> E_Shd | None:
        return self.one_or_none(E_Shd)

    @property
    def tabs(self) -> E_Tabs | None:
        return self.one_or_none(E_Tabs)

    @property
    def suppressAutoHyphens(self) -> E_SuppressAutoHyphens | None:
        return self.one_or_none(E_SuppressAutoHyphens)

    @property
    def kinsoku(self) -> E_Kinsoku | None:
        return self.one_or_none(E_Kinsoku)

    @property
    def wordWrap(self) -> E_WordWrap | None:
        return self.one_or_none(E_WordWrap)

    @property
    def overflowPunct(self) -> E_OverflowPunct | None:
        return self.one_or_none(E_OverflowPunct)

    @property
    def topLinePunct(self) -> E_TopLinePunct | None:
        return self.one_or_none(E_TopLinePunct)

    @property
    def autoSpaceDE(self) -> E_AutoSpaceDE | None:
        return self.one_or_none(E_AutoSpaceDE)

    @property
    def autoSpaceDN(self) -> E_AutoSpaceDN | None:
        return self.one_or_none(E_AutoSpaceDN)

    @property
    def bidi(self) -> E_Bidi | None:
        return self.one_or_none(E_Bidi)

    @property
    def adjustRightInd(self) -> E_AdjustRightInd | None:
        return self.one_or_none(E_AdjustRightInd)

    @property
    def snapToGrid(self) -> E_SnapToGrid | None:
        return self.one_or_none(E_SnapToGrid)

    @property
    def spacing(self) -> E_Spacing | None:
        return self.one_or_none(E_Spacing)

    @property
    def ind(self) -> E_Ind | None:
        return self.one_or_none(E_Ind)

    @property
    def contextualSpacing(self) -> E_ContextualSpacing | None:
        return self.one_or_none(E_ContextualSpacing)

    @property
    def mirrorIndents(self) -> E_MirrorIndents | None:
        return self.one_or_none(E_MirrorIndents)

    @property
    def suppressOverlap(self) -> E_SuppressOverlap | None:
        return self.one_or_none(E_SuppressOverlap)

    @property
    def jc(self) -> E_Jc | None:
        return self.one_or_none(E_Jc)

    @property
    def textDirection(self) -> E_TextDirection | None:
        return self.one_or_none(E_TextDirection)

    @property
    def textAlignment(self) -> E_TextAlignment | None:
        return self.one_or_none(E_TextAlignment)

    @property
    def textboxTightWrap(self) -> E_TextboxTightWrap | None:
        return self.one_or_none(E_TextboxTightWrap)

    @property
    def outlineLvl(self) -> E_OutlineLvl | None:
        return self.one_or_none(E_OutlineLvl)

    @property
    def divId(self) -> E_DivId | None:
        return self.one_or_none(E_DivId)

    @property
    def cnfStyle(self) -> E_CnfStyle | None:
        return self.one_or_none(E_CnfStyle)


class CT_PPr(CT_PPrBase):
    @property
    def rPr(self) -> E_ParaRPr | None:
        return self.one_or_none(E_ParaRPr)

    @property
    def sectPr(self) -> E_SectPr | None:
        return self.one_or_none(E_SectPr)

    @property
    def pPrChange(self) -> E_PPrChange | None:
        return self.one_or_none(E_PPrChange)


class CT_PPrGeneral(CT_PPrBase):
    @property
    def pPrChange(self) -> E_PPrChange | None:
        return self.one_or_none(E_PPrChange)


class CT_Control(OxmlNSWml):
    name = AttrOpt()
    shapeid = AttrOpt()
    id = AttrOpt("r:id")


# TODO: add VML, OfficeDrawing as selected elements
class CT_Background(OxmlNSWml):
    color = AttrOpt[E.SE_HEX_COLOR_AUTO | bytes](
        serializer=ST_HexColor_SER, default="auto"
    )
    themeColor = AttrOpt[E.SE_THEME_COLOR]()
    themeTint = AttrOpt[bytes](serializer=xs_hex_binary)
    themeShade = AttrOpt[bytes](serializer=xs_hex_binary)

    @property
    def drawing(self) -> E_Drawing | None:
        return self.one_or_none(E_Drawing)


class CT_Rel(OxmlNSWml):
    id = AttrReq("r:id")


# TODO: add VML, OfficeDrawing as selected elements
class CT_Object(OxmlNSWml):
    @property
    def drawing(self) -> E_Drawing | None:
        return self.one_or_none(E_Drawing)

    @property
    def obj(self) -> E_Control | E_ObjectLink | E_ObjectEmbed | E_Movie | None:
        return self.one_of_or_none(
            E_Control, E_ObjectLink, E_ObjectEmbed, E_Movie
        )


# TODO: add VML, OfficeDrawing as selected elements
class CT_Picture(OxmlNSWml):
    @property
    def movie(self) -> E_Movie | None:
        return self.one_or_none(E_Movie)

    @property
    def control(self) -> E_Control | None:
        return self.one_or_none(E_Control)


class CT_ObjectEmbed(OxmlNSWml):
    drawAspect = AttrOpt[E.SE_OBJECT_DRAW_ASPECT]()
    id = AttrReq("r:id")
    progId = AttrOpt()
    shapeId = AttrOpt()
    fieldCodes = AttrOpt()


class CT_ObjectLink(CT_ObjectEmbed):
    updateMode = AttrReq[E.SE_OBJECT_UPDATE_MODE]()
    lockedField = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)


class CT_Drawing(OxmlNSWml):
    @property
    def drawings(self) -> list[E_Anchor | E_Inline]:
        return self.many(E_Anchor, E_Inline)


class CT_SimpleField(OxmlNSWml):
    instr = AttrReq()
    fldLock = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    dirty = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)

    @property
    def fldData(self) -> E_FldData | None:
        return self.one_or_none(E_FldData)

    @property
    def p_content(self) -> list[EG_PContent_T]:
        return self.many(*EG_PContent)


class CT_FFTextType(OxmlNSWml):
    val = AttrReq[E.SE_FF_TEXT_TYPE]()


class CT_FFName(OxmlNSWml):
    val = AttrOpt()


class CT_FldChar(OxmlNSWml):
    fldCharType = AttrReq[E.SE_FLD_CHAR_TYPE]()
    fldLock = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    dirty = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)

    @property
    def fldData(self) -> E_FldData | None:
        return self.one_or_none(E_FldData)

    @property
    def ffData(self) -> E_FFData | None:
        return self.one_or_none(E_FFData)

    @property
    def numberingChange(self) -> E_NumberingChange | None:
        return self.one_or_none(E_NumberingChange)


class CT_Hyperlink(OxmlNSWml):
    tgtFrame = AttrOpt()
    tooltip = AttrOpt()
    docLocation = AttrOpt()
    history = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    anchor = AttrOpt()
    id = AttrReq("r:id")

    @property
    def p_content(self) -> list[EG_PContent_T]:
        return self.many(*EG_PContent)


class CT_FFData(OxmlNSWml):
    @property
    def name(self) -> E_FFName | None:
        return self.one_or_none(E_FFName)

    @property
    def label(self) -> E_Label | None:
        return self.one_or_none(E_Label)

    @property
    def tabIndex(self) -> E_TabIndex | None:
        return self.one_or_none(E_TabIndex)

    @property
    def enabled(self) -> E_Enabled | None:
        return self.one_or_none(E_Enabled)

    @property
    def calcOnExit(self) -> E_CalcOnExit | None:
        return self.one_or_none(E_CalcOnExit)

    @property
    def entryMacro(self) -> E_EntryMacro | None:
        return self.one_or_none(E_EntryMacro)

    @property
    def exitMacro(self) -> E_ExitMacro | None:
        return self.one_or_none(E_ExitMacro)

    @property
    def helpText(self) -> E_HelpText | None:
        return self.one_or_none(E_HelpText)

    @property
    def statusText(self) -> E_StatusText | None:
        return self.one_or_none(E_StatusText)

    @property
    def field_kind(self) -> E_FFCheckBox | E_FFDDList | E_FFTextInput | None:
        return self.one_of_or_none(E_FFCheckBox, E_FFDDList, E_FFTextInput)


class CT_FFHelpText(OxmlNSWml):
    type = AttrOpt[E.SE_INFO_TEXT_TYPE]()
    val = AttrOpt()


class CT_FFStatusText(OxmlNSWml):
    type = AttrOpt[E.SE_INFO_TEXT_TYPE]()
    val = AttrOpt()


class CT_FFCheckBox(OxmlNSWml):
    @property
    def size(self) -> E_Size | E_SizeAuto:
        return self.one_of(E_Size, E_SizeAuto)

    @property
    def default(self) -> E_DefaultOnOff | None:
        return self.one_or_none(E_DefaultOnOff)

    @property
    def checked(self) -> E_Checked | None:
        return self.one_or_none(E_Checked)


class CT_FFDDList(OxmlNSWml):
    @property
    def result(self) -> E_Result | None:
        return self.one_or_none(E_Result)

    @property
    def default(self) -> E_DefaultDecimal | None:
        return self.one_or_none(E_DefaultDecimal)

    @property
    def listEntries(self) -> list[E_ListEntry]:
        return self.many(E_ListEntry)


class CT_FFTextInput(OxmlNSWml):
    @property
    def type(self) -> E_Type | None:
        return self.one_or_none(E_Type)

    @property
    def default(self) -> E_DefaultString | None:
        return self.one_or_none(E_DefaultString)

    @property
    def maxLength(self) -> E_MaxLength | None:
        return self.one_or_none(E_MaxLength)

    @property
    def format(self) -> E_Format | None:
        return self.one_or_none(E_Format)


class CT_SectType(OxmlNSWml):
    val = AttrOpt[E.SE_SECTION_MARK]()


class CT_PaperSource(OxmlNSWml):
    first = AttrOpt[int]()
    other = AttrOpt[int]()


class CT_PageSz(OxmlNSWml):
    w = AttrOpt[int | str]()
    h = AttrOpt[int | str]()
    orient = AttrOpt[E.SE_PAGE_ORIENTATION]()
    code = AttrOpt[int]()


class CT_PageMar(OxmlNSWml):
    top = AttrReq[int | str]()
    right = AttrReq[int | str]()
    bottom = AttrReq[int | str]()
    left = AttrReq[int | str]()
    header = AttrReq[int | str]()
    footer = AttrReq[int | str]()
    gutter = AttrReq[int | str]()


class CT_PageBorders(OxmlNSWml):
    zOrder = AttrOpt[E.SE_PAGE_BORDER_Z_ORDER](default="front")
    display = AttrOpt[E.SE_PAGE_BORDER_DISPLAY]()
    offsetFrom = AttrOpt[E.SE_PAGE_BORDER_OFFSET](default="text")

    @property
    def top(self) -> E_TopPageBorder | None:
        return self.one_or_none(E_TopPageBorder)

    @property
    def left(self) -> E_LeftPageBorder | None:
        return self.one_or_none(E_LeftPageBorder)

    @property
    def bottom(self) -> E_BottomPageBorder | None:
        return self.one_or_none(E_BottomPageBorder)

    @property
    def right(self) -> E_RightPageBorder | None:
        return self.one_or_none(E_RightPageBorder)


class CT_PageBorder(CT_Border):
    id = AttrOpt("r:id")


class CT_BottomPageBorder(CT_PageBorder):
    bottomLeft = AttrOpt("r:bottomLeft")
    bottomRight = AttrOpt("r:bottomRight")


class CT_TopPageBorder(CT_PageBorder):
    topLeft = AttrOpt("r:topLeft")
    topRight = AttrOpt("r:topRight")


class CT_LineNumber(OxmlNSWml):
    countBy = AttrOpt[int]()
    start = AttrOpt[int](default="1")
    distance = AttrOpt[int | str]()
    restart = AttrOpt[E.SE_LINE_NUMBER_RESTART](default="newPage")


class CT_PageNumber(OxmlNSWml):
    fmt = AttrOpt[E.SE_NUMBER_FORMAT](default="decimal")
    start = AttrOpt[int]()
    chapStyle = AttrOpt[int]()
    chapSep = AttrOpt[E.SE_CHAPTER_SEP](default="hyphen")


class CT_Column(OxmlNSWml):
    w = AttrOpt[int | str]()
    space = AttrOpt[int | str](default="0")


class CT_Columns(OxmlNSWml):
    equalWidth = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    space = AttrOpt[int | str](default="720")
    num = AttrOpt[int](default="1")
    sep = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)

    @property
    def cols(self) -> list[E_Col]:
        return self.many(E_Col)


class CT_VerticalJc(OxmlNSWml):
    val = AttrReq[E.SE_VERTICAL_JC]()


class CT_DocGrid(OxmlNSWml):
    type = AttrOpt[E.SE_DOC_GRID]()
    linePitch = AttrOpt[int]()
    charSpace = AttrOpt[int]()


class CT_HdrFtrRef(CT_Rel):
    type = AttrReq[E.SE_HDR_FTR]()


class CT_HdrFtr(OxmlNSWml):
    @property
    def hdr_footer_content(self) -> list[EG_BlockLevelElts_T]:
        return self.many(*EG_BlockLevelElts)


class CT_SectPrBase(OxmlNSWml):
    # EG_SectPrContents
    @property
    def footnotePr(self) -> E_FootnotePr | None:
        return self.one_or_none(E_FootnotePr)

    @property
    def endnotePr(self) -> E_EdnProps | None:
        return self.one_or_none(E_EdnProps)

    @property
    def type(self) -> E_SectType | None:
        return self.one_or_none(E_SectType)

    @property
    def pgSz(self) -> E_PageSz | None:
        return self.one_or_none(E_PageSz)

    @property
    def pgMar(self) -> E_PageMar | None:
        return self.one_or_none(E_PageMar)

    @property
    def paperSrc(self) -> E_PaperSource | None:
        return self.one_or_none(E_PaperSource)

    @property
    def pgBorders(self) -> E_PageBorders | None:
        return self.one_or_none(E_PageBorders)

    @property
    def lnNumType(self) -> E_LineNumber | None:
        return self.one_or_none(E_LineNumber)

    @property
    def pgNumType(self) -> E_PageNumber | None:
        return self.one_or_none(E_PageNumber)

    @property
    def cols(self) -> E_Columns | None:
        return self.one_or_none(E_Columns)

    @property
    def formProt(self) -> E_FormProt | None:
        return self.one_or_none(E_FormProt)

    @property
    def vAlign(self) -> E_VerticalJc | None:
        return self.one_or_none(E_VerticalJc)

    @property
    def noEndnote(self) -> E_NoEndnote | None:
        return self.one_or_none(E_NoEndnote)

    @property
    def titlePg(self) -> E_TitlePg | None:
        return self.one_or_none(E_TitlePg)

    @property
    def textDirection(self) -> E_TextDirection | None:
        return self.one_or_none(E_TextDirection)

    @property
    def bidi(self) -> E_Bidi | None:
        return self.one_or_none(E_Bidi)

    @property
    def rtlGutter(self) -> E_RtlGutter | None:
        return self.one_or_none(E_RtlGutter)

    @property
    def docGrid(self) -> E_DocGrid | None:
        return self.one_or_none(E_DocGrid)

    @property
    def printerSettings(self) -> E_PrinterSettings | None:
        return self.one_or_none(E_PrinterSettings)


class CT_SectPr(CT_SectPrBase):
    # EG_HdrFtrReferences
    @property
    def references(self) -> list[E_HeaderReference | E_FooterReference]:
        return self.many(E_HeaderReference, E_FooterReference)

    @property
    def sectPrChange(self) -> E_SectPrChange | None:
        return self.one_or_none(E_SectPrChange)


class CT_Br(OxmlNSWml):
    type = AttrOpt[E.SE_BR_TYPE]()
    clear_attr = AttrOpt[E.SE_BR_CLEAR]("clear")


class CT_PTab(OxmlNSWml):
    alignment = AttrReq[E.SE_PTAB_ALIGNMENT]()
    relativeTo = AttrReq[E.SE_PTAB_RELATIVE_TO]()
    leader = AttrReq[E.SE_PTAB_LEADER]()


class CT_Sym(OxmlNSWml):
    font = AttrOpt()
    char = AttrOpt[bytes](serializer=xs_hex_binary)


class CT_ProofErr(OxmlNSWml):
    type = AttrReq[E.SE_PROOF_ERR]()


class CT_Perm(OxmlNSWml):
    id = AttrReq()
    displacedByCustomXml = AttrOpt[E.SE_DISPLACED_BY_CUSTOM_XML]()


class CT_PermStart(CT_Perm):
    edGrp = AttrOpt[E.SE_ED_GRP]()
    ed = AttrOpt()
    colFirst = AttrOpt[int]()
    colLast = AttrOpt[int]()


class CT_Text(OxmlNSWml):
    space = AttrOpt("xml:space")


class CT_R(OxmlNSWml):
    rsidRPr = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidDel = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidR = AttrOpt[bytes](serializer=xs_hex_binary)

    # EG_RPr
    @property
    def rPr(self) -> E_RPr | None:
        return self.one_or_none(E_RPr)

    @property
    def run_inner_content(self) -> list[EG_RunInnerContent_T]:
        return self.many(*EG_RunInnerContent)


class CT_Fonts(OxmlNSWml):
    hint = AttrOpt[E.SE_HINT]()
    ascii = AttrOpt()
    hAnsi = AttrOpt()
    eastAsia = AttrOpt()
    cs = AttrOpt()
    asciiTheme = AttrOpt[E.SE_THEME]()
    hAnsiTheme = AttrOpt[E.SE_THEME]()
    eastAsiaTheme = AttrOpt[E.SE_THEME]()
    cstheme = AttrOpt[E.SE_THEME]()


class EG_RPrBase(OxmlNSWml):
    @property
    def rStyle(self) -> E_RStyle | None:
        return self.one_or_none(E_RStyle)

    @property
    def rFonts(self) -> E_RFonts | None:
        return self.one_or_none(E_RFonts)

    @property
    def b(self) -> E_B | None:
        return self.one_or_none(E_B)

    @property
    def bCs(self) -> E_BCs | None:
        return self.one_or_none(E_BCs)

    @property
    def i(self) -> E_I | None:
        return self.one_or_none(E_I)

    @property
    def iCs(self) -> E_ICs | None:
        return self.one_or_none(E_ICs)

    @property
    def caps(self) -> E_Caps | None:
        return self.one_or_none(E_Caps)

    @property
    def smallCaps(self) -> E_SmallCaps | None:
        return self.one_or_none(E_SmallCaps)

    @property
    def strike(self) -> E_Strike | None:
        return self.one_or_none(E_Strike)

    @property
    def dstrike(self) -> E_DStrike | None:
        return self.one_or_none(E_DStrike)

    @property
    def outline(self) -> E_Outline | None:
        return self.one_or_none(E_Outline)

    @property
    def shadow(self) -> E_Shadow | None:
        return self.one_or_none(E_Shadow)

    @property
    def emboss(self) -> E_Emboss | None:
        return self.one_or_none(E_Emboss)

    @property
    def imprint(self) -> E_Imprint | None:
        return self.one_or_none(E_Imprint)

    @property
    def noProof(self) -> E_NoProof | None:
        return self.one_or_none(E_NoProof)

    @property
    def snapToGrid(self) -> E_SnapToGrid | None:
        return self.one_or_none(E_SnapToGrid)

    @property
    def vanish(self) -> E_Vanish | None:
        return self.one_or_none(E_Vanish)

    @property
    def webHidden(self) -> E_WebHidden | None:
        return self.one_or_none(E_WebHidden)

    @property
    def color(self) -> E_Color | None:
        return self.one_or_none(E_Color)

    @property
    def spacing(self) -> E_SpacingTwips | None:
        return self.one_or_none(E_SpacingTwips)

    @property
    def w(self) -> E_W | None:
        return self.one_or_none(E_W)

    @property
    def kern(self) -> E_Kern | None:
        return self.one_or_none(E_Kern)

    @property
    def position(self) -> E_Position | None:
        return self.one_or_none(E_Position)

    @property
    def sz(self) -> E_Sz | None:
        return self.one_or_none(E_Sz)

    @property
    def szCs(self) -> E_SzCs | None:
        return self.one_or_none(E_SzCs)

    @property
    def highlight(self) -> E_Highlight | None:
        return self.one_or_none(E_Highlight)

    @property
    def u(self) -> E_U | None:
        return self.one_or_none(E_U)

    @property
    def effect(self) -> E_Effect | None:
        return self.one_or_none(E_Effect)

    @property
    def bdr(self) -> E_Bdr | None:
        return self.one_or_none(E_Bdr)

    @property
    def shd(self) -> E_Shd | None:
        return self.one_or_none(E_Shd)

    @property
    def fitText(self) -> E_FitText | None:
        return self.one_or_none(E_FitText)

    @property
    def vertAlign(self) -> E_VertAlign | None:
        return self.one_or_none(E_VertAlign)

    @property
    def rtl(self) -> E_Rtl | None:
        return self.one_or_none(E_Rtl)

    @property
    def cs(self) -> E_Cs | None:
        return self.one_or_none(E_Cs)

    @property
    def em(self) -> E_Em | None:
        return self.one_or_none(E_Em)

    @property
    def lang(self) -> E_Lang | None:
        return self.one_or_none(E_Lang)

    @property
    def eastAsianLayout(self) -> E_EastAsianLayout | None:
        return self.one_or_none(E_EastAsianLayout)

    @property
    def specVanish(self) -> E_SpecVanish | None:
        return self.one_or_none(E_SpecVanish)

    @property
    def oMath(self) -> E_OMathOnOff | None:
        return self.one_or_none(E_OMathOnOff)


class EG_RPrContent(EG_RPrBase):
    @property
    def rPrChange(self) -> E_RPrChange | None:
        return self.one_or_none(E_RPrChange)


class CT_RPr(EG_RPrContent):
    pass


class CT_MathCtrlIns(CT_TrackChange):
    @property
    def math_control_insert(self) -> E_DelRPrChange | E_RPr | None:
        return self.one_of_or_none(E_DelRPrChange, E_RPr)


class CT_MathCtrlDel(CT_TrackChange):
    @property
    def math_control_delete(self) -> E_RPr | None:
        return self.one_or_none(E_RPr)


class CT_RPrOriginal(EG_RPrBase):
    pass


class CT_ParaRPrOriginal(EG_RPrBase):
    @property
    def change(self) -> EG_ParaRPrTrackChanges_T | None:
        return self.one_of_or_none(*EG_ParaRPrTrackChanges)


class CT_ParaRPr(EG_RPrBase):
    @property
    def change(self) -> EG_ParaRPrTrackChanges_T | None:
        return self.one_of_or_none(*EG_ParaRPrTrackChanges)

    @property
    def rPrChange(self) -> E_RPrParaRPrChange | None:
        return self.one_or_none(E_RPrParaRPrChange)


class CT_AltChunk(OxmlNSWml):
    id = AttrOpt("r:id")

    @property
    def altChunkPr(self) -> E_AltChunkPr | None:
        return self.one_or_none(E_AltChunkPr)


class CT_AltChunkPr(OxmlNSWml):
    @property
    def matchSrc(self) -> E_MatchSrc | None:
        return self.one_or_none(E_MatchSrc)


class CT_RubyAlign(OxmlNSWml):
    val = AttrReq[E.SE_RUBY_ALIGN]()


class CT_RubyPr(OxmlNSWml):
    @property
    def rubyAlign(self) -> E_RubyAlign:
        return self.one(E_RubyAlign)

    @property
    def hps(self) -> E_Hps:
        return self.one(E_Hps)

    @property
    def hpsRaise(self) -> E_HpsRaise:
        return self.one(E_HpsRaise)

    @property
    def hpsBaseText(self) -> E_HpsBaseText:
        return self.one(E_HpsBaseText)

    @property
    def lid(self) -> E_Lid:
        return self.one(E_Lid)

    @property
    def dirty(self) -> E_Dirty | None:
        return self.one_or_none(E_Dirty)


class CT_RubyContent(OxmlNSWml):
    @property
    def runs(self) -> list[E_R]:
        return self.many(E_R)

    @property
    def run_elts(self) -> list[EG_RunLevelElts_T]:
        return self.many(*EG_RunLevelElts)


class CT_Ruby(OxmlNSWml):
    @property
    def rubyPr(self) -> E_RubyPr:
        return self.one(E_RubyPr)

    @property
    def rt(self) -> E_Rt:
        return self.one(E_Rt)

    @property
    def rubyBase(self) -> E_RubyBase:
        return self.one(E_RubyBase)


class CT_Lock(OxmlNSWml):
    val = AttrOpt[E.SE_LOCK]()


class CT_SdtListItem(OxmlNSWml):
    displayText = AttrOpt()
    value = AttrOpt()


class CT_SdtDateMappingType(OxmlNSWml):
    val = AttrOpt[E.SE_SDT_DATE_MAPPING_TYPE]()


class CT_CalendarType(OxmlNSWml):
    val = AttrOpt[E.SE_CALENDAR_TYPE]()


class CT_SdtDate(OxmlNSWml):
    fullDate = AttrOpt[datetime](serializer=xs_datetime)

    @property
    def dateFormat(self) -> E_DateFormat | None:
        return self.one_or_none(E_DateFormat)

    @property
    def lid(self) -> E_Lid | None:
        return self.one_or_none(E_Lid)

    @property
    def storeMappedDataAs(self) -> E_StoreMappedDataAs | None:
        return self.one_or_none(E_StoreMappedDataAs)

    @property
    def calendar(self) -> E_Calendar | None:
        return self.one_or_none(E_Calendar)


class CT_SdtComboBox(OxmlNSWml):
    lastValue = AttrOpt(default="")

    @property
    def listItems(self) -> list[E_Listitem]:
        return self.many(E_Listitem)


class CT_SdtDocPart(OxmlNSWml):
    @property
    def docPartGallery(self) -> E_DocPartGallery | None:
        return self.one_or_none(E_DocPartGallery)

    @property
    def docPartCategory(self) -> E_DocPartCategory | None:
        return self.one_or_none(E_DocPartCategory)

    @property
    def docPartUnique(self) -> E_DocPartUnique | None:
        return self.one_or_none(E_DocPartUnique)


class CT_SdtDropDownList(OxmlNSWml):
    lastValue = AttrOpt(default="")

    @property
    def listItems(self) -> list[E_Listitem]:
        return self.many(E_Listitem)


class CT_Placeholder(OxmlNSWml):
    @property
    def docPart(self) -> E_DocPart:
        return self.one(E_DocPart)


class CT_SdtText(OxmlNSWml):
    multiLine = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)


class CT_DataBinding(OxmlNSWml):
    prefixMappings = AttrOpt()
    xpath_attr = AttrReq("xpath")
    storeItemID = AttrReq()


class CT_SdtPr(OxmlNSWml):
    @property
    def rPr(self) -> E_RPr | None:
        return self.one_or_none(E_RPr)

    @property
    def alias(self) -> E_Alias | None:
        return self.one_or_none(E_Alias)

    @property
    def tag_attr(self) -> E_Tag | None:
        return self.one_or_none(E_Tag)

    @property
    def id(self) -> E_Id | None:
        return self.one_or_none(E_Id)

    @property
    def lock(self) -> E_Lock | None:
        return self.one_or_none(E_Lock)

    @property
    def placeholder(self) -> E_Placeholder | None:
        return self.one_or_none(E_Placeholder)

    @property
    def temporary(self) -> E_Temporary | None:
        return self.one_or_none(E_Temporary)

    @property
    def showingPlcHdr(self) -> E_ShowingPlcHdr | None:
        return self.one_or_none(E_ShowingPlcHdr)

    @property
    def dataBinding(self) -> E_DataBinding | None:
        return self.one_or_none(E_DataBinding)

    @property
    def label(self) -> E_Label | None:
        return self.one_or_none(E_Label)

    @property
    def tabIndex(self) -> E_TabIndex | None:
        return self.one_or_none(E_TabIndex)

    @property
    def kind(self) -> SdtPrKind_T | None:
        return self.one_of_or_none(*SdtPrKind)


class CT_SdtEndPr(OxmlNSWml):
    @property
    def rPrs(self) -> list[E_RPr]:
        return self.many(E_RPr)


class CT_DirContentRun(OxmlNSWml):
    val = AttrOpt[E.SE_DIRECTION]()

    @property
    def p_content(self) -> list[EG_PContent_T]:
        return self.many(*EG_PContent)


class CT_BdoContentRun(OxmlNSWml):
    val = AttrOpt[E.SE_DIRECTION]()

    @property
    def p_content(self) -> list[EG_PContent_T]:
        return self.many(*EG_PContent)


class CT_SdtContentRun(OxmlNSWml):
    @property
    def p_content(self) -> list[EG_PContent_T]:
        return self.many(*EG_PContent)


class CT_SdtContentBlock(OxmlNSWml):
    @property
    def block_content(self) -> list[EG_ContentBlockContent_T]:
        return self.many(*EG_ContentBlockContent)


class CT_SdtContentRow(OxmlNSWml):
    @property
    def row_conetent(self) -> list[EG_ContentRowContent_T]:
        return self.many(*EG_ContentRowContent)


class CT_SdtContentCell(OxmlNSWml):
    @property
    def cell_conetent(self) -> list[EG_ContentCellContent_T]:
        return self.many(*EG_ContentCellContent)


class CT_SdtBlock(OxmlNSWml):
    @property
    def sdtPr(self) -> E_SdtPr | None:
        return self.one_or_none(E_SdtPr)

    @property
    def sdtEndPr(self) -> E_SdtEndPr | None:
        return self.one_or_none(E_SdtEndPr)

    @property
    def sdtContent(self) -> E_SdtContentBlock | None:
        return self.one_or_none(E_SdtContentBlock)


class CT_SdtRun(OxmlNSWml):
    @property
    def sdtPr(self) -> E_SdtPr | None:
        return self.one_or_none(E_SdtPr)

    @property
    def sdtEndPr(self) -> E_SdtEndPr | None:
        return self.one_or_none(E_SdtEndPr)

    @property
    def sdtContent(self) -> E_SdtContentRun | None:
        return self.one_or_none(E_SdtContentRun)


class CT_SdtCell(OxmlNSWml):
    @property
    def sdtPr(self) -> E_SdtPr | None:
        return self.one_or_none(E_SdtPr)

    @property
    def sdtEndPr(self) -> E_SdtEndPr | None:
        return self.one_or_none(E_SdtEndPr)

    @property
    def sdtContent(self) -> E_SdtContentCell | None:
        return self.one_or_none(E_SdtContentCell)


class CT_SdtRow(OxmlNSWml):
    @property
    def sdtPr(self) -> E_SdtPr | None:
        return self.one_or_none(E_SdtPr)

    @property
    def sdtEndPr(self) -> E_SdtEndPr | None:
        return self.one_or_none(E_SdtEndPr)

    @property
    def sdtContent(self) -> E_SdtContentRow | None:
        return self.one_or_none(E_SdtContentRow)


class CT_Attr(OxmlNSWml):
    uri = AttrOpt()
    name = AttrReq()
    val = AttrReq()


class CT_CustomXmlRun(OxmlNSWml):
    uri = AttrOpt()
    element = AttrReq()

    @property
    def customXmlPr(self) -> E_CustomXmlPr | None:
        return self.one_or_none(E_CustomXmlPr)

    @property
    def p_content(self) -> list[EG_PContent_T]:
        return self.many(*EG_PContent)


class CT_SmartTagRun(OxmlNSWml):
    uri = AttrOpt()
    element = AttrReq()

    @property
    def smartTagPr(self) -> E_SmartTagPr | None:
        return self.one_or_none(E_SmartTagPr)

    @property
    def p_content(self) -> list[EG_PContent_T]:
        return self.many(*EG_PContent)


class CT_CustomXmlBlock(OxmlNSWml):
    uri = AttrOpt()
    element = AttrReq()

    @property
    def customXmlPr(self) -> E_CustomXmlPr | None:
        return self.one_or_none(E_CustomXmlPr)

    @property
    def block_content(self) -> list[EG_ContentBlockContent_T]:
        return self.many(*EG_ContentBlockContent)


class CT_CustomXmlPr(OxmlNSWml):
    @property
    def placeholder(self) -> E_PlaceholderString | None:
        return self.one_or_none(E_PlaceholderString)

    @property
    def attr(self) -> list[E_Attr]:
        return self.many(E_Attr)


class CT_CustomXmlRow(OxmlNSWml):
    uri = AttrOpt()
    element = AttrReq()

    @property
    def customXmlPr(self) -> E_CustomXmlPr | None:
        return self.one_or_none(E_CustomXmlPr)

    @property
    def row_content(self) -> list[EG_ContentRowContent_T]:
        return self.many(*EG_ContentRowContent)


class CT_CustomXmlCell(OxmlNSWml):
    uri = AttrOpt()
    element = AttrReq()

    @property
    def customXmlPr(self) -> E_CustomXmlPr | None:
        return self.one_or_none(E_CustomXmlPr)

    @property
    def row_content(self) -> list[EG_ContentCellContent_T]:
        return self.many(*EG_ContentCellContent)


class CT_SmartTagPr(OxmlNSWml):
    @property
    def attrs(self) -> list[E_Attr]:
        return self.many(E_Attr)


class CT_P(OxmlNSWml):
    rsidRPr = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidR = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidDel = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidP = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidRDefault = AttrOpt[bytes](serializer=xs_hex_binary)

    @property
    def pPr(self) -> E_PPr | None:
        return self.one_or_none(E_PPr)

    @property
    def p_content(self) -> list[EG_PContent_T]:
        return self.many(*EG_PContent)


class CT_Height(OxmlNSWml):
    val = AttrOpt[int | str]()
    hRule = AttrOpt[E.SE_HEIGHT_RULE]()


class CT_TblWidth(OxmlNSWml):
    w = AttrOpt[int | str]()
    type = AttrOpt[E.SE_TBL_WIDTH]()


class CT_TblGridCol(OxmlNSWml):
    w = AttrOpt[int | str]()


class CT_TblGridBase(OxmlNSWml):
    @property
    def gridCols(self) -> list[E_TblGridCol]:
        return self.many(E_TblGridCol)


class CT_TblGrid(CT_TblGridBase):
    @property
    def tblGridChange(self) -> E_TblGridChange | None:
        return self.one_or_none(E_TblGridChange)


class CT_TcBorders(OxmlNSWml):
    @property
    def top(self) -> E_TopBorder | None:
        return self.one_or_none(E_TopBorder)

    @property
    def start(self) -> E_StartBorder | None:
        return self.one_or_none(E_StartBorder)

    @property
    def left(self) -> E_LeftBorder | None:
        return self.one_or_none(E_LeftBorder)

    @property
    def bottom(self) -> E_BottomBorder | None:
        return self.one_or_none(E_BottomBorder)

    @property
    def end(self) -> E_EndBorder | None:
        return self.one_or_none(E_EndBorder)

    @property
    def right(self) -> E_RightBorder | None:
        return self.one_or_none(E_RightBorder)

    @property
    def insideH(self) -> E_InsideHBorder | None:
        return self.one_or_none(E_InsideHBorder)

    @property
    def insideV(self) -> E_InsideVBorder | None:
        return self.one_or_none(E_InsideVBorder)

    @property
    def tl2br(self) -> E_Tl2BrBorder | None:
        return self.one_or_none(E_Tl2BrBorder)

    @property
    def tr2bl(self) -> E_Tr2BlBorder | None:
        return self.one_or_none(E_Tr2BlBorder)


class CT_TcMar(OxmlNSWml):
    @property
    def top(self) -> E_TopTblWidth | None:
        return self.one_or_none(E_TopTblWidth)

    @property
    def start(self) -> E_StartTblWidth | None:
        return self.one_or_none(E_StartTblWidth)

    @property
    def left(self) -> E_LeftTblWidth | None:
        return self.one_or_none(E_LeftTblWidth)

    @property
    def bottom(self) -> E_BottomTblWidth | None:
        return self.one_or_none(E_BottomTblWidth)

    @property
    def end(self) -> E_EndTblWidth | None:
        return self.one_or_none(E_EndTblWidth)

    @property
    def right(self) -> E_RightTblWidth | None:
        return self.one_or_none(E_RightTblWidth)


class CT_VMerge(OxmlNSWml):
    val = AttrOpt[E.SE_MERGE]()


class CT_HMerge(OxmlNSWml):
    val = AttrOpt[E.SE_MERGE]()


class CT_TcPrBase(OxmlNSWml):
    @property
    def cnfStyle(self) -> E_CnfStyle | None:
        return self.one_or_none(E_CnfStyle)

    @property
    def tcW(self) -> E_TcW | None:
        return self.one_or_none(E_TcW)

    @property
    def gridSpan(self) -> E_GridSpan | None:
        return self.one_or_none(E_GridSpan)

    @property
    def hMerge(self) -> E_HMerge | None:
        return self.one_or_none(E_HMerge)

    @property
    def vMerge(self) -> E_VMerge | None:
        return self.one_or_none(E_VMerge)

    @property
    def tcBorders(self) -> E_TcBorders | None:
        return self.one_or_none(E_TcBorders)

    @property
    def shd(self) -> E_Shd | None:
        return self.one_or_none(E_Shd)

    @property
    def noWrap(self) -> E_NoWrap | None:
        return self.one_or_none(E_NoWrap)

    @property
    def tcMar(self) -> E_TcMar | None:
        return self.one_or_none(E_TcMar)

    @property
    def textDirection(self) -> E_TextDirection | None:
        return self.one_or_none(E_TextDirection)

    @property
    def tcFitText(self) -> E_TcFitText | None:
        return self.one_or_none(E_TcFitText)

    @property
    def vAlign(self) -> E_VAlign | None:
        return self.one_or_none(E_VAlign)

    @property
    def hideMark(self) -> E_HideMark | None:
        return self.one_or_none(E_HideMark)

    @property
    def headers(self) -> E_Headers | None:
        return self.one_or_none(E_Headers)


class CT_TcPrInner(CT_TcPrBase):
    @property
    def cell_markup_element(self) -> EG_CellMarkupElements_T | None:
        return self.one_of_or_none(*EG_CellMarkupElements)


class CT_TcPr(CT_TcPrInner):
    @property
    def tcPrChange(self) -> E_TcPrChange | None:
        return self.one_or_none(E_TcPrChange)


class CT_Tc(OxmlNSWml):
    id = AttrOpt()

    @property
    def tcPr(self) -> E_TcPr | None:
        return self.one_or_none(E_TcPr)

    @property
    def block_level_elts(self) -> list[EG_BlockLevelElts_T]:
        return self.many(*EG_BlockLevelElts)


class CT_Cnf(OxmlNSWml):
    val = AttrOpt()
    firstRow = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    lastRow = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    firstColumn = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    lastColumn = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    oddVBand = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    evenVBand = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    oddHBand = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    evenHBand = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    firstRowFirstColumn = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    firstRowLastColumn = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    lastRowFirstColumn = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    lastRowLastColumn = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)


class CT_Headers(OxmlNSWml):
    @property
    def headers(self) -> list[E_Header]:
        return self.many(E_Header)


class CT_TrPrBase(OxmlNSWml):
    @property
    def cnfStyle(self) -> E_CnfStyle | None:
        return self.one_or_none(E_CnfStyle)

    @property
    def divId(self) -> E_DivId | None:
        return self.one_or_none(E_DivId)

    @property
    def gridBefore(self) -> E_GridBefore | None:
        return self.one_or_none(E_GridBefore)

    @property
    def gridAfter(self) -> E_GridAfter | None:
        return self.one_or_none(E_GridAfter)

    @property
    def wBefore(self) -> E_WBefore | None:
        return self.one_or_none(E_WBefore)

    @property
    def wAfter(self) -> E_WAfter | None:
        return self.one_or_none(E_WAfter)

    @property
    def cantSplit(self) -> E_CantSplit | None:
        return self.one_or_none(E_CantSplit)

    @property
    def trHeight(self) -> E_TrHeight | None:
        return self.one_or_none(E_TrHeight)

    @property
    def tblHeader(self) -> E_TblHeader | None:
        return self.one_or_none(E_TblHeader)

    @property
    def tblCellSpacing(self) -> E_TblCellSpacing | None:
        return self.one_or_none(E_TblCellSpacing)

    @property
    def jc(self) -> E_JcTable | None:
        return self.one_or_none(E_JcTable)

    @property
    def hidden(self) -> E_Hidden | None:
        return self.one_or_none(E_Hidden)


class CT_TrPr(CT_TrPrBase):
    @property
    def ins(self) -> E_InsTrackChange | None:
        return self.one_or_none(E_InsTrackChange)

    @property
    def del_elm(self) -> E_DelTrackChange | None:
        return self.one_or_none(E_DelTrackChange)

    @property
    def trPrChange(self) -> E_TrPrChange | None:
        return self.one_or_none(E_TrPrChange)


class CT_Row(OxmlNSWml):
    rsidRPr = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidDel = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidR = AttrOpt[bytes](serializer=xs_hex_binary)
    rsidTr = AttrOpt[bytes](serializer=xs_hex_binary)

    @property
    def tblPrEx(self) -> E_TblPrEx | None:
        return self.one_or_none(E_TblPrEx)

    @property
    def trPr(self) -> E_TrPr | None:
        return self.one_or_none(E_TrPr)

    @property
    def cell_content(self) -> list[EG_ContentCellContent_T]:
        return self.many(*EG_ContentCellContent)


class CT_TblLayoutType(OxmlNSWml):
    type = AttrOpt[E.SE_TBL_LAYOUT_TYPE]()


class CT_TblOverlap(OxmlNSWml):
    val = AttrReq[E.SE_TBL_OVERLAP]()


class CT_TblPPr(OxmlNSWml):
    leftFromText = AttrOpt[int | str]()
    rightFromText = AttrOpt[int | str]()
    topFromText = AttrOpt[int | str]()
    bottomFromText = AttrOpt[int | str]()
    vertAnchor = AttrOpt[E.SE_V_ANCHOR]()
    horzAnchor = AttrOpt[E.SE_H_ANCHOR]()
    tblpXSpec = AttrOpt[E.SE_X_ALIGN]()
    tblpX = AttrOpt[int | str]()
    tblpYSpec = AttrOpt[E.SE_Y_ALIGN]()
    tblpY = AttrOpt[int | str]()


class CT_TblCellMar(OxmlNSWml):
    @property
    def top(self) -> E_TopTblWidth | None:
        return self.one_or_none(E_TopTblWidth)

    @property
    def start(self) -> E_StartTblWidth | None:
        return self.one_or_none(E_StartTblWidth)

    @property
    def left(self) -> E_LeftTblWidth | None:
        return self.one_or_none(E_LeftTblWidth)

    @property
    def bottom(self) -> E_BottomTblWidth | None:
        return self.one_or_none(E_BottomTblWidth)

    @property
    def end(self) -> E_EndTblWidth | None:
        return self.one_or_none(E_EndTblWidth)

    @property
    def right(self) -> E_RightTblWidth | None:
        return self.one_or_none(E_RightTblWidth)


class CT_TblBorders(OxmlNSWml):
    @property
    def top(self) -> E_TopBorder | None:
        return self.one_or_none(E_TopBorder)

    @property
    def start(self) -> E_StartBorder | None:
        return self.one_or_none(E_StartBorder)

    @property
    def left(self) -> E_LeftBorder | None:
        return self.one_or_none(E_LeftBorder)

    @property
    def bottom(self) -> E_BottomBorder | None:
        return self.one_or_none(E_BottomBorder)

    @property
    def end(self) -> E_EndBorder | None:
        return self.one_or_none(E_EndBorder)

    @property
    def right(self) -> E_RightBorder | None:
        return self.one_or_none(E_RightBorder)

    @property
    def insideH(self) -> E_InsideHBorder | None:
        return self.one_or_none(E_InsideHBorder)

    @property
    def insideV(self) -> E_InsideVBorder | None:
        return self.one_or_none(E_InsideVBorder)


class CT_TblPrBase(OxmlNSWml):
    @property
    def tblStyle(self) -> E_TblStyle | None:
        return self.one_or_none(E_TblStyle)

    @property
    def tblpPr(self) -> E_TblPPr | None:
        return self.one_or_none(E_TblPPr)

    @property
    def tblOverlap(self) -> E_TblOverlap | None:
        return self.one_or_none(E_TblOverlap)

    @property
    def bidiVisual(self) -> E_BidiVisual | None:
        return self.one_or_none(E_BidiVisual)

    @property
    def tblStyleRowBandSize(self) -> E_TblStyleRowBandSize | None:
        return self.one_or_none(E_TblStyleRowBandSize)

    @property
    def tblStyleColBandSize(self) -> E_TblStyleColBandSize | None:
        return self.one_or_none(E_TblStyleColBandSize)

    @property
    def tblW(self) -> E_TblWidth | None:
        return self.one_or_none(E_TblWidth)

    @property
    def jc(self) -> E_JcTable | None:
        return self.one_or_none(E_JcTable)

    @property
    def tblCellSpacing(self) -> E_TblCellSpacing | None:
        return self.one_or_none(E_TblCellSpacing)

    @property
    def tblInd(self) -> E_TblInd | None:
        return self.one_or_none(E_TblInd)

    @property
    def tblBorders(self) -> E_TblBorders | None:
        return self.one_or_none(E_TblBorders)

    @property
    def shd(self) -> E_Shd | None:
        return self.one_or_none(E_Shd)

    @property
    def tblLayout(self) -> E_TblLayout | None:
        return self.one_or_none(E_TblLayout)

    @property
    def tblCellMar(self) -> E_TblCellMar | None:
        return self.one_or_none(E_TblCellMar)

    @property
    def tblLook(self) -> E_TblLook | None:
        return self.one_or_none(E_TblLook)

    @property
    def tblCaption(self) -> E_TblCaption | None:
        return self.one_or_none(E_TblCaption)

    @property
    def tblDescription(self) -> E_TblDescription | None:
        return self.one_or_none(E_TblDescription)


class CT_TblPr(CT_TblPrBase):
    @property
    def tblPrChange(self) -> E_TblPrChange | None:
        return self.one_or_none(E_TblPrChange)


class CT_TblPrExBase(OxmlNSWml):
    @property
    def tblW(self) -> E_TblWidth | None:
        return self.one_or_none(E_TblWidth)

    @property
    def jc(self) -> E_JcTable | None:
        return self.one_or_none(E_JcTable)

    @property
    def tblCellSpacing(self) -> E_TblCellSpacing | None:
        return self.one_or_none(E_TblCellSpacing)

    @property
    def tblInd(self) -> E_TblInd | None:
        return self.one_or_none(E_TblInd)

    @property
    def tblBorders(self) -> E_TblBorders | None:
        return self.one_or_none(E_TblBorders)

    @property
    def shd(self) -> E_Shd | None:
        return self.one_or_none(E_Shd)

    @property
    def tblLayout(self) -> E_TblLayout | None:
        return self.one_or_none(E_TblLayout)

    @property
    def tblCellMar(self) -> E_TblCellMar | None:
        return self.one_or_none(E_TblCellMar)

    @property
    def tblLook(self) -> E_TblLook | None:
        return self.one_or_none(E_TblLook)


class CT_TblPrEx(CT_TblPrExBase):
    @property
    def tblPrExChange(self) -> E_TblPrExChange | None:
        return self.one_or_none(E_TblPrExChange)


class CT_Tbl(OxmlNSWml):
    @property
    def range_markup_elements(self) -> list[EG_RangeMarkupElements_T]:
        return self.many(*EG_RangeMarkupElements)

    @property
    def tblPr(self) -> E_TblPr:
        return self.one(E_TblPr)

    @property
    def tblGrid(self) -> E_TblGrid:
        return self.one(E_TblGrid)

    @property
    def row_content(self) -> list[EG_ContentRowContent_T]:
        return self.many(*EG_ContentRowContent)


class CT_TblLook(OxmlNSWml):
    firstRow = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    lastRow = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    firstColumn = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    lastColumn = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    noHBand = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    noVBand = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    val = AttrOpt[bytes](serializer=xs_hex_binary)


class CT_FtnPos(OxmlNSWml):
    val = AttrReq[E.SE_FTN_POS]()


class CT_EdnPos(OxmlNSWml):
    val = AttrReq[E.SE_EDN_POS]()


class CT_NumFmt(OxmlNSWml):
    val = AttrReq[E.SE_NUMBER_FORMAT]()
    format = AttrOpt()


class CT_NumRestart(OxmlNSWml):
    val = AttrReq[E.SE_RESTART_NUMBER]()


class CT_FtnEdnRef(OxmlNSWml):
    customMarkFollows = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    id = AttrReq[int]()


class CT_FtnEdnSepRef(OxmlNSWml):
    id = AttrReq[int]()


class CT_FtnEdn(OxmlNSWml):
    type = AttrOpt[E.SE_FTN_EDN]()
    id = AttrReq[int]()

    @property
    def block_level_elts(self) -> list[EG_BlockLevelElts_T]:
        return self.many(*EG_BlockLevelElts)


class CT_FtnProps(OxmlNSWml):
    @property
    def pos(self) -> E_FtnPos | None:
        return self.one_or_none(E_FtnPos)

    @property
    def numFmt(self) -> E_NumFmt | None:
        return self.one_or_none(E_NumFmt)

    # EG_FtnEdnNumProps
    @property
    def numStart(self) -> E_NumStart | None:
        return self.one_or_none(E_NumStart)

    @property
    def numRestart(self) -> E_NumRestart | None:
        return self.one_or_none(E_NumRestart)


class CT_EdnProps(OxmlNSWml):
    @property
    def pos(self) -> E_EdnPos | None:
        return self.one_or_none(E_EdnPos)

    @property
    def numFmt(self) -> E_NumFmt | None:
        return self.one_or_none(E_NumFmt)

    # EG_FtnEdnNumProps
    @property
    def numStart(self) -> E_NumStart | None:
        return self.one_or_none(E_NumStart)

    @property
    def numRestart(self) -> E_NumRestart | None:
        return self.one_or_none(E_NumRestart)


class CT_FtnDocProps(CT_FtnProps):
    @property
    def footnote(self) -> list[E_Footnote]:
        return self.many(E_Footnote)


class CT_EdnDocProps(CT_EdnProps):
    @property
    def endnote(self) -> list[E_Endnote]:
        return self.many(E_Endnote)


class CT_RecipientData(OxmlNSWml):
    @property
    def active(self) -> E_Active | None:
        return self.one_or_none(E_Active)

    @property
    def column(self) -> E_Column:
        return self.one(E_Column)

    @property
    def uniqueTag(self) -> E_UniqueTag:
        return self.one(E_UniqueTag)


class CT_Base64Binary(OxmlNSWml):
    val = AttrReq[bytes](serializer=xs_base64_binary)


class CT_Recipients(OxmlNSWml):
    @property
    def recipient_data(self) -> list[E_RecipientData]:
        return self.many(E_RecipientData)


class CT_OdsoFieldMapData(OxmlNSWml):
    @property
    def type(self) -> E_MailMergeOdsoFmdFieldType | None:
        return self.one_or_none(E_MailMergeOdsoFmdFieldType)

    @property
    def name(self) -> E_Name | None:
        return self.one_or_none(E_Name)

    @property
    def mappedName(self) -> E_MappedName | None:
        return self.one_or_none(E_MappedName)

    @property
    def column(self) -> E_Column | None:
        return self.one_or_none(E_Column)

    @property
    def lid(self) -> E_Lid | None:
        return self.one_or_none(E_Lid)

    @property
    def dynamicAddress(self) -> E_DynamicAddress | None:
        return self.one_or_none(E_DynamicAddress)


class CT_MailMergeSourceType(OxmlNSWml):
    val = AttrReq[E.SE_MAIL_MERGE_SOURCE_TYPE]()


class CT_Odso(OxmlNSWml):
    @property
    def udl(self) -> E_Udl | None:
        return self.one_or_none(E_Udl)

    @property
    def table(self) -> E_Table | None:
        return self.one_or_none(E_Table)

    @property
    def src(self) -> E_Src | None:
        return self.one_or_none(E_Src)

    @property
    def colDelim(self) -> E_ColDelim | None:
        return self.one_or_none(E_ColDelim)

    @property
    def type(self) -> E_MailMergeSourceType | None:
        return self.one_or_none(E_MailMergeSourceType)

    @property
    def fHdr(self) -> E_FHdr | None:
        return self.one_or_none(E_FHdr)

    @property
    def fieldMapData(self) -> list[E_FieldMapData]:
        return self.many(E_FieldMapData)

    @property
    def recipientData(self) -> list[E_OdsoRecipientData]:
        return self.many(E_OdsoRecipientData)


class CT_MailMerge(OxmlNSWml):
    @property
    def mainDocumentType(self) -> E_MainDocumentType:
        return self.one(E_MainDocumentType)

    @property
    def linkToQuery(self) -> E_LinkToQuery | None:
        return self.one_or_none(E_LinkToQuery)

    @property
    def dataType(self) -> E_MailMergeDataType:
        return self.one(E_MailMergeDataType)

    @property
    def connectString(self) -> E_ConnectString | None:
        return self.one_or_none(E_ConnectString)

    @property
    def query(self) -> E_Query | None:
        return self.one_or_none(E_Query)

    @property
    def dataSource(self) -> E_DataSource | None:
        return self.one_or_none(E_DataSource)

    @property
    def headerSource(self) -> E_HeaderSource | None:
        return self.one_or_none(E_HeaderSource)

    @property
    def doNotSuppressBlankLines(self) -> E_DoNotSuppressBlankLines | None:
        return self.one_or_none(E_DoNotSuppressBlankLines)

    @property
    def destination(self) -> E_MailMergeDest | None:
        return self.one_or_none(E_MailMergeDest)

    @property
    def addressFieldName(self) -> E_AddressFieldName | None:
        return self.one_or_none(E_AddressFieldName)

    @property
    def mailSubject(self) -> E_MailSubject | None:
        return self.one_or_none(E_MailSubject)

    @property
    def mailAsAttachment(self) -> E_MailAsAttachment | None:
        return self.one_or_none(E_MailAsAttachment)

    @property
    def viewMergedData(self) -> E_ViewMergedData | None:
        return self.one_or_none(E_ViewMergedData)

    @property
    def activeRecord(self) -> E_ActiveRecord | None:
        return self.one_or_none(E_ActiveRecord)

    @property
    def checkErrors(self) -> E_CheckErrors | None:
        return self.one_or_none(E_CheckErrors)

    @property
    def odso(self) -> E_Odso | None:
        return self.one_or_none(E_Odso)


class CT_TargetScreenSz(OxmlNSWml):
    val = AttrReq[E.SE_TARGET_SCREEN_SZ]()


class CT_Compat(OxmlNSWml):
    @property
    def useSingleBorderforContiguousCells(
        self,
    ) -> E_UseSingleBorderforContiguousCells | None:
        return self.one_or_none(E_UseSingleBorderforContiguousCells)

    @property
    def wpJustification(self) -> E_WpJustification | None:
        return self.one_or_none(E_WpJustification)

    @property
    def noTabHangInd(self) -> E_NoTabHangInd | None:
        return self.one_or_none(E_NoTabHangInd)

    @property
    def noLeading(self) -> E_NoLeading | None:
        return self.one_or_none(E_NoLeading)

    @property
    def spaceForUL(self) -> E_SpaceForUL | None:
        return self.one_or_none(E_SpaceForUL)

    @property
    def noColumnBalance(self) -> E_NoColumnBalance | None:
        return self.one_or_none(E_NoColumnBalance)

    @property
    def balanceSingleByteDoubleByteWidth(
        self,
    ) -> E_BalanceSingleByteDoubleByteWidth | None:
        return self.one_or_none(E_BalanceSingleByteDoubleByteWidth)

    @property
    def noExtraLineSpacing(self) -> E_NoExtraLineSpacing | None:
        return self.one_or_none(E_NoExtraLineSpacing)

    @property
    def doNotLeaveBackslashAlone(self) -> E_DoNotLeaveBackslashAlone | None:
        return self.one_or_none(E_DoNotLeaveBackslashAlone)

    @property
    def ulTrailSpace(self) -> E_UlTrailSpace | None:
        return self.one_or_none(E_UlTrailSpace)

    @property
    def doNotExpandShiftReturn(self) -> E_DoNotExpandShiftReturn | None:
        return self.one_or_none(E_DoNotExpandShiftReturn)

    @property
    def spacingInWholePoints(self) -> E_SpacingInWholePoints | None:
        return self.one_or_none(E_SpacingInWholePoints)

    @property
    def lineWrapLikeWord6(self) -> E_LineWrapLikeWord6 | None:
        return self.one_or_none(E_LineWrapLikeWord6)

    @property
    def printBodyTextBeforeHeader(self) -> E_PrintBodyTextBeforeHeader | None:
        return self.one_or_none(E_PrintBodyTextBeforeHeader)

    @property
    def printColBlack(self) -> E_PrintColBlack | None:
        return self.one_or_none(E_PrintColBlack)

    @property
    def wpSpaceWidth(self) -> E_WpSpaceWidth | None:
        return self.one_or_none(E_WpSpaceWidth)

    @property
    def showBreaksInFrames(self) -> E_ShowBreaksInFrames | None:
        return self.one_or_none(E_ShowBreaksInFrames)

    @property
    def subFontBySize(self) -> E_SubFontBySize | None:
        return self.one_or_none(E_SubFontBySize)

    @property
    def suppressBottomSpacing(self) -> E_SuppressBottomSpacing | None:
        return self.one_or_none(E_SuppressBottomSpacing)

    @property
    def suppressTopSpacing(self) -> E_SuppressTopSpacing | None:
        return self.one_or_none(E_SuppressTopSpacing)

    @property
    def suppressSpacingAtTopOfPage(
        self,
    ) -> E_SuppressSpacingAtTopOfPage | None:
        return self.one_or_none(E_SuppressSpacingAtTopOfPage)

    @property
    def suppressTopSpacingWP(self) -> E_SuppressTopSpacingWP | None:
        return self.one_or_none(E_SuppressTopSpacingWP)

    @property
    def suppressSpBfAfterPgBrk(self) -> E_SuppressSpBfAfterPgBrk | None:
        return self.one_or_none(E_SuppressSpBfAfterPgBrk)

    @property
    def swapBordersFacingPages(self) -> E_SwapBordersFacingPages | None:
        return self.one_or_none(E_SwapBordersFacingPages)

    @property
    def convMailMergeEsc(self) -> E_ConvMailMergeEsc | None:
        return self.one_or_none(E_ConvMailMergeEsc)

    @property
    def truncateFontHeightsLikeWP6(
        self,
    ) -> E_TruncateFontHeightsLikeWP6 | None:
        return self.one_or_none(E_TruncateFontHeightsLikeWP6)

    @property
    def mwSmallCaps(self) -> E_MwSmallCaps | None:
        return self.one_or_none(E_MwSmallCaps)

    @property
    def usePrinterMetrics(self) -> E_UsePrinterMetrics | None:
        return self.one_or_none(E_UsePrinterMetrics)

    @property
    def doNotSuppressParagraphBorders(
        self,
    ) -> E_DoNotSuppressParagraphBorders | None:
        return self.one_or_none(E_DoNotSuppressParagraphBorders)

    @property
    def wrapTrailSpaces(self) -> E_WrapTrailSpaces | None:
        return self.one_or_none(E_WrapTrailSpaces)

    @property
    def footnoteLayoutLikeWW8(self) -> E_FootnoteLayoutLikeWW8 | None:
        return self.one_or_none(E_FootnoteLayoutLikeWW8)

    @property
    def shapeLayoutLikeWW8(self) -> E_ShapeLayoutLikeWW8 | None:
        return self.one_or_none(E_ShapeLayoutLikeWW8)

    @property
    def alignTablesRowByRow(self) -> E_AlignTablesRowByRow | None:
        return self.one_or_none(E_AlignTablesRowByRow)

    @property
    def forgetLastTabAlignment(self) -> E_ForgetLastTabAlignment | None:
        return self.one_or_none(E_ForgetLastTabAlignment)

    @property
    def adjustLineHeightInTable(self) -> E_AdjustLineHeightInTable | None:
        return self.one_or_none(E_AdjustLineHeightInTable)

    @property
    def autoSpaceLikeWord95(self) -> E_AutoSpaceLikeWord95 | None:
        return self.one_or_none(E_AutoSpaceLikeWord95)

    @property
    def noSpaceRaiseLower(self) -> E_NoSpaceRaiseLower | None:
        return self.one_or_none(E_NoSpaceRaiseLower)

    @property
    def doNotUseHTMLParagraphAutoSpacing(
        self,
    ) -> E_DoNotUseHTMLParagraphAutoSpacing | None:
        return self.one_or_none(E_DoNotUseHTMLParagraphAutoSpacing)

    @property
    def layoutRawTableWidth(self) -> E_LayoutRawTableWidth | None:
        return self.one_or_none(E_LayoutRawTableWidth)

    @property
    def layoutTableRowsApart(self) -> E_LayoutTableRowsApart | None:
        return self.one_or_none(E_LayoutTableRowsApart)

    @property
    def useWord97LineBreakRules(self) -> E_UseWord97LineBreakRules | None:
        return self.one_or_none(E_UseWord97LineBreakRules)

    @property
    def doNotBreakWrappedTables(self) -> E_DoNotBreakWrappedTables | None:
        return self.one_or_none(E_DoNotBreakWrappedTables)

    @property
    def doNotSnapToGridInCell(self) -> E_DoNotSnapToGridInCell | None:
        return self.one_or_none(E_DoNotSnapToGridInCell)

    @property
    def selectFldWithFirstOrLastChar(
        self,
    ) -> E_SelectFldWithFirstOrLastChar | None:
        return self.one_or_none(E_SelectFldWithFirstOrLastChar)

    @property
    def applyBreakingRules(self) -> E_ApplyBreakingRules | None:
        return self.one_or_none(E_ApplyBreakingRules)

    @property
    def doNotWrapTextWithPunct(self) -> E_DoNotWrapTextWithPunct | None:
        return self.one_or_none(E_DoNotWrapTextWithPunct)

    @property
    def doNotUseEastAsianBreakRules(
        self,
    ) -> E_DoNotUseEastAsianBreakRules | None:
        return self.one_or_none(E_DoNotUseEastAsianBreakRules)

    @property
    def useWord2002TableStyleRules(
        self,
    ) -> E_UseWord2002TableStyleRules | None:
        return self.one_or_none(E_UseWord2002TableStyleRules)

    @property
    def growAutofit(self) -> E_GrowAutofit | None:
        return self.one_or_none(E_GrowAutofit)

    @property
    def useFELayout(self) -> E_UseFELayout | None:
        return self.one_or_none(E_UseFELayout)

    @property
    def useNormalStyleForList(self) -> E_UseNormalStyleForList | None:
        return self.one_or_none(E_UseNormalStyleForList)

    @property
    def doNotUseIndentAsNumberingTabStop(
        self,
    ) -> E_DoNotUseIndentAsNumberingTabStop | None:
        return self.one_or_none(E_DoNotUseIndentAsNumberingTabStop)

    @property
    def useAltKinsokuLineBreakRules(
        self,
    ) -> E_UseAltKinsokuLineBreakRules | None:
        return self.one_or_none(E_UseAltKinsokuLineBreakRules)

    @property
    def allowSpaceOfSameStyleInTable(
        self,
    ) -> E_AllowSpaceOfSameStyleInTable | None:
        return self.one_or_none(E_AllowSpaceOfSameStyleInTable)

    @property
    def doNotSuppressIndentation(self) -> E_DoNotSuppressIndentation | None:
        return self.one_or_none(E_DoNotSuppressIndentation)

    @property
    def doNotAutofitConstrainedTables(
        self,
    ) -> E_DoNotAutofitConstrainedTables | None:
        return self.one_or_none(E_DoNotAutofitConstrainedTables)

    @property
    def autofitToFirstFixedWidthCell(
        self,
    ) -> E_AutofitToFirstFixedWidthCell | None:
        return self.one_or_none(E_AutofitToFirstFixedWidthCell)

    @property
    def underlineTabInNumList(self) -> E_UnderlineTabInNumList | None:
        return self.one_or_none(E_UnderlineTabInNumList)

    @property
    def displayHangulFixedWidth(self) -> E_DisplayHangulFixedWidth | None:
        return self.one_or_none(E_DisplayHangulFixedWidth)

    @property
    def splitPgBreakAndParaMark(self) -> E_SplitPgBreakAndParaMark | None:
        return self.one_or_none(E_SplitPgBreakAndParaMark)

    @property
    def doNotVertAlignCellWithSp(self) -> E_DoNotVertAlignCellWithSp | None:
        return self.one_or_none(E_DoNotVertAlignCellWithSp)

    @property
    def doNotBreakConstrainedForcedTable(
        self,
    ) -> E_DoNotBreakConstrainedForcedTable | None:
        return self.one_or_none(E_DoNotBreakConstrainedForcedTable)

    @property
    def doNotVertAlignInTxbx(self) -> E_DoNotVertAlignInTxbx | None:
        return self.one_or_none(E_DoNotVertAlignInTxbx)

    @property
    def useAnsiKerningPairs(self) -> E_UseAnsiKerningPairs | None:
        return self.one_or_none(E_UseAnsiKerningPairs)

    @property
    def cachedColBalance(self) -> E_CachedColBalance | None:
        return self.one_or_none(E_CachedColBalance)

    @property
    def compatSetting(self) -> list[E_CompatSetting]:
        return self.many(E_CompatSetting)


class CT_CompatSetting(OxmlNSWml):
    name = AttrOpt()
    uri = AttrOpt()
    val = AttrOpt()


class CT_DocVar(OxmlNSWml):
    name = AttrReq()
    val = AttrReq()


class CT_DocVars(OxmlNSWml):
    @property
    def docVars(self) -> list[E_DocVar]:
        return self.many(E_DocVar)


class CT_DocRsids(OxmlNSWml):
    @property
    def rsidRoot(self) -> E_RsidRoot | None:
        return self.one_or_none(E_RsidRoot)

    @property
    def rsids(self) -> list[E_Rsid]:
        return self.many(E_Rsid)


class CT_CharacterSpacing(OxmlNSWml):
    val = AttrReq[E.SE_CHARACTER_SPACING]()


class CT_SaveThroughXslt(OxmlNSWml):
    id = AttrOpt("r:id")
    solutionID = AttrOpt()


class CT_RPrDefault(OxmlNSWml):
    @property
    def rPr(self) -> E_RPr | None:
        return self.one_or_none(E_RPr)


class CT_PPrDefault(OxmlNSWml):
    @property
    def pPr(self) -> E_PPrGeneral | None:
        return self.one_or_none(E_PPrGeneral)


class CT_DocDefaults(OxmlNSWml):
    @property
    def rPrDefault(self) -> E_RPrDefault | None:
        return self.one_or_none(E_RPrDefault)

    @property
    def pPrDefault(self) -> E_PPrDefault | None:
        return self.one_or_none(E_PPrDefault)


class CT_ColorSchemeMapping(OxmlNSWml):
    bg1 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    t1 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    bg2 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    t2 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    accent1 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    accent2 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    accent3 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    accent4 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    accent5 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    accent6 = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    hyperlink = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()
    followedHyperlink = AttrOpt[E.SE_WML_COLOR_SCHEME_INDEX]()


class CT_ReadingModeInkLockDown(OxmlNSWml):
    actualPg = AttrReq[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    w = AttrReq[int]()
    h = AttrReq[int]()
    fontSz = AttrReq[int | str]()


class CT_WriteProtection(OxmlNSWml):
    recommended = AttrOpt[bool | E.SE_ON_OFF_1](serializer=ST_OnOff)
    # AG_Password
    algorithmName = AttrOpt()
    hashValue = AttrOpt[bytes](serializer=xs_base64_binary)
    saltValue = AttrOpt[bytes](serializer=xs_base64_binary)
    spinCount = AttrOpt[int]()
    # AG_TransitionalPassword
    cryptProviderType = AttrOpt[E.SE_CRYPT_PROV]()
    cryptAlgorithmClass = AttrOpt[E.SE_ALG_CLASS]()
    cryptAlgorithmType = AttrOpt[E.SE_ALG_TYPE]()
    cryptAlgorithmSid = AttrOpt[int]()
    cryptSpinCount = AttrOpt[int]()
    cryptProvider = AttrOpt()
    algIdExt = AttrOpt[bytes](serializer=xs_hex_binary)
    algIdExtSource = AttrOpt()
    cryptProviderTypeExt = AttrOpt[bytes](serializer=xs_hex_binary)
    cryptProviderTypeExtSource = AttrOpt()
    hash = AttrOpt[bytes](serializer=xs_base64_binary)
    salt = AttrOpt[bytes](serializer=xs_base64_binary)


class CT_Settings(OxmlNSWml):
    @property
    def writeProtection(self) -> E_WriteProtection | None:
        return self.one_or_none(E_WriteProtection)

    @property
    def view(self) -> E_View | None:
        return self.one_or_none(E_View)

    @property
    def zoom(self) -> E_Zoom | None:
        return self.one_or_none(E_Zoom)

    @property
    def removePersonalInformation(self) -> E_RemovePersonalInformation | None:
        return self.one_or_none(E_RemovePersonalInformation)

    @property
    def removeDateAndTime(self) -> E_RemoveDateAndTime | None:
        return self.one_or_none(E_RemoveDateAndTime)

    @property
    def doNotDisplayPageBoundaries(
        self,
    ) -> E_DoNotDisplayPageBoundaries | None:
        return self.one_or_none(E_DoNotDisplayPageBoundaries)

    @property
    def displayBackgroundShape(self) -> E_DisplayBackgroundShape | None:
        return self.one_or_none(E_DisplayBackgroundShape)

    @property
    def printPostScriptOverText(self) -> E_PrintPostScriptOverText | None:
        return self.one_or_none(E_PrintPostScriptOverText)

    @property
    def printFractionalCharacterWidth(
        self,
    ) -> E_PrintFractionalCharacterWidth | None:
        return self.one_or_none(E_PrintFractionalCharacterWidth)

    @property
    def printFormsData(self) -> E_PrintFormsData | None:
        return self.one_or_none(E_PrintFormsData)

    @property
    def embedTrueTypeFonts(self) -> E_EmbedTrueTypeFonts | None:
        return self.one_or_none(E_EmbedTrueTypeFonts)

    @property
    def embedSystemFonts(self) -> E_EmbedSystemFonts | None:
        return self.one_or_none(E_EmbedSystemFonts)

    @property
    def saveSubsetFonts(self) -> E_SaveSubsetFonts | None:
        return self.one_or_none(E_SaveSubsetFonts)

    @property
    def saveFormsData(self) -> E_SaveFormsData | None:
        return self.one_or_none(E_SaveFormsData)

    @property
    def mirrorMargins(self) -> E_MirrorMargins | None:
        return self.one_or_none(E_MirrorMargins)

    @property
    def alignBordersAndEdges(self) -> E_AlignBordersAndEdges | None:
        return self.one_or_none(E_AlignBordersAndEdges)

    @property
    def bordersDoNotSurroundHeader(
        self,
    ) -> E_BordersDoNotSurroundHeader | None:
        return self.one_or_none(E_BordersDoNotSurroundHeader)

    @property
    def bordersDoNotSurroundFooter(
        self,
    ) -> E_BordersDoNotSurroundFooter | None:
        return self.one_or_none(E_BordersDoNotSurroundFooter)

    @property
    def gutterAtTop(self) -> E_GutterAtTop | None:
        return self.one_or_none(E_GutterAtTop)

    @property
    def hideSpellingErrors(self) -> E_HideSpellingErrors | None:
        return self.one_or_none(E_HideSpellingErrors)

    @property
    def hideGrammaticalErrors(self) -> E_HideGrammaticalErrors | None:
        return self.one_or_none(E_HideGrammaticalErrors)

    @property
    def activeWritingStyle(self) -> list[E_ActiveWritingStyle]:
        return self.one_or_none(E_ActiveWritingStyle)

    @property
    def proofState(self) -> E_ProofState | None:
        return self.one_or_none(E_ProofState)

    @property
    def formsDesign(self) -> E_FormsDesign | None:
        return self.one_or_none(E_FormsDesign)

    @property
    def attachedTemplate(self) -> E_AttachedTemplate | None:
        return self.one_or_none(E_AttachedTemplate)

    @property
    def linkStyles(self) -> E_LinkStyles | None:
        return self.one_or_none(E_LinkStyles)

    @property
    def stylePaneFormatFilter(self) -> E_StylePaneFormatFilter | None:
        return self.one_or_none(E_StylePaneFormatFilter)

    @property
    def stylePaneSortMethod(self) -> E_StylePaneSortMethod | None:
        return self.one_or_none(E_StylePaneSortMethod)

    @property
    def documentType(self) -> E_DocumentType | None:
        return self.one_or_none(E_DocumentType)

    @property
    def mailMerge(self) -> E_MailMerge | None:
        return self.one_or_none(E_MailMerge)

    @property
    def revisionView(self) -> E_RevisionView | None:
        return self.one_or_none(E_RevisionView)

    @property
    def trackRevisions(self) -> E_TrackRevisions | None:
        return self.one_or_none(E_TrackRevisions)

    @property
    def doNotTrackMoves(self) -> E_DoNotTrackMoves | None:
        return self.one_or_none(E_DoNotTrackMoves)

    @property
    def doNotTrackFormatting(self) -> E_DoNotTrackFormatting | None:
        return self.one_or_none(E_DoNotTrackFormatting)

    @property
    def documentProtection(self) -> E_DocumentProtection | None:
        return self.one_or_none(E_DocumentProtection)

    @property
    def autoFormatOverride(self) -> E_AutoFormatOverride | None:
        return self.one_or_none(E_AutoFormatOverride)

    @property
    def styleLockTheme(self) -> E_StyleLockTheme | None:
        return self.one_or_none(E_StyleLockTheme)

    @property
    def styleLockQFSet(self) -> E_StyleLockQFSet | None:
        return self.one_or_none(E_StyleLockQFSet)

    @property
    def defaultTabStop(self) -> E_DefaultTabStop | None:
        return self.one_or_none(E_DefaultTabStop)

    @property
    def autoHyphenation(self) -> E_AutoHyphenation | None:
        return self.one_or_none(E_AutoHyphenation)

    @property
    def consecutiveHyphenLimit(self) -> E_ConsecutiveHyphenLimit | None:
        return self.one_or_none(E_ConsecutiveHyphenLimit)

    @property
    def hyphenationZone(self) -> E_HyphenationZone | None:
        return self.one_or_none(E_HyphenationZone)

    @property
    def doNotHyphenateCaps(self) -> E_DoNotHyphenateCaps | None:
        return self.one_or_none(E_DoNotHyphenateCaps)

    @property
    def showEnvelope(self) -> E_ShowEnvelope | None:
        return self.one_or_none(E_ShowEnvelope)

    @property
    def summaryLength(self) -> E_SummaryLength | None:
        return self.one_or_none(E_SummaryLength)

    @property
    def clickAndTypeStyle(self) -> E_ClickAndTypeStyle | None:
        return self.one_or_none(E_ClickAndTypeStyle)

    @property
    def defaultTableStyle(self) -> E_DefaultTableStyle | None:
        return self.one_or_none(E_DefaultTableStyle)

    @property
    def evenAndOddHeaders(self) -> E_EvenAndOddHeaders | None:
        return self.one_or_none(E_EvenAndOddHeaders)

    @property
    def bookFoldRevPrinting(self) -> E_BookFoldRevPrinting | None:
        return self.one_or_none(E_BookFoldRevPrinting)

    @property
    def bookFoldPrinting(self) -> E_BookFoldPrinting | None:
        return self.one_or_none(E_BookFoldPrinting)

    @property
    def bookFoldPrintingSheets(self) -> E_BookFoldPrintingSheets | None:
        return self.one_or_none(E_BookFoldPrintingSheets)

    @property
    def drawingGridHorizontalSpacing(
        self,
    ) -> E_DrawingGridHorizontalSpacing | None:
        return self.one_or_none(E_DrawingGridHorizontalSpacing)

    @property
    def drawingGridVerticalSpacing(
        self,
    ) -> E_DrawingGridVerticalSpacing | None:
        return self.one_or_none(E_DrawingGridVerticalSpacing)

    @property
    def displayHorizontalDrawingGridEvery(
        self,
    ) -> E_DisplayHorizontalDrawingGridEvery | None:
        return self.one_or_none(E_DisplayHorizontalDrawingGridEvery)

    @property
    def displayVerticalDrawingGridEvery(
        self,
    ) -> E_DisplayVerticalDrawingGridEvery | None:
        return self.one_or_none(E_DisplayVerticalDrawingGridEvery)

    @property
    def doNotUseMarginsForDrawingGridOrigin(
        self,
    ) -> E_DoNotUseMarginsForDrawingGridOrigin | None:
        return self.one_or_none(E_DoNotUseMarginsForDrawingGridOrigin)

    @property
    def drawingGridHorizontalOrigin(
        self,
    ) -> E_DrawingGridHorizontalOrigin | None:
        return self.one_or_none(E_DrawingGridHorizontalOrigin)

    @property
    def drawingGridVerticalOrigin(self) -> E_DrawingGridVerticalOrigin | None:
        return self.one_or_none(E_DrawingGridVerticalOrigin)

    @property
    def doNotShadeFormData(self) -> E_DoNotShadeFormData | None:
        return self.one_or_none(E_DoNotShadeFormData)

    @property
    def noPunctuationKerning(self) -> E_NoPunctuationKerning | None:
        return self.one_or_none(E_NoPunctuationKerning)

    @property
    def characterSpacingControl(self) -> E_CharacterSpacingControl | None:
        return self.one_or_none(E_CharacterSpacingControl)

    @property
    def printTwoOnOne(self) -> E_PrintTwoOnOne | None:
        return self.one_or_none(E_PrintTwoOnOne)

    @property
    def strictFirstAndLastChars(self) -> E_StrictFirstAndLastChars | None:
        return self.one_or_none(E_StrictFirstAndLastChars)

    @property
    def noLineBreaksAfter(self) -> E_NoLineBreaksAfter | None:
        return self.one_or_none(E_NoLineBreaksAfter)

    @property
    def noLineBreaksBefore(self) -> E_NoLineBreaksBefore | None:
        return self.one_or_none(E_NoLineBreaksBefore)

    @property
    def savePreviewPicture(self) -> E_SavePreviewPicture | None:
        return self.one_or_none(E_SavePreviewPicture)

    @property
    def doNotValidateAgainstSchema(
        self,
    ) -> E_DoNotValidateAgainstSchema | None:
        return self.one_or_none(E_DoNotValidateAgainstSchema)

    @property
    def saveInvalidXml(self) -> E_SaveInvalidXml | None:
        return self.one_or_none(E_SaveInvalidXml)

    @property
    def ignoreMixedContent(self) -> E_IgnoreMixedContent | None:
        return self.one_or_none(E_IgnoreMixedContent)

    @property
    def alwaysShowPlaceholderText(self) -> E_AlwaysShowPlaceholderText | None:
        return self.one_or_none(E_AlwaysShowPlaceholderText)

    @property
    def doNotDemarcateInvalidXml(self) -> E_DoNotDemarcateInvalidXml | None:
        return self.one_or_none(E_DoNotDemarcateInvalidXml)

    @property
    def saveXmlDataOnly(self) -> E_SaveXmlDataOnly | None:
        return self.one_or_none(E_SaveXmlDataOnly)

    @property
    def useXSLTWhenSaving(self) -> E_UseXsltWhenSaving | None:
        return self.one_or_none(E_UseXsltWhenSaving)

    @property
    def saveThroughXslt(self) -> E_SaveThroughXslt | None:
        return self.one_or_none(E_SaveThroughXslt)

    @property
    def showXMLTags(self) -> E_ShowXmlTags | None:
        return self.one_or_none(E_ShowXmlTags)

    @property
    def alwaysMergeEmptyNamespace(self) -> E_AlwaysMergeEmptyNamespace | None:
        return self.one_or_none(E_AlwaysMergeEmptyNamespace)

    @property
    def updateFields(self) -> E_UpdateFields | None:
        return self.one_or_none(E_UpdateFields)

    @property
    def hdrShapeDefaults(self) -> E_HdrShapeDefaults | None:
        return self.one_or_none(E_HdrShapeDefaults)

    @property
    def footnotePr(self) -> E_FootnotePr | None:
        return self.one_or_none(E_FootnotePr)

    @property
    def endnotePr(self) -> E_EndnotePr | None:
        return self.one_or_none(E_EndnotePr)

    @property
    def compat(self) -> E_Compat | None:
        return self.one_or_none(E_Compat)

    @property
    def docVars(self) -> E_DocVars | None:
        return self.one_or_none(E_DocVars)

    @property
    def rsids(self) -> E_Rsids | None:
        return self.one_or_none(E_Rsids)

    @property
    def mathPr(self) -> E_MathPr | None:
        return self.one_or_none(E_MathPr)

    @property
    def attachedSchema(self) -> list[E_AttachedSchema]:
        return self.one_or_none(E_AttachedSchema)

    @property
    def themeFontLang(self) -> E_ThemeFontLang | None:
        return self.one_or_none(E_ThemeFontLang)

    @property
    def clrSchemeMapping(self) -> E_ClrSchemeMapping | None:
        return self.one_or_none(E_ClrSchemeMapping)

    @property
    def doNotIncludeSubdocsInStats(
        self,
    ) -> E_DoNotIncludeSubdocsInStats | None:
        return self.one_or_none(E_DoNotIncludeSubdocsInStats)

    @property
    def doNotAutoCompressPictures(self) -> E_DoNotAutoCompressPictures | None:
        return self.one_or_none(E_DoNotAutoCompressPictures)

    @property
    def forceUpgrade(self) -> E_ForceUpgrade | None:
        return self.one_or_none(E_ForceUpgrade)

    @property
    def captions(self) -> E_Captions | None:
        return self.one_or_none(E_Captions)

    @property
    def readModeInkLockDown(self) -> E_ReadModeInkLockDown | None:
        return self.one_or_none(E_ReadModeInkLockDown)

    @property
    def smartTagType(self) -> list[E_SmartTagType]:
        return self.one_or_none(E_SmartTagType)

    @property
    def schemaLibrary(self) -> E_SchemaLibrary | None:
        return self.one_or_none(E_SchemaLibrary)

    @property
    def shapeDefaults(self) -> E_ShapeDefaults | None:
        return self.one_or_none(E_ShapeDefaults)

    @property
    def doNotEmbedSmartTags(self) -> E_DoNotEmbedSmartTags | None:
        return self.one_or_none(E_DoNotEmbedSmartTags)

    @property
    def decimalSymbol(self) -> E_DecimalSymbol | None:
        return self.one_or_none(E_DecimalSymbol)

    @property
    def listSeparator(self) -> E_ListSeparator | None:
        return self.one_or_none(E_ListSeparator)


# TODO: end
class CT_StylePaneFilter(OxmlNSWml):
    pass


# TODO: end
class CT_StyleSort(OxmlNSWml):
    pass


# TODO: end
class CT_Captions(OxmlNSWml):
    pass


# TODO: end
class CT_SmartTagType(OxmlNSWml):
    pass


# TODO: end
class CT_ShapeDefaults(OxmlNSWml):
    pass


# -------------------- ELEMENTS --------------------
class E_Document(CT_Document, tag="document"):
    pass


class E_BookmarkStart(CT_Bookmark, tag="bookmarkStart"):
    pass


class E_BookmarkEnd(CT_MarkupRange, tag="bookmarkEnd"):
    pass


class E_MoveFromRangeStart(CT_MoveBookmark, tag="moveFromRangeStart"):
    pass


class E_MoveFromRangeEnd(CT_MarkupRange, tag="moveFromRangeEnd"):
    pass


class E_MoveToRangeStart(CT_MoveBookmark, tag="moveToRangeStart"):
    pass


class E_MoveToRangeEnd(CT_MarkupRange, tag="moveToRangeEnd"):
    pass


class E_CommentRangeStart(CT_MarkupRange, tag="commentRangeStart"):
    pass


class E_CommentRangeEnd(CT_MarkupRange, tag="commentRangeEnd"):
    pass


class E_CustomXmlInsRangeStart(CT_TrackChange, tag="customXmlInsRangeStart"):
    pass


class E_CustomXmlInsRangeEnd(CT_Markup, tag="customXmlInsRangeEnd"):
    pass


class E_CustomXmlDelRangeStart(CT_TrackChange, tag="customXmlDelRangeStart"):
    pass


class E_CustomXmlDelRangeEnd(CT_Markup, tag="customXmlDelRangeEnd"):
    pass


class E_CustomXmlMoveFromRangeStart(
    CT_TrackChange, tag="customXmlMoveFromRangeStart"
):
    pass


class E_CustomXmlMoveFromRangeEnd(CT_Markup, tag="customXmlMoveFromRangeEnd"):
    pass


class E_CustomXmlMoveToRangeStart(
    CT_TrackChange, tag="customXmlMoveToRangeStart"
):
    pass


class E_CustomXmlMoveToRangeEnd(CT_Markup, tag="customXmlMoveToRangeEnd"):
    pass


class E_ProofErr(CT_ProofErr, tag="proofErr"):
    pass


class E_PermStart(CT_PermStart, tag="permStart"):
    pass


class E_PermEnd(CT_Perm, tag="permEnd"):
    pass


class E_InsChange(CT_RunTrackChange, tag="ins"):
    pass


class E_Del(CT_RunTrackChange, tag="del"):
    pass


class E_MoveFromRunTrackChange(CT_RunTrackChange, tag="moveFrom"):
    pass


class E_MoveToRunTrackChange(CT_RunTrackChange, tag="moveTo"):
    pass


class E_CustomXmlBlock(CT_CustomXmlBlock, tag="customXml"):
    pass


class E_Sdt(CT_SdtBlock, tag="sdt"):
    pass


class E_P(CT_P, tag="p"):
    pass


class E_Tbl(CT_Tbl, tag="tbl"):
    pass


class E_AltChunk(CT_AltChunk, tag="altChunk"):
    pass


class E_TblPrExBase(CT_TblPrExBase, tag="tblPrEx"):
    pass


class E_TcPrInner(CT_TcPrInner, tag="tcPr"):
    pass


class E_TrPrBase(CT_TrPrBase, tag="trPr"):
    pass


class E_TblGridBase(CT_TblGridBase, tag="tblGrid"):
    pass


class E_TBlPrBase(CT_TblPrBase, tag="tblPr"):
    pass


class E_SectPrBase(CT_SectPrBase, tag="sectPr"):
    pass


class E_PPrChangeBase(CT_PPrBase, tag="pPr"):
    pass


class E_RPrOriginal(CT_RPrOriginal, tag="rPr"):
    pass


class E_ParaRPrOriginal(CT_ParaRPrOriginal, tag="rPr"):
    pass


class E_CustomXmlRun(CT_CustomXmlRun, tag="customXml"):
    pass


class E_Ilvl(CT_DecimalNumber, tag="ilvl"):
    pass


class E_NumId(CT_DecimalNumber, tag="numId"):
    pass


class E_NumberingChange(CT_TrackChangeNumbering, tag="numberingChange"):
    pass


class E_InsTrackChange(CT_TrackChange, tag="ins"):
    pass


class E_TopBorder(CT_Border, tag="top"):
    pass


class E_LeftBorder(CT_Border, tag="left"):
    pass


class E_BottomBorder(CT_Border, tag="bottom"):
    pass


class E_RightBorder(CT_Border, tag="right"):
    pass


class E_Between(CT_Border, tag="between"):
    pass


class E_Bar(CT_Border, tag="bar"):
    pass


class E_TabStop(CT_TabStop, tag="tab"):
    pass


class E_ParaRPr(CT_ParaRPr, tag="rPr"):
    pass


class E_SectPr(CT_SectPr, tag="sectPr"):
    pass


class E_PPrChange(CT_PPrChange, tag="pPrChange"):
    pass


class E_PStyle(CT_String, tag="pStyle"):
    pass


class E_KeepNext(CT_OnOff, tag="keepNext"):
    pass


class E_KeepLines(CT_OnOff, tag="keepLines"):
    pass


class E_PageBreakBefore(CT_OnOff, tag="pageBreakBefore"):
    pass


class E_FramePr(CT_FramePr, tag="framePr"):
    pass


class E_WidowControl(CT_OnOff, tag="widowControl"):
    pass


class E_NumPr(CT_NumPr, tag="numPr"):
    pass


class E_SuppressLineNumbers(CT_OnOff, tag="suppressLineNumbers"):
    pass


class E_PBdr(CT_PBdr, tag="pBdr"):
    pass


class E_Shd(CT_Shd, tag="shd"):
    pass


class E_Tabs(CT_Tabs, tag="tabs"):
    pass


class E_SuppressAutoHyphens(CT_OnOff, tag="suppressAutoHyphens"):
    pass


class E_Kinsoku(CT_OnOff, tag="kinsoku"):
    pass


class E_WordWrap(CT_OnOff, tag="wordWrap"):
    pass


class E_OverflowPunct(CT_OnOff, tag="overflowPunct"):
    pass


class E_TopLinePunct(CT_OnOff, tag="topLinePunct"):
    pass


class E_AutoSpaceDE(CT_OnOff, tag="autoSpaceDE"):
    pass


class E_AutoSpaceDN(CT_OnOff, tag="autoSpaceDN"):
    pass


class E_Bidi(CT_OnOff, tag="bidi"):
    pass


class E_AdjustRightInd(CT_OnOff, tag="adjustRightInd"):
    pass


class E_SnapToGrid(CT_OnOff, tag="snapToGrid"):
    pass


class E_Spacing(CT_Spacing, tag="spacing"):
    pass


class E_Ind(CT_Ind, tag="ind"):
    pass


class E_ContextualSpacing(CT_OnOff, tag="contextualSpacing"):
    pass


class E_MirrorIndents(CT_OnOff, tag="mirrorIndents"):
    pass


class E_SuppressOverlap(CT_OnOff, tag="suppressOverlap"):
    pass


class E_Jc(CT_Jc, tag="jc"):
    pass


class E_TextDirection(CT_TextDirection, tag="textDirection"):
    pass


class E_TextAlignment(CT_TextAlignment, tag="textAlignment"):
    pass


class E_TextboxTightWrap(CT_TextboxTightWrap, tag="textboxTightWrap"):
    pass


class E_OutlineLvl(CT_DecimalNumber, tag="outlineLvl"):
    pass


class E_DivId(CT_DecimalNumber, tag="divId"):
    pass


class E_CnfStyle(CT_Cnf, tag="cnfStyle"):
    pass


class E_Drawing(CT_Drawing, tag="drawing"):
    pass


class E_Control(CT_Control, tag="control"):
    pass


class E_ObjectLink(CT_ObjectLink, tag="objectLink"):
    pass


class E_ObjectEmbed(CT_ObjectEmbed, tag="objectEmbed"):
    pass


class E_Movie(CT_Rel, tag="movie"):
    pass


class E_FldData(CT_Text, tag="fldData"):
    pass


class E_FFData(CT_FFData, tag="ffData"):
    pass


class E_FFName(CT_FFName, tag="name"):
    pass


class E_Label(CT_DecimalNumber, tag="label"):
    pass


class E_TabIndex(CT_UnsignedDecimalNumber, tag="tabIndex"):
    pass


class E_Enabled(CT_OnOff, tag="enabled"):
    pass


class E_CalcOnExit(CT_OnOff, tag="calcOnExit"):
    pass


class E_EntryMacro(CT_MacroName, tag="entryMacro"):
    pass


class E_ExitMacro(CT_MacroName, tag="exitMacro"):
    pass


class E_HelpText(CT_FFHelpText, tag="helpText"):
    pass


class E_StatusText(CT_FFStatusText, tag="statusText"):
    pass


class E_FFCheckBox(CT_FFCheckBox, tag="checkBox"):
    pass


class E_FFDDList(CT_FFDDList, tag="ddList"):
    pass


class E_FFTextInput(CT_FFTextInput, tag="textInput"):
    pass


class E_Size(CT_HpsMeasure, tag="size"):
    pass


class E_SizeAuto(CT_OnOff, tag="sizeAuto"):
    pass


class E_DefaultOnOff(CT_OnOff, tag="default"):
    pass


class E_Checked(CT_OnOff, tag="checked"):
    pass


class E_Result(CT_DecimalNumber, tag="result"):
    pass


class E_DefaultDecimal(CT_DecimalNumber, tag="default"):
    pass


class E_ListEntry(CT_String, tag="listEntry"):
    pass


class E_Type(CT_FFTextType, tag="type"):
    pass


class E_DefaultString(CT_String, tag="default"):
    pass


class E_MaxLength(CT_DecimalNumber, tag="maxLength"):
    pass


class E_Format(CT_String, tag="format"):
    pass


class E_TopPageBorder(CT_TopPageBorder, tag="top"):
    pass


class E_LeftPageBorder(CT_PageBorder, tag="left"):
    pass


class E_BottomPageBorder(CT_BottomPageBorder, tag="bottom"):
    pass


class E_RightPageBorder(CT_PageBorder, tag="right"):
    pass


class E_Col(CT_Column, tag="col"):
    pass


class E_FootnotePr(CT_FtnProps, tag="footnotePr"):
    pass


class E_EdnProps(CT_EdnProps, tag="endnotePr"):
    pass


class E_SectType(CT_SectType, tag="type"):
    pass


class E_PageSz(CT_PageSz, tag="pgSz"):
    pass


class E_PageMar(CT_PageMar, tag="pgMar"):
    pass


class E_PaperSource(CT_PaperSource, tag="paperSrc"):
    pass


class E_PageBorders(CT_PageBorders, tag="pgBorders"):
    pass


class E_LineNumber(CT_LineNumber, tag="lnNumType"):
    pass


class E_PageNumber(CT_PageNumber, tag="pgNumType"):
    pass


class E_Columns(CT_Columns, tag="cols"):
    pass


class E_FormProt(CT_OnOff, tag="formProt"):
    pass


class E_VerticalJc(CT_VerticalJc, tag="vAlign"):
    pass


class E_NoEndnote(CT_OnOff, tag="noEndnote"):
    pass


class E_TitlePg(CT_OnOff, tag="titlePg"):
    pass


class E_RtlGutter(CT_OnOff, tag="rtlGutter"):
    pass


class E_DocGrid(CT_DocGrid, tag="docGrid"):
    pass


class E_PrinterSettings(CT_Rel, tag="printerSettings"):
    pass


class E_SectPrChange(CT_SectPrChange, tag="sectPrChange"):
    pass


class E_HeaderReference(CT_HdrFtrRef, tag="headerReference"):
    pass


class E_FooterReference(CT_HdrFtrRef, tag="footerReference"):
    pass


class E_RPr(CT_RPr, tag="rPr"):
    pass


class E_Br(CT_Br, tag="br"):
    pass


class E_T(CT_Text, tag="t"):
    pass


class E_ContentPart(CT_Rel, tag="contentPart"):
    pass


class E_DelText(CT_Text, tag="delText"):
    pass


class E_InstrText(CT_Text, tag="instrText"):
    pass


class E_DelInstrText(CT_Text, tag="delInstrText"):
    pass


class E_NoBreakHyphen(CT_Empty, tag="noBreakHyphen"):
    pass


class E_SoftHyphen(CT_Empty, tag="softHyphen"):
    pass


class E_DayShort(CT_Empty, tag="dayShort"):
    pass


class E_MonthShort(CT_Empty, tag="monthShort"):
    pass


class E_YearShort(CT_Empty, tag="yearShort"):
    pass


class E_DayLong(CT_Empty, tag="dayLong"):
    pass


class E_MonthLong(CT_Empty, tag="monthLong"):
    pass


class E_YearLong(CT_Empty, tag="yearLong"):
    pass


class E_AnnotationRef(CT_Empty, tag="annotationRef"):
    pass


class E_FootnoteRef(CT_Empty, tag="footnoteRef"):
    pass


class E_EndnoteRef(CT_Empty, tag="endnoteRef"):
    pass


class E_Separator(CT_Empty, tag="separator"):
    pass


class E_ContinuationSeparator(CT_Empty, tag="continuationSeparator"):
    pass


class E_Sym(CT_Sym, tag="sym"):
    pass


class E_PgNum(CT_Empty, tag="pgNum"):
    pass


class E_Cr(CT_Empty, tag="cr"):
    pass


class E_Tab(CT_Empty, tag="tab"):
    pass


class E_Object(CT_Object, tag="object"):
    pass


class E_Pict(CT_Picture, tag="pict"):
    pass


class E_FldChar(CT_FldChar, tag="fldChar"):
    pass


class E_Ruby(CT_Ruby, tag="ruby"):
    pass


class E_FootnoteReference(CT_FtnEdnRef, tag="footnoteReference"):
    pass


class E_EndnoteReference(CT_FtnEdnRef, tag="endnoteReference"):
    pass


class E_CommentReference(CT_Markup, tag="commentReference"):
    pass


class E_PTab(CT_PTab, tag="ptab"):
    pass


class E_LastRenderedPageBreak(CT_Empty, tag="lastRenderedPageBreak"):
    pass


class E_RPrChange(CT_RPrChange, tag="rPrChange"):
    pass


class E_RStyle(CT_String, tag="rStyle"):
    pass


class E_RFonts(CT_Fonts, tag="rFonts"):
    pass


class E_B(CT_OnOff, tag="b"):
    pass


class E_BCs(CT_OnOff, tag="bCs"):
    pass


class E_I(CT_OnOff, tag="i"):
    pass


class E_ICs(CT_OnOff, tag="iCs"):
    pass


class E_Caps(CT_OnOff, tag="caps"):
    pass


class E_SmallCaps(CT_OnOff, tag="smallCaps"):
    pass


class E_Strike(CT_OnOff, tag="strike"):
    pass


class E_DStrike(CT_OnOff, tag="dstrike"):
    pass


class E_Outline(CT_OnOff, tag="outline"):
    pass


class E_Shadow(CT_OnOff, tag="shadow"):
    pass


class E_Emboss(CT_OnOff, tag="emboss"):
    pass


class E_Imprint(CT_OnOff, tag="imprint"):
    pass


class E_NoProof(CT_OnOff, tag="noProof"):
    pass


class E_Vanish(CT_OnOff, tag="vanish"):
    pass


class E_WebHidden(CT_OnOff, tag="webHidden"):
    pass


class E_Color(CT_Color, tag="color"):
    pass


class E_SpacingTwips(CT_SignedTwipsMeasure, tag="spacing"):
    pass


class E_W(CT_TextScale, tag="w"):
    pass


class E_Kern(CT_HpsMeasure, tag="kern"):
    pass


class E_Position(CT_SignedHpsMeasure, tag="position"):
    pass


class E_Sz(CT_HpsMeasure, tag="sz"):
    pass


class E_SzCs(CT_HpsMeasure, tag="szCs"):
    pass


class E_Highlight(CT_Highlight, tag="highlight"):
    pass


class E_U(CT_Underline, tag="u"):
    pass


class E_Effect(CT_TextEffect, tag="effect"):
    pass


class E_Bdr(CT_Border, tag="bdr"):
    pass


class E_FitText(CT_FitText, tag="fitText"):
    pass


class E_VertAlign(CT_VerticalAlignRun, tag="vertAlign"):
    pass


class E_Rtl(CT_OnOff, tag="rtl"):
    pass


class E_Cs(CT_OnOff, tag="cs"):
    pass


class E_Em(CT_Em, tag="em"):
    pass


class E_Lang(CT_Language, tag="lang"):
    pass


class E_EastAsianLayout(CT_EastAsianLayout, tag="eastAsianLayout"):
    pass


class E_SpecVanish(CT_OnOff, tag="specVanish"):
    pass


class E_OMathOnOff(CT_OnOff, tag="oMath"):
    pass


class E_DelRPrChange(CT_RPrChange, tag="del"):
    pass


class E_DelTrackChange(CT_TrackChange, tag="del"):
    pass


class E_MoveFromTrackChange(CT_TrackChange, tag="moveFrom"):
    pass


class E_MoveToTrackChange(CT_TrackChange, tag="moveTo"):
    pass


class E_RPrParaRPrChange(CT_ParaRPrChange, tag="rPrChange"):
    pass


class E_AltChunkPr(CT_AltChunkPr, tag="altChunkPr"):
    pass


class E_MatchSrc(CT_OnOff, tag="matchSrc"):
    pass


class E_RubyAlign(CT_RubyAlign, tag="rubyAlign"):
    pass


class E_Hps(CT_HpsMeasure, tag="hps"):
    pass


class E_HpsRaise(CT_HpsMeasure, tag="hpsRaise"):
    pass


class E_HpsBaseText(CT_HpsMeasure, tag="hpsBaseText"):
    pass


class E_Lid(CT_Lang, tag="lid"):
    pass


class E_Dirty(CT_OnOff, tag="dirty"):
    pass


class E_R(CT_R, tag="r"):
    pass


class E_RubyPr(CT_RubyPr, tag="rubyPr"):
    pass


class E_Rt(CT_RubyContent, tag="rt"):
    pass


class E_RubyBase(CT_RubyContent, tag="rubyBase"):
    pass


class E_DateFormat(CT_String, tag="dateFormat"):
    pass


class E_StoreMappedDataAs(CT_SdtDateMappingType, tag="storeMappedDataAs"):
    pass


class E_Calendar(CT_CalendarType, tag="calendar"):
    pass


class E_Listitem(CT_SdtListItem, tag="listItem"):
    pass


class E_DocPartGallery(CT_String, tag="docPartGallery"):
    pass


class E_DocPartCategory(CT_String, tag="docPartCategory"):
    pass


class E_DocPartUnique(CT_OnOff, tag="docPartUnique"):
    pass


class E_DocPart(CT_String, tag="docPart"):
    pass


class E_Alias(CT_String, tag="alias"):
    pass


class E_Tag(CT_String, tag="tag"):
    pass


class E_Id(CT_DecimalNumber, tag="id"):
    pass


class E_Lock(CT_Lock, tag="lock"):
    pass


class E_Placeholder(CT_Placeholder, tag="placeholder"):
    pass


class E_Temporary(CT_OnOff, tag="temporary"):
    pass


class E_ShowingPlcHdr(CT_OnOff, tag="showingPlcHdr"):
    pass


class E_DataBinding(CT_DataBinding, tag="dataBinding"):
    pass


class E_Equation(CT_Empty, tag="equation"):
    pass


class E_ComboBox(CT_SdtComboBox, tag="comboBox"):
    pass


class E_Date(CT_SdtDate, tag="date"):
    pass


class E_DocPartObj(CT_SdtDocPart, tag="docPartObj"):
    pass


class E_DocPartList(CT_SdtDocPart, tag="docPartList"):
    pass


class E_DropDownList(CT_SdtDropDownList, tag="dropDownList"):
    pass


class E_Picture(CT_Empty, tag="picture"):
    pass


class E_RichText(CT_Empty, tag="richText"):
    pass


class E_Text(CT_SdtText, tag="text"):
    pass


class E_Citation(CT_Empty, tag="citation"):
    pass


class E_Group(CT_Empty, tag="group"):
    pass


class E_Bibliography(CT_Empty, tag="bibliography"):
    pass


class E_SdtPr(CT_SdtPr, tag="sdtPr"):
    pass


class E_SdtEndPr(CT_SdtEndPr, tag="sdtEndPr"):
    pass


class E_SdtContentBlock(CT_SdtContentBlock, tag="sdtContent"):
    pass


class E_SdtContentRun(CT_SdtContentRun, tag="sdtContent"):
    pass


class E_SdtContentCell(CT_SdtContentCell, tag="sdtContent"):
    pass


class E_SdtContentRow(CT_SdtContentRow, tag="sdtContent"):
    pass


class E_CustomXmlPr(CT_CustomXmlPr, tag="customXmlPr"):
    pass


class E_SmartTagPr(CT_SmartTagPr, tag="smartTagPr"):
    pass


class E_PlaceholderString(CT_String, tag="placeholder"):
    pass


class E_Attr(CT_Attr, tag="attr"):
    pass


class E_PPr(CT_PPr, tag="pPr"):
    pass


class E_TblGridCol(CT_TblGridCol, tag="gridCol"):
    pass


class E_TblGridChange(CT_TblGridChange, tag="tblGridChange"):
    pass


class E_StartBorder(CT_Border, tag="start"):
    pass


class E_EndBorder(CT_Border, tag="end"):
    pass


class E_InsideHBorder(CT_Border, tag="insideH"):
    pass


class E_InsideVBorder(CT_Border, tag="insideV"):
    pass


class E_Tl2BrBorder(CT_Border, tag="tl2br"):
    pass


class E_Tr2BlBorder(CT_Border, tag="tr2bl"):
    pass


class E_TopTblWidth(CT_TblWidth, tag="top"):
    pass


class E_StartTblWidth(CT_TblWidth, tag="start"):
    pass


class E_LeftTblWidth(CT_TblWidth, tag="left"):
    pass


class E_BottomTblWidth(CT_TblWidth, tag="bottom"):
    pass


class E_EndTblWidth(CT_TblWidth, tag="end"):
    pass


class E_RightTblWidth(CT_TblWidth, tag="right"):
    pass


class E_TcW(CT_TblWidth, tag="tcW"):
    pass


class E_GridSpan(CT_DecimalNumber, tag="gridSpan"):
    pass


class E_HMerge(CT_HMerge, tag="hMerge"):
    pass


class E_VMerge(CT_VMerge, tag="vMerge"):
    pass


class E_TcBorders(CT_TcBorders, tag="tcBorders"):
    pass


class E_NoWrap(CT_OnOff, tag="noWrap"):
    pass


class E_TcMar(CT_TcMar, tag="tcMar"):
    pass


class E_TcFitText(CT_OnOff, tag="tcFitText"):
    pass


class E_VAlign(CT_VerticalJc, tag="vAlign"):
    pass


class E_HideMark(CT_OnOff, tag="hideMark"):
    pass


class E_Headers(CT_Headers, tag="headers"):
    pass


class E_TcPrChange(CT_TcPrChange, tag="tcPrChange"):
    pass


class E_CellIns(CT_TrackChange, tag="cellIns"):
    pass


class E_CellDel(CT_TrackChange, tag="cellDel"):
    pass


class E_CellMerge(CT_TrackChange, tag="cellMerge"):
    pass


class E_TcPr(CT_TcPr, tag="tcPr"):
    pass


class E_Header(CT_String, tag="header"):
    pass


class E_GridBefore(CT_DecimalNumber, tag="gridBefore"):
    pass


class E_GridAfter(CT_DecimalNumber, tag="gridAfter"):
    pass


class E_WBefore(CT_TblWidth, tag="wBefore"):
    pass


class E_WAfter(CT_TblWidth, tag="wAfter"):
    pass


class E_CantSplit(CT_OnOff, tag="cantSplit"):
    pass


class E_TrHeight(CT_Height, tag="trHeight"):
    pass


class E_TblHeader(CT_OnOff, tag="tblHeader"):
    pass


class E_TblCellSpacing(CT_TblWidth, tag="tblCellSpacing"):
    pass


class E_JcTable(CT_JcTable, tag="jc"):
    pass


class E_Hidden(CT_OnOff, tag="hidden"):
    pass


class E_TrPrChange(CT_TrPrChange, tag="trPrChange"):
    pass


class E_TblPrEx(CT_TblPrEx, tag="tblPrEx"):
    pass


class E_TrPr(CT_TrPr, tag="trPr"):
    pass


class E_TblStyle(CT_String, tag="tblStyle"):
    pass


class E_TblPPr(CT_TblPPr, tag="tblpPr"):
    pass


class E_TblOverlap(CT_TblOverlap, tag="tblOverlap"):
    pass


class E_BidiVisual(CT_OnOff, tag="bidiVisual"):
    pass


class E_TblStyleRowBandSize(CT_DecimalNumber, tag="tblStyleRowBandSize"):
    pass


class E_TblStyleColBandSize(CT_DecimalNumber, tag="tblStyleColBandSize"):
    pass


class E_TblWidth(CT_TblWidth, tag="tblW"):
    pass


class E_TblInd(CT_TblWidth, tag="tblInd"):
    pass


class E_TblBorders(CT_TblBorders, tag="tblBorders"):
    pass


class E_TblLayout(CT_TblLayoutType, tag="tblLayout"):
    pass


class E_TblCellMar(CT_TblCellMar, tag="tblCellMar"):
    pass


class E_TblLook(CT_TblLook, tag="tblLook"):
    pass


class E_TblCaption(CT_String, tag="tblCaption"):
    pass


class E_TblDescription(CT_String, tag="tblDescription"):
    pass


class E_TblPrChange(CT_TblPrChange, tag="tblPrChange"):
    pass


class E_TblPrExChange(CT_TblPrExChange, tag="tblPrExChange"):
    pass


class E_TblPr(CT_TblPr, tag="tblPr"):
    pass


class E_TblGrid(CT_TblGrid, tag="tblGrid"):
    pass


class E_FtnPos(CT_FtnPos, tag="pos"):
    pass


class E_NumFmt(CT_NumFmt, tag="numFmt"):
    pass


class E_NumStart(CT_DecimalNumber, tag="numStart"):
    pass


class E_NumRestart(CT_NumRestart, tag="numRestart"):
    pass


class E_EdnPos(CT_EdnPos, tag="pos"):
    pass


class E_Footnote(CT_FtnEdnSepRef, tag="footnote"):
    pass


class E_Endnote(CT_FtnEdnSepRef, tag="endnote"):
    pass


class E_Active(CT_OnOff, tag="active"):
    pass


class E_Column(CT_DecimalNumber, tag="column"):
    pass


class E_UniqueTag(CT_Base64Binary, tag="uniqueTag"):
    pass


class E_RecipientData(CT_RecipientData, tag="recipientData"):
    pass


class E_Recipients(CT_Recipients, tag="recipients"):
    pass


class E_MailMergeOdsoFmdFieldType(CT_MailMergeOdsoFMDFieldType, tag="type"):
    pass


class E_Name(CT_String, tag="name"):
    pass


class E_MappedName(CT_String, tag="mappedName"):
    pass


class E_DynamicAddress(CT_OnOff, tag="dynamicAddress"):
    pass


class E_Udl(CT_String, tag="udl"):
    pass


class E_Table(CT_String, tag="table"):
    pass


class E_Src(CT_Rel, tag="src"):
    pass


class E_ColDelim(CT_DecimalNumber, tag="colDelim"):
    pass


class E_MailMergeSourceType(CT_MailMergeSourceType, tag="type"):
    pass


class E_FHdr(CT_OnOff, tag="fHdr"):
    pass


class E_FieldMapData(CT_OdsoFieldMapData, tag="fieldMapData"):
    pass


class E_OdsoRecipientData(CT_Rel, tag="recipientData"):
    pass


class E_MainDocumentType(CT_MailMergeDocType, tag="mainDocumentType"):
    pass


class E_LinkToQuery(CT_OnOff, tag="linkToQuery"):
    pass


class E_MailMergeDataType(CT_MailMergeDataType, tag="dataType"):
    pass


class E_ConnectString(CT_String, tag="connectString"):
    pass


class E_Query(CT_String, tag="query"):
    pass


class E_DataSource(CT_Rel, tag="dataSource"):
    pass


class E_HeaderSource(CT_Rel, tag="headerSource"):
    pass


class E_DoNotSuppressBlankLines(CT_OnOff, tag="doNotSuppressBlankLines"):
    pass


class E_MailMergeDest(CT_MailMergeDest, tag="destination"):
    pass


class E_AddressFieldName(CT_String, tag="addressFieldName"):
    pass


class E_MailSubject(CT_String, tag="mailSubject"):
    pass


class E_MailAsAttachment(CT_OnOff, tag="mailAsAttachment"):
    pass


class E_ViewMergedData(CT_OnOff, tag="viewMergedData"):
    pass


class E_ActiveRecord(CT_DecimalNumber, tag="activeRecord"):
    pass


class E_CheckErrors(CT_DecimalNumber, tag="checkErrors"):
    pass


class E_Odso(CT_Odso, tag="odso"):
    pass


class E_UseSingleBorderforContiguousCells(
    CT_OnOff, tag="useSingleBorderforContiguousCells"
):
    pass


class E_WpJustification(CT_OnOff, tag="wpJustification"):
    pass


class E_NoTabHangInd(CT_OnOff, tag="noTabHangInd"):
    pass


class E_NoLeading(CT_OnOff, tag="noLeading"):
    pass


class E_SpaceForUL(CT_OnOff, tag="spaceForUL"):
    pass


class E_NoColumnBalance(CT_OnOff, tag="noColumnBalance"):
    pass


class E_BalanceSingleByteDoubleByteWidth(
    CT_OnOff, tag="balanceSingleByteDoubleByteWidth"
):
    pass


class E_NoExtraLineSpacing(CT_OnOff, tag="noExtraLineSpacing"):
    pass


class E_DoNotLeaveBackslashAlone(CT_OnOff, tag="doNotLeaveBackslashAlone"):
    pass


class E_UlTrailSpace(CT_OnOff, tag="ulTrailSpace"):
    pass


class E_DoNotExpandShiftReturn(CT_OnOff, tag="doNotExpandShiftReturn"):
    pass


class E_SpacingInWholePoints(CT_OnOff, tag="spacingInWholePoints"):
    pass


class E_LineWrapLikeWord6(CT_OnOff, tag="lineWrapLikeWord6"):
    pass


class E_PrintBodyTextBeforeHeader(CT_OnOff, tag="printBodyTextBeforeHeader"):
    pass


class E_PrintColBlack(CT_OnOff, tag="printColBlack"):
    pass


class E_WpSpaceWidth(CT_OnOff, tag="wpSpaceWidth"):
    pass


class E_ShowBreaksInFrames(CT_OnOff, tag="showBreaksInFrames"):
    pass


class E_SubFontBySize(CT_OnOff, tag="subFontBySize"):
    pass


class E_SuppressBottomSpacing(CT_OnOff, tag="suppressBottomSpacing"):
    pass


class E_SuppressTopSpacing(CT_OnOff, tag="suppressTopSpacing"):
    pass


class E_SuppressSpacingAtTopOfPage(CT_OnOff, tag="suppressSpacingAtTopOfPage"):
    pass


class E_SuppressTopSpacingWP(CT_OnOff, tag="suppressTopSpacingWP"):
    pass


class E_SuppressSpBfAfterPgBrk(CT_OnOff, tag="suppressSpBfAfterPgBrk"):
    pass


class E_SwapBordersFacingPages(CT_OnOff, tag="swapBordersFacingPages"):
    pass


class E_ConvMailMergeEsc(CT_OnOff, tag="convMailMergeEsc"):
    pass


class E_TruncateFontHeightsLikeWP6(CT_OnOff, tag="truncateFontHeightsLikeWP6"):
    pass


class E_MwSmallCaps(CT_OnOff, tag="mwSmallCaps"):
    pass


class E_UsePrinterMetrics(CT_OnOff, tag="usePrinterMetrics"):
    pass


class E_DoNotSuppressParagraphBorders(
    CT_OnOff, tag="doNotSuppressParagraphBorders"
):
    pass


class E_WrapTrailSpaces(CT_OnOff, tag="wrapTrailSpaces"):
    pass


class E_FootnoteLayoutLikeWW8(CT_OnOff, tag="footnoteLayoutLikeWW8"):
    pass


class E_ShapeLayoutLikeWW8(CT_OnOff, tag="shapeLayoutLikeWW8"):
    pass


class E_AlignTablesRowByRow(CT_OnOff, tag="alignTablesRowByRow"):
    pass


class E_ForgetLastTabAlignment(CT_OnOff, tag="forgetLastTabAlignment"):
    pass


class E_AdjustLineHeightInTable(CT_OnOff, tag="adjustLineHeightInTable"):
    pass


class E_AutoSpaceLikeWord95(CT_OnOff, tag="autoSpaceLikeWord95"):
    pass


class E_NoSpaceRaiseLower(CT_OnOff, tag="noSpaceRaiseLower"):
    pass


class E_DoNotUseHTMLParagraphAutoSpacing(
    CT_OnOff, tag="doNotUseHTMLParagraphAutoSpacing"
):
    pass


class E_LayoutRawTableWidth(CT_OnOff, tag="layoutRawTableWidth"):
    pass


class E_LayoutTableRowsApart(CT_OnOff, tag="layoutTableRowsApart"):
    pass


class E_UseWord97LineBreakRules(CT_OnOff, tag="useWord97LineBreakRules"):
    pass


class E_DoNotBreakWrappedTables(CT_OnOff, tag="doNotBreakWrappedTables"):
    pass


class E_DoNotSnapToGridInCell(CT_OnOff, tag="doNotSnapToGridInCell"):
    pass


class E_SelectFldWithFirstOrLastChar(
    CT_OnOff, tag="selectFldWithFirstOrLastChar"
):
    pass


class E_ApplyBreakingRules(CT_OnOff, tag="applyBreakingRules"):
    pass


class E_DoNotWrapTextWithPunct(CT_OnOff, tag="doNotWrapTextWithPunct"):
    pass


class E_DoNotUseEastAsianBreakRules(
    CT_OnOff, tag="doNotUseEastAsianBreakRules"
):
    pass


class E_UseWord2002TableStyleRules(CT_OnOff, tag="useWord2002TableStyleRules"):
    pass


class E_GrowAutofit(CT_OnOff, tag="growAutofit"):
    pass


class E_UseFELayout(CT_OnOff, tag="useFELayout"):
    pass


class E_UseNormalStyleForList(CT_OnOff, tag="useNormalStyleForList"):
    pass


class E_DoNotUseIndentAsNumberingTabStop(
    CT_OnOff, tag="doNotUseIndentAsNumberingTabStop"
):
    pass


class E_UseAltKinsokuLineBreakRules(
    CT_OnOff, tag="useAltKinsokuLineBreakRules"
):
    pass


class E_AllowSpaceOfSameStyleInTable(
    CT_OnOff, tag="allowSpaceOfSameStyleInTable"
):
    pass


class E_DoNotSuppressIndentation(CT_OnOff, tag="doNotSuppressIndentation"):
    pass


class E_DoNotAutofitConstrainedTables(
    CT_OnOff, tag="doNotAutofitConstrainedTables"
):
    pass


class E_AutofitToFirstFixedWidthCell(
    CT_OnOff, tag="autofitToFirstFixedWidthCell"
):
    pass


class E_UnderlineTabInNumList(CT_OnOff, tag="underlineTabInNumList"):
    pass


class E_DisplayHangulFixedWidth(CT_OnOff, tag="displayHangulFixedWidth"):
    pass


class E_SplitPgBreakAndParaMark(CT_OnOff, tag="splitPgBreakAndParaMark"):
    pass


class E_DoNotVertAlignCellWithSp(CT_OnOff, tag="doNotVertAlignCellWithSp"):
    pass


class E_DoNotBreakConstrainedForcedTable(
    CT_OnOff, tag="doNotBreakConstrainedForcedTable"
):
    pass


class E_DoNotVertAlignInTxbx(CT_OnOff, tag="doNotVertAlignInTxbx"):
    pass


class E_UseAnsiKerningPairs(CT_OnOff, tag="useAnsiKerningPairs"):
    pass


class E_CachedColBalance(CT_OnOff, tag="cachedColBalance"):
    pass


class E_CompatSetting(CT_CompatSetting, tag="compatSetting"):
    pass


class E_DocVar(CT_DocVar, tag="docVar"):
    pass


class E_RsidRoot(CT_LongHexNumber, tag="rsidRoot"):
    pass


class E_Rsid(CT_LongHexNumber, tag="rsid"):
    pass


class E_PPrGeneral(CT_PPrGeneral, tag="pPr"):
    pass


class E_RPrDefault(CT_RPrDefault, tag="rPrDefault"):
    pass


class E_PPrDefault(CT_PPrDefault, tag="pPrDefault"):
    pass


class E_WriteProtection(CT_WriteProtection, tag="writeProtection"):
    pass


class E_View(CT_View, tag="view"):
    pass


class E_Zoom(CT_Zoom, tag="zoom"):
    pass


class E_RemovePersonalInformation(CT_OnOff, tag="removePersonalInformation"):
    pass


class E_RemoveDateAndTime(CT_OnOff, tag="removeDateAndTime"):
    pass


class E_DoNotDisplayPageBoundaries(CT_OnOff, tag="doNotDisplayPageBoundaries"):
    pass


class E_DisplayBackgroundShape(CT_OnOff, tag="displayBackgroundShape"):
    pass


class E_PrintPostScriptOverText(CT_OnOff, tag="printPostScriptOverText"):
    pass


class E_PrintFractionalCharacterWidth(
    CT_OnOff, tag="printFractionalCharacterWidth"
):
    pass


class E_PrintFormsData(CT_OnOff, tag="printFormsData"):
    pass


class E_EmbedTrueTypeFonts(CT_OnOff, tag="embedTrueTypeFonts"):
    pass


class E_EmbedSystemFonts(CT_OnOff, tag="embedSystemFonts"):
    pass


class E_SaveSubsetFonts(CT_OnOff, tag="saveSubsetFonts"):
    pass


class E_SaveFormsData(CT_OnOff, tag="saveFormsData"):
    pass


class E_MirrorMargins(CT_OnOff, tag="mirrorMargins"):
    pass


class E_AlignBordersAndEdges(CT_OnOff, tag="alignBordersAndEdges"):
    pass


class E_BordersDoNotSurroundHeader(CT_OnOff, tag="bordersDoNotSurroundHeader"):
    pass


class E_BordersDoNotSurroundFooter(CT_OnOff, tag="bordersDoNotSurroundFooter"):
    pass


class E_GutterAtTop(CT_OnOff, tag="gutterAtTop"):
    pass


class E_HideSpellingErrors(CT_OnOff, tag="hideSpellingErrors"):
    pass


class E_HideGrammaticalErrors(CT_OnOff, tag="hideGrammaticalErrors"):
    pass


class E_ActiveWritingStyle(CT_WritingStyle, tag="activeWritingStyle"):
    pass


class E_ProofState(CT_Proof, tag="proofState"):
    pass


class E_FormsDesign(CT_OnOff, tag="formsDesign"):
    pass


class E_AttachedTemplate(CT_Rel, tag="attachedTemplate"):
    pass


class E_LinkStyles(CT_OnOff, tag="linkStyles"):
    pass


class E_StylePaneFormatFilter(CT_StylePaneFilter, tag="stylePaneFormatFilter"):
    pass


class E_StylePaneSortMethod(CT_StyleSort, tag="stylePaneSortMethod"):
    pass


class E_DocumentType(CT_DocType, tag="documentType"):
    pass


class E_MailMerge(CT_MailMerge, tag="mailMerge"):
    pass


class E_RevisionView(CT_TrackChangesView, tag="revisionView"):
    pass


class E_TrackRevisions(CT_OnOff, tag="trackRevisions"):
    pass


class E_DoNotTrackMoves(CT_OnOff, tag="doNotTrackMoves"):
    pass


class E_DoNotTrackFormatting(CT_OnOff, tag="doNotTrackFormatting"):
    pass


class E_DocumentProtection(CT_DocProtect, tag="documentProtection"):
    pass


class E_AutoFormatOverride(CT_OnOff, tag="autoFormatOverride"):
    pass


class E_StyleLockTheme(CT_OnOff, tag="styleLockTheme"):
    pass


class E_StyleLockQFSet(CT_OnOff, tag="styleLockQFSet"):
    pass


class E_DefaultTabStop(CT_TwipsMeasure, tag="defaultTabStop"):
    pass


class E_AutoHyphenation(CT_OnOff, tag="autoHyphenation"):
    pass


class E_ConsecutiveHyphenLimit(CT_DecimalNumber, tag="consecutiveHyphenLimit"):
    pass


class E_HyphenationZone(CT_TwipsMeasure, tag="hyphenationZone"):
    pass


class E_DoNotHyphenateCaps(CT_OnOff, tag="doNotHyphenateCaps"):
    pass


class E_ShowEnvelope(CT_OnOff, tag="showEnvelope"):
    pass


class E_SummaryLength(CT_DecimalNumberOrPrecent, tag="summaryLength"):
    pass


class E_ClickAndTypeStyle(CT_String, tag="clickAndTypeStyle"):
    pass


class E_DefaultTableStyle(CT_String, tag="defaultTableStyle"):
    pass


class E_EvenAndOddHeaders(CT_OnOff, tag="evenAndOddHeaders"):
    pass


class E_BookFoldRevPrinting(CT_OnOff, tag="bookFoldRevPrinting"):
    pass


class E_BookFoldPrinting(CT_OnOff, tag="bookFoldPrinting"):
    pass


class E_BookFoldPrintingSheets(CT_DecimalNumber, tag="bookFoldPrintingSheets"):
    pass


class E_DrawingGridHorizontalSpacing(
    CT_TwipsMeasure, tag="drawingGridHorizontalSpacing"
):
    pass


class E_DrawingGridVerticalSpacing(
    CT_TwipsMeasure, tag="drawingGridVerticalSpacing"
):
    pass


class E_DisplayHorizontalDrawingGridEvery(
    CT_DecimalNumber, tag="displayHorizontalDrawingGridEvery"
):
    pass


class E_DisplayVerticalDrawingGridEvery(
    CT_DecimalNumber, tag="displayVerticalDrawingGridEvery"
):
    pass


class E_DoNotUseMarginsForDrawingGridOrigin(
    CT_OnOff, tag="doNotUseMarginsForDrawingGridOrigin"
):
    pass


class E_DrawingGridHorizontalOrigin(
    CT_TwipsMeasure, tag="drawingGridHorizontalOrigin"
):
    pass


class E_DrawingGridVerticalOrigin(
    CT_TwipsMeasure, tag="drawingGridVerticalOrigin"
):
    pass


class E_DoNotShadeFormData(CT_OnOff, tag="doNotShadeFormData"):
    pass


class E_NoPunctuationKerning(CT_OnOff, tag="noPunctuationKerning"):
    pass


class E_CharacterSpacingControl(
    CT_CharacterSpacing, tag="characterSpacingControl"
):
    pass


class E_PrintTwoOnOne(CT_OnOff, tag="printTwoOnOne"):
    pass


class E_StrictFirstAndLastChars(CT_OnOff, tag="strictFirstAndLastChars"):
    pass


class E_NoLineBreaksAfter(CT_Kinsoku, tag="noLineBreaksAfter"):
    pass


class E_NoLineBreaksBefore(CT_Kinsoku, tag="noLineBreaksBefore"):
    pass


class E_SavePreviewPicture(CT_OnOff, tag="savePreviewPicture"):
    pass


class E_DoNotValidateAgainstSchema(CT_OnOff, tag="doNotValidateAgainstSchema"):
    pass


class E_SaveInvalidXml(CT_OnOff, tag="saveInvalidXml"):
    pass


class E_IgnoreMixedContent(CT_OnOff, tag="ignoreMixedContent"):
    pass


class E_AlwaysShowPlaceholderText(CT_OnOff, tag="alwaysShowPlaceholderText"):
    pass


class E_DoNotDemarcateInvalidXml(CT_OnOff, tag="doNotDemarcateInvalidXml"):
    pass


class E_SaveXmlDataOnly(CT_OnOff, tag="saveXmlDataOnly"):
    pass


class E_UseXsltWhenSaving(CT_OnOff, tag="useXSLTWhenSaving"):
    pass


class E_SaveThroughXslt(CT_SaveThroughXslt, tag="saveThroughXslt"):
    pass


class E_ShowXmlTags(CT_OnOff, tag="showXMLTags"):
    pass


class E_AlwaysMergeEmptyNamespace(CT_OnOff, tag="alwaysMergeEmptyNamespace"):
    pass


class E_UpdateFields(CT_OnOff, tag="updateFields"):
    pass


class E_HdrShapeDefaults(CT_ShapeDefaults, tag="hdrShapeDefaults"):
    pass


class E_EndnotePr(CT_EdnDocProps, tag="endnotePr"):
    pass


class E_Compat(CT_Compat, tag="compat"):
    pass


class E_DocVars(CT_DocVars, tag="docVars"):
    pass


class E_Rsids(CT_DocRsids, tag="rsids"):
    pass


class E_AttachedSchema(CT_String, tag="attachedSchema"):
    pass


class E_ThemeFontLang(CT_Language, tag="themeFontLang"):
    pass


class E_ClrSchemeMapping(CT_ColorSchemeMapping, tag="clrSchemeMapping"):
    pass


class E_DoNotIncludeSubdocsInStats(CT_OnOff, tag="doNotIncludeSubdocsInStats"):
    pass


class E_DoNotAutoCompressPictures(CT_OnOff, tag="doNotAutoCompressPictures"):
    pass


class E_ForceUpgrade(CT_Empty, tag="forceUpgrade"):
    pass


class E_Captions(CT_Captions, tag="captions"):
    pass


class E_ReadModeInkLockDown(
    CT_ReadingModeInkLockDown, tag="readModeInkLockDown"
):
    pass


class E_SmartTagType(CT_SmartTagType, tag="smartTagType"):
    pass


class E_ShapeDefaults(CT_ShapeDefaults, tag="shapeDefaults"):
    pass


class E_DoNotEmbedSmartTags(CT_OnOff, tag="doNotEmbedSmartTags"):
    pass


class E_DecimalSymbol(CT_String, tag="decimalSymbol"):
    pass


class E_ListSeparator(CT_String, tag="listSeparator"):
    pass


EG_RangeMarkupElements = [
    E_BookmarkStart,
    E_BookmarkEnd,
    E_MoveFromRangeStart,
    E_MoveFromRangeEnd,
    E_MoveToRangeStart,
    E_MoveToRangeEnd,
    E_CommentRangeStart,
    E_CommentRangeEnd,
    E_CustomXmlInsRangeStart,
    E_CustomXmlInsRangeEnd,
    E_CustomXmlDelRangeStart,
    E_CustomXmlDelRangeEnd,
    E_CustomXmlMoveFromRangeStart,
    E_CustomXmlMoveFromRangeEnd,
    E_CustomXmlMoveToRangeStart,
    E_CustomXmlMoveToRangeEnd,
]
EG_MathContent = [E_OMathPara, E_OMath]
EG_RunLevelElts = [
    E_ProofErr,
    E_PermStart,
    E_PermEnd,
    *EG_RangeMarkupElements,
    E_InsTrackChange,
    E_Del,
    E_MoveFromRunTrackChange,
    E_MoveToRunTrackChange,
    *EG_MathContent,
]
EG_ContentBlockContent = [
    E_CustomXmlBlock,
    E_Sdt,
    E_P,
    E_Tbl,
    *EG_RunLevelElts,
]
EG_BlockLevelChunkElts = EG_ContentBlockContent
EG_BlockLevelElts = [*EG_BlockLevelChunkElts, E_AltChunk]
# TODO: end
EG_ContentRunContent = [E_CustomXmlRun]
# TODO: end
EG_PContent = [*EG_ContentRunContent]
EG_RunInnerContent = [
    E_Br,
    E_T,
    E_ContentPart,
    E_DelText,
    E_InstrText,
    E_DelInstrText,
    E_NoBreakHyphen,
    E_SoftHyphen,
    E_DayShort,
    E_MonthShort,
    E_YearShort,
    E_DayLong,
    E_MonthLong,
    E_YearLong,
    E_AnnotationRef,
    E_FootnoteRef,
    E_EndnoteRef,
    E_Separator,
    E_ContinuationSeparator,
    E_Sym,
    E_PgNum,
    E_Cr,
    E_Tab,
    E_Object,
    E_Pict,
    E_FldChar,
    E_Ruby,
    E_FootnoteReference,
    E_EndnoteReference,
    E_CommentReference,
    E_Drawing,
    E_PTab,
    E_LastRenderedPageBreak,
]
EG_ParaRPrTrackChanges = [
    E_InsTrackChange,
    E_DelTrackChange,
    E_MoveFromTrackChange,
    E_MoveToTrackChange,
]
# TODO: end
EG_ContentRowContent = [*EG_RunLevelElts]
# TODO: end
EG_ContentCellContent = [*EG_RunLevelElts]
EG_CellMarkupElements = [E_CellIns, E_CellDel, E_CellMerge]

SdtPrKind = [
    E_Equation,
    E_ComboBox,
    E_Date,
    E_DocPartObj,
    E_DocPartList,
    E_DropDownList,
    E_Picture,
    E_RichText,
    E_Text,
    E_Citation,
    E_Group,
    E_Bibliography,
]

type EG_RangeMarkupElements_T = (
    E_BookmarkStart
    | E_BookmarkEnd
    | E_MoveFromRangeStart
    | E_MoveFromRangeEnd
    | E_MoveToRangeStart
    | E_MoveToRangeEnd
    | E_CommentRangeStart
    | E_CommentRangeEnd
    | E_CustomXmlInsRangeStart
    | E_CustomXmlInsRangeEnd
    | E_CustomXmlDelRangeStart
    | E_CustomXmlDelRangeEnd
    | E_CustomXmlMoveFromRangeStart
    | E_CustomXmlMoveFromRangeEnd
    | E_CustomXmlMoveToRangeStart
    | E_CustomXmlMoveToRangeEnd
)
type EG_MathContent_T = E_OMathPara | E_OMath
type EG_RunLevelElts_T = (
    E_ProofErr
    | E_PermStart
    | E_PermEnd
    | EG_RangeMarkupElements_T
    | E_InsChange
    | E_Del
    | E_MoveFromRunTrackChange
    | E_MoveToRunTrackChange
    | EG_MathContent_T
)
type EG_ContentBlockContent_T = (
    E_CustomXmlBlock | E_Sdt | E_P | E_Tbl | EG_RunLevelElts_T
)
type EG_BlockLevelChunkElts_T = EG_ContentBlockContent_T
type EG_BlockLevelElts_T = EG_BlockLevelChunkElts_T | E_AltChunk
# TODO: end
type EG_ContentRunContent_T = E_CustomXmlRun
# TODO: end
type EG_PContent_T = EG_ContentRunContent_T
type EG_RunInnerContent_T = (
    E_Br
    | E_T
    | E_ContentPart
    | E_DelText
    | E_InstrText
    | E_DelInstrText
    | E_NoBreakHyphen
    | E_SoftHyphen
    | E_DayShort
    | E_MonthShort
    | E_YearShort
    | E_DayLong
    | E_MonthLong
    | E_YearLong
    | E_AnnotationRef
    | E_FootnoteRef
    | E_EndnoteRef
    | E_Separator
    | E_ContinuationSeparator
    | E_Sym
    | E_PgNum
    | E_Cr
    | E_Tab
    | E_Object
    | E_Pict
    | E_FldChar
    | E_Ruby
    | E_FootnoteReference
    | E_EndnoteReference
    | E_CommentReference
    | E_Drawing
    | E_PTab
    | E_LastRenderedPageBreak
)
type EG_ParaRPrTrackChanges_T = (
    E_InsTrackChange
    | E_DelTrackChange
    | E_MoveFromTrackChange
    | E_MoveToTrackChange
)
# TODO: end
type EG_ContentRowContent_T = EG_RunLevelElts_T
# TODO: end
type EG_ContentCellContent_T = EG_RunLevelElts_T
type EG_CellMarkupElements_T = E_CellIns | E_CellDel | E_CellMerge

type SdtPrKind_T = (
    E_Equation
    | E_ComboBox
    | E_Date
    | E_DocPartObj
    | E_DocPartList
    | E_DropDownList
    | E_Picture
    | E_RichText
    | E_Text
    | E_Citation
    | E_Group
    | E_Bibliography
)
