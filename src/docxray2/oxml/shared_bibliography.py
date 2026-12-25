# mypy: disable-error-code="var-annotated"
from __future__ import annotations

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.oxml.parser import Oxml
from docxray2.resources.schemas.schemas import SHARED_BIBLIOGRAPHY_SCHEMAS
from docxray2.xmlchemy import AttrOpt, Nsmap

NSMAP: Nsmap = {"b": NAMESPACE.BIBLIOGRAPHY}


class OxmlNSBibliography(
    Oxml, ns="b", nsmap=NSMAP, schemas=SHARED_BIBLIOGRAPHY_SCHEMAS
):
    pass


# -------------------- CACHED --------------------

_SHARED_STRING = (NAMESPACE.SHARED_TYPES, "ST_String")

# -------------------- COMPLEX TYPES --------------------


class CT_NameListType(OxmlNSBibliography):
    @property
    def person(self) -> list[E_Person]:
        return self.many(E_Person)


class CT_PersonType(OxmlNSBibliography):
    @property
    def person_types(self) -> list[E_Last | E_First | E_Middle]:
        return self.many(E_Last, E_First, E_Middle)


class CT_NameType(OxmlNSBibliography):
    @property
    def name_list(self) -> E_NameList:
        return self.one(E_NameList)


class CT_NameOrCorporateType(OxmlNSBibliography):
    @property
    def name_or_corporate_type(self) -> E_NameList | E_Corporate:
        return self.one_of(E_NameList, E_Corporate)  # type: ignore[return-value]


class CT_AuthorType(OxmlNSBibliography):
    @property
    def author_type(self) -> list[AuthorType]:
        return self.many(
            E_Artist,
            E_Author,
            E_BookAuthor,
            E_Compiler,
            E_Composer,
            E_Conductor,
            E_Counsel,
            E_Director,
            E_Editor,
            E_Interviewee,
            E_Interviewer,
            E_Inventor,
            E_Performer,
            E_ProducerName,
            E_Translator,
            E_Writer,
        )


class CT_SourceType(OxmlNSBibliography):
    @property
    def source_types(self) -> list[SourceType]:
        return self.many(
            E_AbbreviatedCaseNumber,
            E_AlbumTitle,
            E_Author,
            E_BookTitle,
            E_Broadcaster,
            E_BroadcastTitle,
            E_CaseNumber,
            E_ChapterNumber,
            E_City,
            E_Comments,
            E_ConferenceName,
            E_CountryRegion,
            E_Court,
            E_Day,
            E_DayAccessed,
            E_Department,
            E_Distributor,
            E_Edition,
            E_Guid,
            E_Institution,
            E_InternetSiteTitle,
            E_Issue,
            E_JournalName,
            E_LCID,
            E_Medium,
            E_Month,
            E_MonthAccessed,
            E_NumberVolumes,
            E_Pages,
            E_PatentNumber,
            E_PeriodicalTitle,
            E_ProductionCompany,
            E_PublicationTitle,
            E_Publisher,
            E_RecordingNumber,
            E_RefOrder,
            E_Reporter,
            E_SourceType,
            E_ShortTitle,
            E_StandardNumber,
            E_StateProvince,
            E_Station,
            E_Tag,
            E_Theater,
            E_ThesisType,
            E_Title,
            E_Type,
            E_URL,
            E_Version,
            E_Volume,
            E_Year,
            E_YearAccessed,
        )


class CT_Sources(OxmlNSBibliography):
    SelectedStyle = AttrOpt()
    StyleName = AttrOpt()
    URI = AttrOpt()

    @property
    def sources(self) -> list[E_Source]:
        return self.many(E_Source)


# -------------------- ELEMENTS --------------------


class E_Sources(CT_Sources, tag="Sources"):
    pass


class E_Person(CT_PersonType, tag="Person"):
    pass


class E_Last(OxmlNSBibliography, tag="Last", schema_type=_SHARED_STRING):
    pass


class E_First(OxmlNSBibliography, tag="First", schema_type=_SHARED_STRING):
    pass


class E_Middle(OxmlNSBibliography, tag="Middle", schema_type=_SHARED_STRING):
    pass


class E_NameList(CT_NameListType, tag="NameList"):
    pass


class E_Corporate(
    OxmlNSBibliography, tag="Corporate", schema_type=_SHARED_STRING
):
    pass


class E_Artist(CT_NameType, tag="Artist"):
    pass


class E_Author(CT_NameOrCorporateType, tag="Author"):
    pass


class E_BookAuthor(CT_NameType, tag="BookAuthor"):
    pass


