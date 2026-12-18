# mypy: disable-error-code="var-annotated"
from __future__ import annotations

# docxray stuff
from docxray2.ns import NAMESPACE
from docxray2.oxml.parser import Oxml
from docxray2.resources.schemas.schemas import SHARED_BIBLIOGRAPHY_SCHEMAS
from docxray2.xmlchemy import AttrOptional, Nsmap

NSMAP: Nsmap = {"b": NAMESPACE.BIBLIOGRAPHY}


class OxmlNSBibliography(
    Oxml, ns="b", nsmap=NSMAP, schemas=SHARED_BIBLIOGRAPHY_SCHEMAS
):
    pass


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
        return self.one_of_elements(E_NameList, E_Corporate)  # type: ignore[return-value]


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
    SelectedStyle = AttrOptional("SelectedStyle")
    StyleName = AttrOptional("StyleName")
    URI = AttrOptional("URI")

    @property
    def sources(self) -> list[E_Source]:
        return self.many(E_Source)


# -------------------- ELEMENTS --------------------


class E_Sources(CT_Sources, tag="Sources"):
    pass


class E_Person(CT_PersonType, tag="Person"):
    pass


class E_Last(OxmlNSBibliography, tag="Last"):
    pass


class E_First(OxmlNSBibliography, tag="First"):
    pass


class E_Middle(OxmlNSBibliography, tag="Middle"):
    pass


class E_NameList(CT_NameListType, tag="NameList"):
    pass


class E_Corporate(OxmlNSBibliography, tag="Corporate"):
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


class E_AbbreviatedCaseNumber(OxmlNSBibliography, tag="AbbreviatedCaseNumber"):
    pass


class E_AlbumTitle(OxmlNSBibliography, tag="AlbumTitle"):
    pass


class E_Author2(CT_AuthorType, tag="Author"):
    pass


class E_BookTitle(OxmlNSBibliography, tag="BookTitle"):
    pass


class E_Broadcaster(OxmlNSBibliography, tag="Broadcaster"):
    pass


class E_BroadcastTitle(OxmlNSBibliography, tag="BroadcastTitle"):
    pass


class E_CaseNumber(OxmlNSBibliography, tag="CaseNumber"):
    pass


class E_ChapterNumber(OxmlNSBibliography, tag="ChapterNumber"):
    pass


class E_City(OxmlNSBibliography, tag="City"):
    pass


class E_Comments(OxmlNSBibliography, tag="Comments"):
    pass


class E_ConferenceName(OxmlNSBibliography, tag="ConferenceName"):
    pass


class E_CountryRegion(OxmlNSBibliography, tag="CountryRegion"):
    pass


class E_Court(OxmlNSBibliography, tag="Court"):
    pass


class E_Day(OxmlNSBibliography, tag="Day"):
    pass


class E_DayAccessed(OxmlNSBibliography, tag="DayAccessed"):
    pass


class E_Department(OxmlNSBibliography, tag="Department"):
    pass


class E_Distributor(OxmlNSBibliography, tag="Distributor"):
    pass


class E_Edition(OxmlNSBibliography, tag="Edition"):
    pass


class E_Guid(OxmlNSBibliography, tag="Guid"):
    pass


class E_Institution(OxmlNSBibliography, tag="Institution"):
    pass


class E_InternetSiteTitle(OxmlNSBibliography, tag="InternetSiteTitle"):
    pass


class E_Issue(OxmlNSBibliography, tag="Issue"):
    pass


class E_JournalName(OxmlNSBibliography, tag="JournalName"):
    pass


class E_LCID(OxmlNSBibliography, tag="LCID"):
    pass


class E_Medium(OxmlNSBibliography, tag="Medium"):
    pass


class E_Month(OxmlNSBibliography, tag="Month"):
    pass


class E_MonthAccessed(OxmlNSBibliography, tag="MonthAccessed"):
    pass


class E_NumberVolumes(OxmlNSBibliography, tag="NumberVolumes"):
    pass


class E_Pages(OxmlNSBibliography, tag="Pages"):
    pass


class E_PatentNumber(OxmlNSBibliography, tag="PatentNumber"):
    pass


class E_PeriodicalTitle(OxmlNSBibliography, tag="PeriodicalTitle"):
    pass


class E_ProductionCompany(OxmlNSBibliography, tag="ProductionCompany"):
    pass


class E_PublicationTitle(OxmlNSBibliography, tag="PublicationTitle"):
    pass


class E_Publisher(OxmlNSBibliography, tag="Publisher"):
    pass


class E_RecordingNumber(OxmlNSBibliography, tag="RecordingNumber"):
    pass


class E_RefOrder(OxmlNSBibliography, tag="RefOrder"):
    pass


class E_Reporter(OxmlNSBibliography, tag="Reporter"):
    pass


class E_SourceType(OxmlNSBibliography, tag="SourceType"):
    pass


class E_ShortTitle(OxmlNSBibliography, tag="ShortTitle"):
    pass


class E_StandardNumber(OxmlNSBibliography, tag="StandardNumber"):
    pass


class E_StateProvince(OxmlNSBibliography, tag="StateProvince"):
    pass


class E_Station(OxmlNSBibliography, tag="Station"):
    pass


class E_Tag(OxmlNSBibliography, tag="Tag"):
    pass


class E_Theater(OxmlNSBibliography, tag="Theater"):
    pass


class E_ThesisType(OxmlNSBibliography, tag="ThesisType"):
    pass


class E_Title(OxmlNSBibliography, tag="Title"):
    pass


class E_Type(OxmlNSBibliography, tag="Type"):
    pass


class E_URL(OxmlNSBibliography, tag="URL"):
    pass


class E_Version(OxmlNSBibliography, tag="Version"):
    pass


class E_Volume(OxmlNSBibliography, tag="Volume"):
    pass


class E_Year(OxmlNSBibliography, tag="Year"):
    pass


class E_YearAccessed(OxmlNSBibliography, tag="YearAccessed"):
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
