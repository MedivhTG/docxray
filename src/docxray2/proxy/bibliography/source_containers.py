from pydantic import BaseModel, ConfigDict

# docxray stuff
from docxray2.proxy.enums import WD_SOURCE_TYPE


class PersonModel(BaseModel):
    Last: str | None = None
    First: str | None = None
    Middle: str | None = None


class NameListModel(BaseModel):
    Person: list[PersonModel] = []


class _NameTypeModel(BaseModel):
    NameList: NameListModel | None = None


class _NameOrCorporateModel(BaseModel):
    NameList: NameListModel | None = None
    Corporate: str | None = None


class ArtistModel(_NameTypeModel):
    pass


class AuthorModel(_NameOrCorporateModel):
    pass


class BookAuthorModel(_NameTypeModel):
    pass


class CompilerModel(_NameTypeModel):
    pass


class ComposerModel(_NameTypeModel):
    pass


class ConductorModel(_NameTypeModel):
    pass


class CounselModel(_NameTypeModel):
    pass


class DirectorModel(_NameTypeModel):
    pass


class EditorModel(_NameTypeModel):
    pass


class IntervieweeModel(_NameTypeModel):
    pass


class InterviewerModel(_NameTypeModel):
    pass


class InventorModel(_NameTypeModel):
    pass


class PerformerModel(_NameOrCorporateModel):
    pass


class ProducerNameModel(_NameTypeModel):
    pass


class TranslatorModel(_NameTypeModel):
    pass


class WriterModel(_NameTypeModel):
    pass


class _RolesModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class _RArtist(_RolesModel):
    Artist: list[ArtistModel] = []


class _RAuthor(_RolesModel):
    Author: list[AuthorModel] = []


class _RBookAuthor(_RolesModel):
    BookAuthor: list[BookAuthorModel] = []


class _RCompiler(_RolesModel):
    Compiler: list[CompilerModel] = []


class _RComposer(_RolesModel):
    Composer: list[ComposerModel] = []


class _RConductor(_RolesModel):
    Conductor: list[ConductorModel] = []


class _RCounsel(_RolesModel):
    Counsel: list[CounselModel] = []


class _RDirector(_RolesModel):
    Director: list[DirectorModel] = []


class _REditor(_RolesModel):
    Editor: list[EditorModel] = []


class _RInterviewee(_RolesModel):
    Interviewee: list[IntervieweeModel] = []


class _RInterviewer(_RolesModel):
    Interviewer: list[InterviewerModel] = []


class _RInventor(_RolesModel):
    Inventor: list[InventorModel] = []


class _RPerformer(_RolesModel):
    Performer: list[PerformerModel] = []


class _RProducerName(_RolesModel):
    ProducerName: list[ProducerNameModel] = []


class _RTranslator(_RolesModel):
    Translator: list[TranslatorModel] = []


class _RWriter(_RolesModel):
    Writer: list[WriterModel] = []


class AuthorTypeModel(
    _RArtist,
    _RAuthor,
    _RBookAuthor,
    _RCompiler,
    _RComposer,
    _RConductor,
    _RCounsel,
    _RDirector,
    _REditor,
    _RInterviewee,
    _RInterviewer,
    _RInventor,
    _RPerformer,
    _RProducerName,
    _RTranslator,
    _RWriter,
):
    pass


class BookRolesModel(_RAuthor, _REditor, _RTranslator):
    pass


class BookSectionRolesModel(_RAuthor, _RBookAuthor, _REditor, _RTranslator):
    pass


class JournalArticleRolesModel(_RAuthor, _REditor):
    pass


class ArticleInAPeriodicalRolesModel(_RAuthor, _REditor):
    pass


class ConferenceProceedingsRolesModel(_RAuthor, _REditor):
    pass


class ReportRolesModel(_RAuthor):
    pass


class InternetSiteRolesModel(_RAuthor, _REditor, _RProducerName):
    pass


class DocumentFromInternetSiteRolesModel(_RAuthor, _REditor, _RProducerName):
    pass


class ElectronicSourceRolesModel(
    _RAuthor, _REditor, _RProducerName, _RCompiler, _RTranslator
):
    pass


class ArtRolesModel(_RArtist):
    pass


class SoundRecordingRolesModel(
    _RComposer, _RConductor, _RPerformer, _RArtist, _RProducerName
):
    pass