class E_Compiler(CT_NameType, tag="Compiler"):
    pass


class E_Composer(CT_NameType, tag="Composer"):
    pass


class E_Conductor(CT_NameType, tag="Conductor"):
    pass


class E_Counsel(CT_NameType, tag="Counsel"):
    pass


class E_Director(CT_NameType, tag="Director"):
    pass


class E_Editor(CT_NameType, tag="Editor"):
    pass


class E_Interviewee(CT_NameType, tag="Interviewee"):
    pass


class E_Interviewer(CT_NameType, tag="Interviewer"):
    pass


class E_Inventor(CT_NameType, tag="Inventor"):
    pass


class E_Performer(CT_NameOrCorporateType, tag="Performer"):
    pass


class E_ProducerName(CT_NameType, tag="ProducerName"):
    pass


class E_Translator(CT_NameType, tag="Translator"):
    pass


class E_Writer(CT_NameType, tag="Writer"):
    pass


type AuthorType = E_Artist | E_Author | E_BookAuthor | E_Compiler | E_Composer | E_Conductor | E_Counsel | E_Director | E_Editor | E_Interviewee | E_Interviewer | E_Inventor | E_Performer | E_ProducerName | E_Translator | E_Writer


class E_AbbreviatedCaseNumber(
    OxmlNSBibliography, tag="AbbreviatedCaseNumber", schema_type=_SHARED_STRING
):
    pass


class E_AlbumTitle(
    OxmlNSBibliography, tag="AlbumTitle", schema_type=_SHARED_STRING
):
    pass


class E_Author2(CT_AuthorType, tag="Author"):
    pass


class E_BookTitle(
    OxmlNSBibliography, tag="BookTitle", schema_type=_SHARED_STRING
):
    pass


class E_Broadcaster(
    OxmlNSBibliography, tag="Broadcaster", schema_type=_SHARED_STRING
):
    pass


class E_BroadcastTitle(
    OxmlNSBibliography, tag="BroadcastTitle", schema_type=_SHARED_STRING
):
    pass


class E_CaseNumber(
    OxmlNSBibliography, tag="CaseNumber", schema_type=_SHARED_STRING
):
    pass


class E_ChapterNumber(
    OxmlNSBibliography, tag="ChapterNumber", schema_type=_SHARED_STRING
):
    pass


class E_City(OxmlNSBibliography, tag="City", schema_type=_SHARED_STRING):
    pass


class E_Comments(
    OxmlNSBibliography, tag="Comments", schema_type=_SHARED_STRING
):
    pass


class E_ConferenceName(
    OxmlNSBibliography, tag="ConferenceName", schema_type=_SHARED_STRING
):
    pass


class E_CountryRegion(
    OxmlNSBibliography, tag="CountryRegion", schema_type=_SHARED_STRING
):
    pass


class E_Court(OxmlNSBibliography, tag="Court", schema_type=_SHARED_STRING):
    pass


class E_Day(OxmlNSBibliography, tag="Day", schema_type=_SHARED_STRING):
    pass


class E_DayAccessed(
    OxmlNSBibliography, tag="DayAccessed", schema_type=_SHARED_STRING
):
    pass


class E_Department(
    OxmlNSBibliography, tag="Department", schema_type=_SHARED_STRING
):
    pass


class E_Distributor(
    OxmlNSBibliography, tag="Distributor", schema_type=_SHARED_STRING
):
    pass


class E_Edition(OxmlNSBibliography, tag="Edition", schema_type=_SHARED_STRING):
    pass


class E_Guid(OxmlNSBibliography, tag="Guid", schema_type=_SHARED_STRING):
    pass


class E_Institution(
    OxmlNSBibliography, tag="Institution", schema_type=_SHARED_STRING
):
    pass


class E_InternetSiteTitle(
    OxmlNSBibliography, tag="InternetSiteTitle", schema_type=_SHARED_STRING
):
    pass


class E_Issue(OxmlNSBibliography, tag="Issue", schema_type=_SHARED_STRING):
    pass


class E_JournalName(
    OxmlNSBibliography, tag="JournalName", schema_type=_SHARED_STRING
):
    pass


class E_LCID(
    OxmlNSBibliography,
    tag="LCID",
    schema_type=(NAMESPACE.SHARED_TYPES, "ST_Lang"),
):
    pass


class E_Medium(OxmlNSBibliography, tag="Medium", schema_type=_SHARED_STRING):
    pass


class E_Month(OxmlNSBibliography, tag="Month", schema_type=_SHARED_STRING):
    pass


class E_MonthAccessed(
    OxmlNSBibliography, tag="MonthAccessed", schema_type=_SHARED_STRING
):
    pass


