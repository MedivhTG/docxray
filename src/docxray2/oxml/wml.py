from __future__ import annotations

from datetime import datetime

# docxray stuff
import docxray2.enums as E
from docxray2.ns import NAMESPACE
from docxray2.resources.schemas.schemas import WML_SCHEMAS
from docxray2.serializers import (
    UnionSerializer,
    xs_base64_binary,
    xs_datetime,
    xs_hex_binary,
)
from docxray2.xmlchemy import AttrOpt, AttrReq, Nsmap

from .parser import Oxml
from .shared_math import (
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
}


class OxmlNSWml(Oxml, ns="w", nsmap=NSMAP, schemas=WML_SCHEMAS):
    pass


# -------------------- CACHED --------------------

ST_HexColor_SER = UnionSerializer(E.SE_HEX_COLOR_AUTO, xs_hex_binary)

# -------------------- COMPLEX TYPES --------------------


class CT_Empty(OxmlNSWml):
    pass


class CT_OnOff(OxmlNSWml):
    val = AttrOpt[bool | E.SE_ON_OFF_1]()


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
    shadow = AttrOpt[bool | E.SE_ON_OFF_1]()
    frame = AttrOpt[bool | E.SE_ON_OFF_1]()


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
    combine = AttrOpt[bool | E.SE_ON_OFF_1]()
    combineBrackets = AttrOpt[E.SE_COMBINE_BRACKETS]()
    vert = AttrOpt[bool | E.SE_ON_OFF_1]()
    vertCompress = AttrOpt[bool | E.SE_ON_OFF_1]()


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
    anchorLock = AttrOpt[bool | E.SE_ON_OFF_1]()


class CT_TabStop(OxmlNSWml):
    val = AttrReq[E.SE_TAB_JC]()
    leader = AttrOpt[E.SE_TAB_TLC]()
    pos = AttrOpt[int | str]()


class CT_Spacing(OxmlNSWml):
    before = AttrOpt[int | str](default="0")
    beforeLines = AttrOpt[int](default="0")
    beforeAutospacing = AttrOpt[bool | E.SE_ON_OFF_1](default="off")
    after = AttrOpt[int | str](default="0")
    afterLines = AttrOpt[int](default="0")
    afterAutospacing = AttrOpt[bool | E.SE_ON_OFF_1](default="off")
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
    nlCheck = AttrOpt[bool | E.SE_ON_OFF_1](default="off")
    checkStyle = AttrReq[bool | E.SE_ON_OFF_1]()
    appName = AttrReq()


class CT_Proof(OxmlNSWml):
    spelling = AttrOpt[E.SE_PROOF]()
    grammar = AttrOpt[E.SE_PROOF]()


class CT_DocType(OxmlNSWml):
    val = AttrReq()


class CT_DocProtect(OxmlNSWml):
    edit = AttrOpt[E.SE_DOC_PROTECT]()
    formatting = AttrOpt[bool | E.SE_ON_OFF_1]()
    enforcement = AttrOpt[bool | E.SE_ON_OFF_1]()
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
    markup = AttrOpt[bool | E.SE_ON_OFF_1]()
    comments = AttrOpt[bool | E.SE_ON_OFF_1]()
    insDel = AttrOpt[bool | E.SE_ON_OFF_1]()
    formatting = AttrOpt[bool | E.SE_ON_OFF_1]()
    inkAnnotations = AttrOpt[bool | E.SE_ON_OFF_1]()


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
        return self.many(*EG_BlockLevelElts)  # type: ignore[arg-type]


class CT_TrackChangeNumbering(CT_TrackChange):
    original = AttrOpt()


class CT_TblPrExChange(CT_TrackChange):
    @property
    def tbl_pr_ex(self) -> E_TblPrExChange:
        return self.one(E_TblPrExChange)


class CT_TcPrChange(CT_TrackChange):
    @property
    def tc_pr(self) -> E_TcPrChange:
        return self.one(E_TcPrChange)


class CT_TrPrChange2(CT_TrackChange):
    @property
    def tr_pr(self) -> E_TrPrChange:
        return self.one(E_TrPrChange)


class CT_TblGridChange(CT_Markup):
    @property
    def tbl_grid(self) -> E_TblGridChange:
        return self.one(E_TblGridChange)


class CT_TblPrChange(CT_TrackChange):
    @property
    def tbl_pr(self) -> E_TBlPrChange:
        return self.one(E_TBlPrChange)


class CT_SectPrChange(CT_TrackChange):
    @property
    def sect_pr(self) -> E_SectPrChange:
        return self.one(E_SectPrChange)


class CT_PPrChange(CT_TrackChange):
    @property
    def p_pr(self) -> E_PPrChange:
        return self.one(E_PPrChange)


class CT_RPrChange(CT_TrackChange):
    @property
    def r_pr(self) -> E_RPrChange:
        return self.one(E_RPrChange)


class CT_ParaRPrChange(CT_TrackChange):
    @property
    def r_pr(self) -> E_ParaRPrChange:
        return self.one(E_ParaRPrChange)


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
    def num_id(self) -> E_NumId | None:
        return self.one_or_none(E_NumId)

    @property
    def numbering_change(self) -> E_NumberingChange | None:
        return self.one_or_none(E_NumberingChange)

    @property
    def ins(self) -> E_Ins | None:
        return self.one_or_none(E_Ins)