class PerformanceRolesModel(_RWriter, _RPerformer, _RProducerName, _RDirector):
    pass


class FilmRolesModel(_RPerformer, _RProducerName, _RDirector, _RWriter):
    pass


class InterviewRolesModel(
    _RInterviewee, _RInterviewer, _REditor, _RTranslator, _RCompiler
):
    pass


class PatentRolesModel(_RInventor, _REditor, _RTranslator):
    pass


class CaseRolesModel(_RAuthor, _RCounsel):
    pass


class MiscRolesModel(_RAuthor, _REditor, _RTranslator, _RCompiler):
    pass


class _SourceBaseModel(BaseModel):
    model_config = ConfigDict(extra="forbid")

    Comments: str | None = None
    Medium: str | None = None
    YearAccessed: str | None = None
    MonthAccessed: str | None = None
    DayAccessed: str | None = None
    URL: str | None = None
    ShortTitle: str | None = None
    StandardNumber: str | None = None
    DOI: str | None = None


class BookModel(_SourceBaseModel):
    Author: BookRolesModel | None = None
    Title: str | None = None
    Year: str | None = None
    City: str | None = None
    StateProvince: str | None = None
    CountryRegion: str | None = None
    Publisher: str | None = None
    Volume: str | None = None
    NumberVolumes: str | None = None
    Pages: str | None = None
    Edition: str | None = None


class BookSectionModel(_SourceBaseModel):
    Author: BookSectionRolesModel | None = None
    Title: str | None = None
    BookTitle: str | None = None
    Year: str | None = None
    Pages: str | None = None
    City: str | None = None
    StateProvince: str | None = None
    CountryRegion: str | None = None
    Publisher: str | None = None
    Volume: str | None = None
    NumberVolumes: str | None = None
    ChapterNumber: str | None = None
    Edition: str | None = None


class JournalArticleModel(_SourceBaseModel):
    Author: JournalArticleRolesModel | None = None
    Title: str | None = None
    JournalName: str | None = None
    City: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None
    Pages: str | None = None
    Publisher: str | None = None
    Volume: str | None = None
    Issue: str | None = None


class ArticleInAPeriodicalModel(_SourceBaseModel):
    Author: ArticleInAPeriodicalRolesModel | None = None
    Title: str | None = None
    PeriodicalTitle: str | None = None
    City: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None
    Pages: str | None = None
    Publisher: str | None = None
    Edition: str | None = None
    Volume: str | None = None
    Issue: str | None = None


class ConferenceProceedingsModel(_SourceBaseModel):
    Author: ConferenceProceedingsRolesModel | None = None
    Title: str | None = None
    Pages: str | None = None
    Year: str | None = None
    ConferenceName: str | None = None
    City: str | None = None
    Publisher: str | None = None
    Volume: str | None = None


class ReportModel(_SourceBaseModel):
    Author: ReportRolesModel | None = None
    Title: str | None = None
    Year: str | None = None
    Department: str | None = None
    Institution: str | None = None
    Publisher: str | None = None
    City: str | None = None
    Pages: str | None = None
    ThesisType: str | None = None


class _InternetSiteBaseModel(_SourceBaseModel):
    Author: InternetSiteRolesModel | None = None
    Title: str | None = None
    InternetSiteTitle: str | None = None
    ProductionCompany: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None
    Version: str | None = None


class InternetSiteModel(_InternetSiteBaseModel):
    pass


class DocumentFromInternetSiteModel(_InternetSiteBaseModel):
    pass


class ElectronicSourceModel(_SourceBaseModel):
    Author: ElectronicSourceRolesModel | None = None
    Title: str | None = None
    PublicationTitle: str | None = None
    City: str | None = None
    StateProvince: str | None = None
    CountryRegion: str | None = None
    ProductionCompany: str | None = None
    Publisher: str | None = None
    Edition: str | None = None
    Volume: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None


class ArtModel(_SourceBaseModel):
    Author: ArtRolesModel | None = None
    Title: str | None = None
    Institution: str | None = None
    PublicationTitle: str | None = None
    City: str | None = None
    StateProvince: str | None = None
    CountryRegion: str | None = None
    Publisher: str | None = None
    Year: str | None = None
    Pages: str | None = None