class E_NumberVolumes(
    OxmlNSBibliography, tag="NumberVolumes", schema_type=_SHARED_STRING
):
    pass


class E_Pages(OxmlNSBibliography, tag="Pages", schema_type=_SHARED_STRING):
    pass


class E_PatentNumber(
    OxmlNSBibliography, tag="PatentNumber", schema_type=_SHARED_STRING
):
    pass


class E_PeriodicalTitle(
    OxmlNSBibliography, tag="PeriodicalTitle", schema_type=_SHARED_STRING
):
    pass


class E_ProductionCompany(
    OxmlNSBibliography, tag="ProductionCompany", schema_type=_SHARED_STRING
):
    pass


class E_PublicationTitle(
    OxmlNSBibliography, tag="PublicationTitle", schema_type=_SHARED_STRING
):
    pass


class E_Publisher(
    OxmlNSBibliography, tag="Publisher", schema_type=_SHARED_STRING
):
    pass


class E_RecordingNumber(
    OxmlNSBibliography, tag="RecordingNumber", schema_type=_SHARED_STRING
):
    pass


class E_RefOrder(
    OxmlNSBibliography, tag="RefOrder", schema_type=_SHARED_STRING
):
    pass


class E_Reporter(
    OxmlNSBibliography, tag="Reporter", schema_type=_SHARED_STRING
):
    pass


class E_SourceType(
    OxmlNSBibliography,
    tag="SourceType",
    schema_type=(NAMESPACE.SHARED_TYPES, "ST_SourceType"),
):
    pass


class E_ShortTitle(
    OxmlNSBibliography, tag="ShortTitle", schema_type=_SHARED_STRING
):
    pass


class E_StandardNumber(
    OxmlNSBibliography, tag="StandardNumber", schema_type=_SHARED_STRING
):
    pass


class E_StateProvince(
    OxmlNSBibliography, tag="StateProvince", schema_type=_SHARED_STRING
):
    pass


class E_Station(OxmlNSBibliography, tag="Station", schema_type=_SHARED_STRING):
    pass


class E_Tag(OxmlNSBibliography, tag="Tag", schema_type=_SHARED_STRING):
    pass


class E_Theater(OxmlNSBibliography, tag="Theater", schema_type=_SHARED_STRING):
    pass


class E_ThesisType(
    OxmlNSBibliography, tag="ThesisType", schema_type=_SHARED_STRING
):
    pass


class E_Title(OxmlNSBibliography, tag="Title", schema_type=_SHARED_STRING):
    pass


class E_Type(OxmlNSBibliography, tag="Type", schema_type=_SHARED_STRING):
    pass


class E_URL(OxmlNSBibliography, tag="URL", schema_type=_SHARED_STRING):
    pass


class E_Version(OxmlNSBibliography, tag="Version", schema_type=_SHARED_STRING):
    pass


class E_Volume(OxmlNSBibliography, tag="Volume", schema_type=_SHARED_STRING):
    pass


class E_Year(OxmlNSBibliography, tag="Year", schema_type=_SHARED_STRING):
    pass


class E_YearAccessed(
    OxmlNSBibliography, tag="YearAccessed", schema_type=_SHARED_STRING
):
    pass


class E_Source(CT_SourceType, tag="Source"):
    pass


type SourceType = (
    E_AbbreviatedCaseNumber
    | E_AlbumTitle
    | E_Author
    | E_BookTitle
    | E_Broadcaster
    | E_BroadcastTitle
    | E_CaseNumber
    | E_ChapterNumber
    | E_City
    | E_Comments
    | E_ConferenceName
    | E_CountryRegion
    | E_Court
    | E_Day
    | E_DayAccessed
    | E_Department
    | E_Distributor
    | E_Edition
    | E_Guid
    | E_Institution
    | E_InternetSiteTitle
    | E_Issue
    | E_JournalName
    | E_LCID
    | E_Medium
    | E_Month
    | E_MonthAccessed
    | E_NumberVolumes
    | E_Pages
    | E_PatentNumber
    | E_PeriodicalTitle
    | E_ProductionCompany
    | E_PublicationTitle
    | E_Publisher
    | E_RecordingNumber
    | E_RefOrder
    | E_Reporter
    | E_SourceType
    | E_ShortTitle
    | E_StandardNumber
    | E_StateProvince
    | E_Station
    | E_Tag
    | E_Theater
    | E_ThesisType
    | E_Title
    | E_Type
    | E_URL
    | E_Version
    | E_Volume
    | E_Year
    | E_YearAccessed
)