class CT_PBdr(OxmlNSWml):
    @property
    def top(self) -> E_Top | None:
        return self.one_or_none(E_Top)

    @property
    def left(self) -> E_Left | None:
        return self.one_or_none(E_Left)

    @property
    def bottom(self) -> E_Bottom | None:
        return self.one_or_none(E_Bottom)

    @property
    def right(self) -> E_Right | None:
        return self.one_or_none(E_Right)

    @property
    def between(self) -> E_Between | None:
        return self.one_or_none(E_Between)

    @property
    def bar(self) -> E_Bar | None:
        return self.one_or_none(E_Bar)


class CT_Tabs(OxmlNSWml):
    @property
    def tabs(self) -> list[E_Tab]:
        return self.many(E_Tab)


class CT_TextboxTightWrap(OxmlNSWml):
    val = AttrReq[E.SE_TEXTBOX_TIGHT_WRAP]()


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


# TODO: end
class CT_CustomXmlBlock(OxmlNSWml):
    pass


# TODO: end
class CT_SdtBlock(OxmlNSWml):
    pass


# TODO: end
class CT_P(OxmlNSWml):
    pass


# TODO: end
class CT_Tbl(OxmlNSWml):
    pass


# TODO: end
class CT_AltChunk(OxmlNSWml):
    pass


# TODO: end
class CT_TblPrExBase(OxmlNSWml):
    pass


# TODO: end
class CT_TcPrInner(OxmlNSWml):
    pass


# TODO: end
class CT_TrPrBase(OxmlNSWml):
    pass


# TODO: end
class CT_TblGridBase(OxmlNSWml):
    pass


# TODO: end
class CT_TblPrBase(OxmlNSWml):
    pass


# TODO: end
class CT_SectPrBase(OxmlNSWml):
    pass


# TODO: end
class CT_PPrBase(OxmlNSWml):
    pass


# TODO: end
class CT_RPrOriginal(OxmlNSWml):
    pass


# TODO: end
class CT_ParaRPrOriginal(OxmlNSWml):
    pass


# TODO: end
class CT_CustomXmlRun(OxmlNSWml):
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


class E_MoveFrom(CT_RunTrackChange, tag="moveFrom"):
    pass


class E_MoveTo(CT_RunTrackChange, tag="moveTo"):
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


class E_TblPrExChange(CT_TblPrExBase, tag="tblPrEx"):
    pass


class E_TcPrChange(CT_TcPrInner, tag="tcPr"):
    pass


class E_TrPrChange(CT_TrPrBase, tag="trPr"):
    pass


class E_TblGridChange(CT_TblGridBase, tag="tblGrid"):
    pass


class E_TBlPrChange(CT_TblPrBase, tag="tblPr"):
    pass


class E_SectPrChange(CT_SectPrBase, tag="sectPr"):
    pass


class E_PPrChange(CT_PPrBase, tag="pPr"):
    pass


class E_RPrChange(CT_RPrOriginal, tag="rPr"):
    pass


class E_ParaRPrChange(CT_ParaRPrOriginal, tag="rPr"):
    pass


class E_CustomXmlRun(CT_CustomXmlRun, tag="customXml"):
    pass


class E_Ilvl(CT_DecimalNumber, tag="ilvl"):
    pass


class E_NumId(CT_DecimalNumber, tag="numId"):
    pass


class E_NumberingChange(CT_TrackChangeNumbering, tag="numberingChange"):
    pass


class E_Ins(CT_TrackChange, tag="ins"):
    pass


class E_Top(CT_Border, tag="top"):
    pass


class E_Left(CT_Border, tag="left"):
    pass


class E_Bottom(CT_Border, tag="bottom"):
    pass


class E_Right(CT_Border, tag="right"):
    pass


class E_Between(CT_Border, tag="between"):
    pass


class E_Bar(CT_Border, tag="bar"):
    pass


class E_Tab(CT_TabStop, tag="tab"):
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
    E_Ins,
    E_Del,
    E_MoveFrom,
    E_MoveTo,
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

type EG_RangeMarkupElements_T = E_BookmarkStart | E_BookmarkEnd | E_MoveFromRangeStart | E_MoveFromRangeEnd | E_MoveToRangeStart | E_MoveToRangeEnd | E_CommentRangeStart | E_CommentRangeEnd | E_CustomXmlInsRangeStart | E_CustomXmlInsRangeEnd | E_CustomXmlDelRangeStart | E_CustomXmlDelRangeEnd | E_CustomXmlMoveFromRangeStart | E_CustomXmlMoveFromRangeEnd | E_CustomXmlMoveToRangeStart | E_CustomXmlMoveToRangeEnd
type EG_MathContent_T = E_OMathPara | E_OMath
type EG_RunLevelElts_T = E_ProofErr | E_PermStart | E_PermEnd | EG_RangeMarkupElements_T | E_InsChange | E_Del | E_MoveFrom | E_MoveTo | EG_MathContent_T
type EG_ContentBlockContent_T = E_CustomXmlBlock | E_Sdt | E_P | E_Tbl | EG_RunLevelElts_T
type EG_BlockLevelChunkElts_T = EG_ContentBlockContent_T
type EG_BlockLevelElts_T = EG_BlockLevelChunkElts_T | E_AltChunk
# TODO: end
type EG_ContentRunContent_T = E_CustomXmlRun