class SoundRecordingModel(_SourceBaseModel):
    Author: SoundRecordingRolesModel | None = None
    Title: str | None = None
    AlbumTitle: str | None = None
    ProductionCompany: str | None = None
    Year: str | None = None
    City: str | None = None
    StateProvince: str | None = None
    CountryRegion: str | None = None
    RecordingNumber: str | None = None


class PerformanceModel(_SourceBaseModel):
    Author: PerformanceRolesModel | None = None
    Title: str | None = None
    ProductionCompany: str | None = None
    Theater: str | None = None
    City: str | None = None
    StateProvince: str | None = None
    CountryRegion: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None


class FilmModel(_SourceBaseModel):
    Author: FilmRolesModel | None = None
    Title: str | None = None
    ProductionCompany: str | None = None
    CountryRegion: str | None = None
    Distributor: str | None = None
    Year: str | None = None


class InterviewModel(_SourceBaseModel):
    Author: InterviewRolesModel | None = None
    Title: str | None = None
    BroadcastTitle: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None
    Publisher: str | None = None
    Broadcaster: str | None = None
    Station: str | None = None
    City: str | None = None
    StateProvince: str | None = None
    CountryRegion: str | None = None
    Pages: str | None = None


class PatentModel(_SourceBaseModel):
    Author: PatentRolesModel | None = None
    Title: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None
    CountryRegion: str | None = None
    Type: str | None = None
    PatentNumber: str | None = None


class CaseModel(_SourceBaseModel):
    Author: CaseRolesModel | None = None
    Title: str | None = None
    CaseNumber: str | None = None
    Reporter: str | None = None
    City: str | None = None
    Court: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None
    AbbreviatedCaseNumber: str | None = None


class MiscModel(_SourceBaseModel):
    Author: MiscRolesModel | None = None
    Title: str | None = None
    PublicationTitle: str | None = None
    Year: str | None = None
    Month: str | None = None
    Day: str | None = None
    City: str | None = None
    StateProvince: str | None = None
    CountryRegion: str | None = None
    Publisher: str | None = None
    Pages: str | None = None
    Volume: str | None = None
    Edition: str | None = None
    Issue: str | None = None


type SourceTypeModel = (
    BookModel
    | BookSectionModel
    | JournalArticleModel
    | ArticleInAPeriodicalModel
    | ConferenceProceedingsModel
    | ReportModel
    | InternetSiteModel
    | DocumentFromInternetSiteModel
    | ElectronicSourceModel
    | ArtModel
    | SoundRecordingModel
    | PerformanceModel
    | FilmModel
    | InterviewModel
    | PatentModel
    | CaseModel
    | MiscModel
)

SOURCE_MODELS: dict[type[SourceTypeModel], WD_SOURCE_TYPE] = {
    BookModel: WD_SOURCE_TYPE.BOOK,
    BookSectionModel: WD_SOURCE_TYPE.BOOK_SECTION,
    JournalArticleModel: WD_SOURCE_TYPE.JOURNAL_ARTICLE,
    ArticleInAPeriodicalModel: WD_SOURCE_TYPE.ARTICLE_IN_A_PERIODICAL,
    ConferenceProceedingsModel: WD_SOURCE_TYPE.CONFERENCE_PROCEEDINGS,
    ReportModel: WD_SOURCE_TYPE.REPORT,
    InternetSiteModel: WD_SOURCE_TYPE.INTERNET_SITE,
    DocumentFromInternetSiteModel: WD_SOURCE_TYPE.DOCUMENT_FROM_INTERNET_SITE,
    ElectronicSourceModel: WD_SOURCE_TYPE.ELECTRONIC_SOURCE,
    ArtModel: WD_SOURCE_TYPE.ART,
    SoundRecordingModel: WD_SOURCE_TYPE.SOUND_RECORDING,
    PerformanceModel: WD_SOURCE_TYPE.PERFORMANCE,
    FilmModel: WD_SOURCE_TYPE.FILM,
    InterviewModel: WD_SOURCE_TYPE.INTERVIEW,
    PatentModel: WD_SOURCE_TYPE.PATENT,
    CaseModel: WD_SOURCE_TYPE.CASE,
    MiscModel: WD_SOURCE_TYPE.MISC,
}
MODEL_BY_SOURCE_TYPE: dict[WD_SOURCE_TYPE, type[SourceTypeModel]] = {
    st: model for model, st in SOURCE_MODELS.items()
}
