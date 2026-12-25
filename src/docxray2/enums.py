from enum import StrEnum


class SE_VECTOR_BASE_TYPE(StrEnum):
    VARIANT = "variant"
    I1 = "i1"
    I2 = "i2"
    I4 = "i4"
    I8 = "i8"
    UI1 = "ui1"
    UI2 = "ui2"
    UI4 = "ui4"
    UI8 = "ui8"
    R4 = "r4"
    R8 = "r8"
    LPSTR = "lpstr"
    LPWSTR = "lpwstr"
    BSTR = "bstr"
    DATE = "date"
    FILETIME = "filetime"
    BOOL = "bool"
    CY = "cy"
    ERROR = "error"
    CLSID = "clsid"


class SE_ARRAY_BASE_TYPE(StrEnum):
    VARIANT = "variant"
    I1 = "i1"
    I2 = "i2"
    I4 = "i4"
    INT = "int"
    UI1 = "ui1"
    UI2 = "ui2"
    UI4 = "ui4"
    UINT = "uint"
    R4 = "r4"
    R8 = "r8"
    DECIMAL = "decimal"
    BSTR = "bstr"
    DATE = "date"
    BOOL = "bool"
    CY = "cy"
    ERROR = "error"


class SE_SOURCE_TYPE(StrEnum):
    ARTICLE_IN_A_PERIODICAL = "ArticleInAPeriodical"
    BOOK = "Book"
    BOOK_SECTION = "BookSection"
    JOURNAL_ARTICLE = "JournalArticle"
    CONFERENCE_PROCEEDINGS = "ConferenceProceedings"
    REPORT = "Report"
    SOUND_RECORDING = "SoundRecording"
    PERFORMANCE = "Performance"
    ART = "Art"
    DOCUMENT_FROM_INTERNET_SITE = "DocumentFromInternetSite"
    INTERNET_SITE = "InternetSite"
    FILM = "Film"
    INTERVIEW = "Interview"
    PATENT = "Patent"
    ELECTRONIC_SOURCE = "ElectronicSource"
    CASE = "Case"
    MISC = "Misc"


class SE_CALENDAR_TYPE(StrEnum):
    GREGORIAN = "gregorian"
    GREGORIAN_US = "gregorianUs"
    GREGORIAN_ME_FRENCH = "gregorianMeFrench"
    GREGORIAN_ARABIC = "gregorianArabic"
    HIJRI = "hijri"
    HEBREW = "hebrew"
    TAIWAN = "taiwan"
    JAPAN = "japan"
    THAI = "thai"
    KOREA = "korea"
    SAKA = "saka"
    GREGORIAN_XLIT_ENGLISH = "gregorianXlitEnglish"
    GREGORIAN_XLIT_FRENCH = "gregorianXlitFrench"
    NONE = "none"


class SE_ALG_CLASS(StrEnum):
    HASH = "hash"
    CUSTOM = "custom"


class SE_CRYPT_PROV(StrEnum):
    RSA_AES = "rsaAES"
    RSA_FULL = "rsaFull"
    CUSTOM = "custom"


class SE_ALG_TYPE(StrEnum):
    TYPE_ANY = "typeAny"
    CUSTOM = "custom"


class SE_ON_OFF_1(StrEnum):
    ON = "on"
    OFF = "off"


class SE_TRUE_FALSE(StrEnum):
    T = "t"
    F = "f"
    TRUE = "true"
    FALSE = "false"


class SE_TRUE_FALSE_BLANK(StrEnum):
    T = "t"
    F = "f"
    TRUE = "true"
    FALSE = "false"
    BLANK = ""
    TRUE_CAP = "True"
    FALSE_CAP = "False"


class SE_X_ALIGN(StrEnum):
    LEFT = "left"
    CENTER = "center"
    RIGHT = "right"
    INSIDE = "inside"
    OUTSIDE = "outside"


class SE_Y_ALIGN(StrEnum):
    INLINE = "inline"
    TOP = "top"
    CENTER = "center"
    BOTTOM = "bottom"
    INSIDE = "inside"
    OUTSIDE = "outside"


class SE_CONFORMANCE_CLASS(StrEnum):
    STRICT = "strict"
    TRANSITIONAL = "transitional"


class SE_HIGHLIGHT_COLOR(StrEnum):
    BLACK = "black"
    BLUE = "blue"
    CYAN = "cyan"
    GREEN = "green"
    MAGENTA = "magenta"
    RED = "red"
    YELLOW = "yellow"
    WHITE = "white"
    DARK_BLUE = "darkBlue"
    DARK_CYAN = "darkCyan"
    DARK_GREEN = "darkGreen"
    DARK_MAGENTA = "darkMagenta"
    DARK_RED = "darkRed"
    DARK_YELLOW = "darkYellow"
    DARK_GRAY = "darkGray"
    LIGHT_GRAY = "lightGray"
    NONE = "none"


class SE_HEX_COLOR_AUTO(StrEnum):
    AUTO = "auto"


class SE_THEME_COLOR(StrEnum):
    DARK_1 = "dark1"
    LIGHT_1 = "light1"
    DARK_2 = "dark2"
    LIGHT_2 = "light2"
    ACCENT_1 = "accent1"
    ACCENT_2 = "accent2"
    ACCENT_3 = "accent3"
    ACCENT_4 = "accent4"
    ACCENT_5 = "accent5"
    ACCENT_6 = "accent6"
    HYPERLINK = "hyperlink"
    FOLLOWED_HYPERLINK = "followedHyperlink"
    NONE = "none"
    BACKGROUND_1 = "background1"
    TEXT_1 = "text1"
    BACKGROUND_2 = "background2"
    TEXT_2 = "text2"


class SE_UNDERLINE(StrEnum):
    SINGLE = "single"
    WORDS = "words"
    DOUBLE = "double"
    THICK = "thick"
    DOTTED = "dotted"
    DOTTED_HEAVY = "dottedHeavy"
    DASH = "dash"
    DASHED_HEAVY = "dashedHeavy"
    DASH_LONG = "dashLong"
    DASH_LONG_HEAVY = "dashLongHeavy"
    DOT_DASH = "dotDash"
    DASH_DOT_HEAVY = "dashDotHeavy"
    DOT_DOT_DASH = "dotDotDash"
    DASH_DOT_DOT_HEAVY = "dashDotDotHeavy"
    WAVE = "wave"
    WAVY_HEAVY = "wavyHeavy"
    WAVY_DOUBLE = "wavyDouble"
    NONE = "none"


class SE_TEXT_EFFECT(StrEnum):
    BLINK_BACKGROUND = "blinkBackground"
    LIGHTS = "lights"
    ANTS_BLACK = "antsBlack"
    ANTS_RED = "antsRed"
    SHIMMER = "shimmer"
    SPARKLE = "sparkle"
    NONE = "none"


class SE_BORDER(StrEnum):
    NIL = "nil"
    NONE = "none"
    SINGLE = "single"
    THICK = "thick"
    DOUBLE = "double"
    DOTTED = "dotted"
    DASHED = "dashed"
    DOT_DASH = "dotDash"
    DOT_DOT_DASH = "dotDotDash"
    TRIPLE = "triple"
    THIN_THICK_SMALL_GAP = "thinThickSmallGap"
    THICK_THIN_SMALL_GAP = "thickThinSmallGap"
    THIN_THICK_THIN_SMALL_GAP = "thinThickThinSmallGap"
    THIN_THICK_MEDIUM_GAP = "thinThickMediumGap"
    THICK_THIN_MEDIUM_GAP = "thickThinMediumGap"
    THIN_THICK_THIN_MEDIUM_GAP = "thinThickThinMediumGap"
    THIN_THICK_LARGE_GAP = "thinThickLargeGap"
    THICK_THIN_LARGE_GAP = "thickThinLargeGap"
    THIN_THICK_THIN_LARGE_GAP = "thinThickThinLargeGap"
    WAVE = "wave"
    DOUBLE_WAVE = "doubleWave"
    DASH_SMALL_GAP = "dashSmallGap"
    DASH_DOT_STROKED = "dashDotStroked"
    THREE_D_EMBOS = "threeDEmboss"
    THREE_D_ENGRAVE = "threeDEngrave"
    OUTSET = "outset"
    INSET = "inset"
    APPLES = "apples"
    ARCHED_SCALLOPS = "archedScallops"
    BABY_PACIFIER = "babyPacifier"
    BABY_RATTLE = "babyRattle"
    BALLOONS_3_COLORS = "balloons3Colors"
    BALLOONS_HOT_AIR = "balloonsHotAir"
    BASIC_BLACK_DASHES = "basicBlackDashes"
    BASIC_BLACK_DOTS = "basicBlackDots"
    BASIC_BLACK_SQUARES = "basicBlackSquares"
    BASIC_THIN_LINES = "basicThinLines"
    BASIC_WHITE_DASHES = "basicWhiteDashes"
    BASIC_WHITE_DOTS = "basicWhiteDots"
    BASIC_WHITE_SQUARES = "basicWhiteSquares"
    BASIC_WIDE_INLINE = "basicWideInline"
    BASIC_WIDE_MIDLINE = "basicWideMidline"
    BASIC_WIDE_OUTLINE = "basicWideOutline"
    BATS = "bats"
    BIRDS = "birds"
    BIRDS_FLIGHT = "birdsFlight"
    CABINS = "cabins"
    CAKE_SLICE = "cakeSlice"
    CANDY_CORN = "candyCorn"
    CELTIC_KNOTWORK = "celticKnotwork"
    CERTIFICATE_BANNER = "certificateBanner"
    CHAIN_LINK = "chainLink"
    CHAMPAGNE_BOTTLE = "champagneBottle"
    CHECKED_BAR_BLACK = "checkedBarBlack"
    CHECKED_BAR_COLOR = "checkedBarColor"
    CHECKERED = "checkered"
    CHRISTMAS_TREE = "christmasTree"
    CIRCLES_LINES = "circlesLines"
    CIRCLES_RECTANGLES = "circlesRectangles"
    CLASSICAL_WAVE = "classicalWave"
    CLOCKS = "clocks"
    COMPASS = "compass"
    CONFETTI = "confetti"
    CONFETTI_GRAYS = "confettiGrays"
    CONFETTI_OUTLINE = "confettiOutline"
    CONFETTI_STREAMERS = "confettiStreamers"
    CONFETTI_WHITE = "confettiWhite"
    CORNER_TRIANGLES = "cornerTriangles"
    COUPON_CUTOUT_DASHES = "couponCutoutDashes"
    COUPON_CUTOUT_DOTS = "couponCutoutDots"
    CRAZY_MAZE = "crazyMaze"
    CREATURES_BUTTERFLY = "creaturesButterfly"
    CREATURES_FISH = "creaturesFish"
    CREATURES_INSECTS = "creaturesInsects"
    CREATURES_LADY_BUG = "creaturesLadyBug"
    CROSS_STITCH = "crossStitch"
    CUP = "cup"
    DECO_ARCH = "decoArch"
    DECO_ARCH_COLOR = "decoArchColor"
    DECO_BLOCKS = "decoBlocks"
    DIAMONDS_GRAY = "diamondsGray"
    DOUBLE_D = "doubleD"
    DOUBLE_DIAMONDS = "doubleDiamonds"
    EARTH_1 = "earth1"
    EARTH_2 = "earth2"
    EARTH_3 = "earth3"
    ECLIPSING_SQUARES_1 = "eclipsingSquares1"
    ECLIPSING_SQUARES_2 = "eclipsingSquares2"
    EGGS_BLACK = "eggsBlack"
    FANS = "fans"
    FILM = "film"
    FIRECRACKERS = "firecrackers"
    FLOWERS_BLOCK_PRINT = "flowersBlockPrint"
    FLOWERS_DAISIES = "flowersDaisies"
    FLOWERS_MODERN_1 = "flowersModern1"
    FLOWERS_MODERN_2 = "flowersModern2"
    FLOWERS_PANSY = "flowersPansy"
    FLOWERS_RED_ROSE = "flowersRedRose"
    FLOWERS_ROSES = "flowersRoses"
    FLOWERS_TEACUP = "flowersTeacup"
    FLOWERS_TINY = "flowersTiny"
    GEMS = "gems"
    GINGERBREAD_MAN = "gingerbreadMan"
    GRADIENT = "gradient"
    HANDMADE_1 = "handmade1"
    HANDMADE_2 = "handmade2"
    HEART_BALLOON = "heartBalloon"
    HEART_GRAY = "heartGray"
    HEARTS = "hearts"
    HEEBIE_JEEBIES = "heebieJeebies"
    HOLLY = "holly"
    HOUSE_FUNKY = "houseFunky"
    HYPNOTIC = "hypnotic"
    ICE_CREAM_CONES = "iceCreamCones"
    LIGHT_BULB = "lightBulb"
    LIGHTNING_1 = "lightning1"
    LIGHTNING_2 = "lightning2"
    MAP_PINS = "mapPins"
    MAPLE_LEAF = "mapleLeaf"
    MAPLE_MUFFINS = "mapleMuffins"
    MARQUEE = "marquee"
    MARQUEE_TOOTHED = "marqueeToothed"
    MOONS = "moons"
    MOSAIC = "mosaic"
    MUSIC_NOTES = "musicNotes"
    NORTHWEST = "northwest"
    OVALS = "ovals"
    PACKAGES = "packages"
    PALMS_BLACK = "palmsBlack"
    PALMS_COLOR = "palmsColor"
    PAPER_CLIPS = "paperClips"
    PAPYRUS = "papyrus"
    PARTY_FAVOR = "partyFavor"
    PARTY_GLASS = "partyGlass"
    PENCILS = "pencils"
    PEOPLE = "people"
    PEOPLE_WAVING = "peopleWaving"
    PEOPLE_HATS = "peopleHats"
    POINSETTIAS = "poinsettias"
    POSTAGE_STAMP = "postageStamp"
    PUMPKIN_1 = "pumpkin1"
    PUSH_PIN_NOTE_2 = "pushPinNote2"
    PUSH_PIN_NOTE_1 = "pushPinNote1"
    PYRAMIDS = "pyramids"
    PYRAMIDS_ABOVE = "pyramidsAbove"
    QUADRANTS = "quadrants"
    RINGS = "rings"
    SAFARI = "safari"
    SAWTOOTH = "sawtooth"
    SAWTOOTH_GRAY = "sawtoothGray"
    SCARED_CAT = "scaredCat"
    SEATTLE = "seattle"
    SHADOWED_SQUARES = "shadowedSquares"
    SHARKS_TEETH = "sharksTeeth"
    SHOREBIRD_TRACKS = "shorebirdTracks"
    SKYROCKET = "skyrocket"
    SNOWFLAKE_FANCY = "snowflakeFancy"
    SNOWFLAKES = "snowflakes"
    SOMBRERO = "sombrero"
    SOUTHWEST = "southwest"
    STARS = "stars"
    STARS_TOP = "starsTop"
    STARS_3D = "stars3d"
    STARS_BLACK = "starsBlack"
    STARS_SHADOWED = "starsShadowed"
    SUN = "sun"
    SWIRLIGIG = "swirligig"
    TORN_PAPER = "tornPaper"
    TORN_PAPER_BLACK = "tornPaperBlack"
    TREES = "trees"
    TRIANGLE_PARTY = "triangleParty"
    TRIANGLES = "triangles"
    TRIANGLE_1 = "triangle1"
    TRIANGLE_2 = "triangle2"
    TRIANGLE_CIRCLE_1 = "triangleCircle1"
    TRIANGLE_CIRCLE_2 = "triangleCircle2"
    SHAPES_1 = "shapes1"
    SHAPES_2 = "shapes2"
    TWISTED_LINES_1 = "twistedLines1"
    TWISTED_LINES_2 = "twistedLines2"
    VINE = "vine"
    WAVELINE = "waveline"
    WEAVING_ANGLES = "weavingAngles"
    WEAVING_BRAID = "weavingBraid"
    WEAVING_RIBBON = "weavingRibbon"
    WEAVING_STRIPS = "weavingStrips"
    WHITE_FLOWERS = "whiteFlowers"
    WOODWORK = "woodwork"
    X_ILLUSIONS = "xIllusions"
    ZANY_TRIANGLES = "zanyTriangles"
    ZIG_ZAG = "zigZag"
    ZIG_ZAG_STITCH = "zigZagStitch"
    CUSTOM = "custom"


class SE_SHD(StrEnum):
    NIL = "nil"
    CLEAR = "clear"
    SOLID = "solid"
    HORZ_STRIPE = "horzStripe"
    VERT_STRIPE = "vertStripe"
    REVERSE_DIAG_STRIPE = "reverseDiagStripe"
    DIAG_STRIPE = "diagStripe"
    HORZ_CROSS = "horzCross"
    DIAG_CROSS = "diagCross"
    THIN_HORZ_STRIPE = "thinHorzStripe"
    THIN_VERT_STRIPE = "thinVertStripe"
    THIN_REVERSE_DIAG_STRIPE = "thinReverseDiagStripe"
    THIN_DIAG_STRIPE = "thinDiagStripe"
    THIN_HORZ_CROSS = "thinHorzCross"
    THIN_DIAG_CROSS = "thinDiagCross"
    PCT_5 = "pct5"
    PCT_10 = "pct10"
    PCT_12 = "pct12"
    PCT_15 = "pct15"
    PCT_20 = "pct20"
    PCT_25 = "pct25"
    PCT_30 = "pct30"
    PCT_35 = "pct35"
    PCT_37 = "pct37"
    PCT_40 = "pct40"
    PCT_45 = "pct45"
    PCT_50 = "pct50"
    PCT_55 = "pct55"
    PCT_60 = "pct60"
    PCT_62 = "pct62"
    PCT_65 = "pct65"
    PCT_70 = "pct70"
    PCT_75 = "pct75"
    PCT_80 = "pct80"
    PCT_85 = "pct85"
    PCT_87 = "pct87"
    PCT_90 = "pct90"
    PCT_95 = "pct95"


class SE_VERTICAL_ALIGN_RUN(StrEnum):
    BASELINE = "baseline"
    SUPERSCRIPT = "superscript"
    SUBSCRIPT = "subscript"


class SE_EM(StrEnum):
    NONE = "none"
    DOT = "dot"
    COMMA = "comma"
    CIRCLE = "circle"
    UNDER_DOT = "underDot"


class SE_COMBINE_BRACKETS(StrEnum):
    NONE = "none"
    ROUND = "round"
    SQUARE = "square"
    ANGLE = "angle"
    CURLY = "curly"


class SE_HEIGHT_RULE(StrEnum):
    AUTO = "auto"
    EXACT = "exact"
    AT_LEAST = "atLeast"


class SE_WRAP(StrEnum):
    AUTO = "auto"
    NOT_BESIDE = "notBeside"
    AROUND = "around"
    TIGHT = "tight"
    THROUGH = "through"
    NONE = "none"


class SE_V_ANCHOR(StrEnum):
    TEXT = "text"
    MARGIN = "margin"
    PAGE = "page"


class SE_H_ANCHOR(StrEnum):
    TEXT = "text"
    MARGIN = "margin"
    PAGE = "page"


class SE_DROP_CAP(StrEnum):
    NONE = "none"
    DROP = "drop"
    MARGIN = "margin"


class SE_TAB_JC(StrEnum):
    CLEAR = "clear"
    START = "start"
    CENTER = "center"
    END = "end"
    DECIMAL = "decimal"
    BAR = "bar"
    NUM = "num"
    LEFT = "left"
    RIGHT = "right"


class SE_TAB_TLC(StrEnum):
    NONE = "none"
    DOT = "dot"
    HYPHEN = "hyphen"
    UNDERSCORE = "underscore"
    HEAVY = "heavy"
    MIDDLE_DOT = "middleDot"


class SE_LINE_SPACING_RULE(StrEnum):
    AUTO = "auto"
    EXACT = "exact"
    AT_LEAST = "atLeast"


class SE_JC(StrEnum):
    START = "start"
    CENTER = "center"
    END = "end"
    BOTH = "both"
    MEDIUM_KASHIDA = "mediumKashida"
    DISTRIBUTE = "distribute"
    NUM_TAB = "numTab"
    HIGH_KASHIDA = "highKashida"
    LOW_KASHIDA = "lowKashida"
    THAI_DISTRIBUTE = "thaiDistribute"
    LEFT = "left"
    RIGHT = "right"


class SE_JC_TABLE(StrEnum):
    CENTER = "center"
    END = "end"
    LEFT = "left"
    RIGHT = "right"
    START = "start"


class SE_VIEW(StrEnum):
    NONE = "none"
    PRINT = "print"
    OUTLINE = "outline"
    MASTER_PAGES = "masterPages"
    NORMAL = "normal"
    WEB = "web"


class SE_ZOOM(StrEnum):
    NONE = "none"
    FULL_PAGE = "fullPage"
    BEST_FIT = "bestFit"
    TEXT_FIT = "textFit"


class SE_PROOF(StrEnum):
    CLEAN = "clean"
    DIRTY = "dirty"


class SE_DOC_PROTECT(StrEnum):
    NONE = "none"
    READ_ONLY = "readOnly"
    COMMENTS = "comments"
    TRACKED_CHANGES = "trackedChanges"
    FORMS = "forms"


class SE_MAIL_MERGE_DOC_TYPE(StrEnum):
    CATALOG = "catalog"
    ENVELOPES = "envelopes"
    MAILING_LABELS = "mailingLabels"
    FORM_LETTERS = "formLetters"
    EMAIL = "email"
    FAX = "fax"


class SE_MAIL_MERGE_DEST(StrEnum):
    NEW_DOCUMENT = "newDocument"
    PRINTER = "printer"
    EMAIL = "email"
    FAX = "fax"


class SE_MAIL_MERGE_ODSO_FMD_FIELD_TYPE(StrEnum):
    NULL = "null"
    DB_COLUMN = "dbColumn"


class SE_TEXT_DIRECTION(StrEnum):
    TB = "tb"
    RL = "rl"
    LR = "lr"
    TB_V = "tbV"
    RL_V = "rlV"
    LR_V = "lrV"
    BT_LR = "btLr"
    LR_TB = "lrTb"
    LR_TB_V = "lrTbV"
    TB_LR_V = "tbLrV"
    TB_RL = "tbRl"
    TB_RL_V = "tbRlV"


class SE_TEXT_ALIGNMENT(StrEnum):
    TOP = "top"
    CENTER = "center"
    BASELINE = "baseline"
    BOTTOM = "bottom"
    AUTO = "auto"


class SE_DISPLACED_BY_CUSTOM_XML(StrEnum):
    NEXT = "next"
    PREV = "prev"


class SE_ANNOTATION_V_MERGE(StrEnum):
    CONT = "cont"
    REST = "rest"


class SE_PROOF_ERR(StrEnum):
    SPELL_START = "spellStart"
    SPELL_END = "spellEnd"
    GRAM_START = "gramStart"
    GRAM_END = "gramEnd"


class SE_ED_GRP(StrEnum):
    NONE = "none"
    EVERYONE = "everyone"
    ADMINISTRATORS = "administrators"
    CONTRIBUTORS = "contributors"
    EDITORS = "editors"
    OWNERS = "owners"
    CURRENT = "current"


class SE_TEXTBOX_TIGHT_WRAP(StrEnum):
    NONE = "none"
    ALL_LINES = "allLines"
    FIRST_AND_LAST_LINE = "firstAndLastLine"
    FIRST_LINE_ONLY = "firstLineOnly"
    LAST_LINE_ONLY = "lastLineOnly"


class SE_OBJECT_DRAW_ASPECT(StrEnum):
    CONTENT = "content"
    ICON = "icon"


class SE_OBJECT_UPDATE_MODE(StrEnum):
    ALWAYS = "always"
    ON_CALL = "onCall"


class SE_FLD_CHAR_TYPE(StrEnum):
    BEGIN = "begin"
    SEPARATE = "separate"
    END = "end"


class SE_INFO_TEXT_TYPE(StrEnum):
    TEXT = "text"
    AUTO_TEXT = "autoText"


class SE_FF_TEXT_TYPE(StrEnum):
    REGULAR = "regular"
    NUMBER = "number"
    DATE = "date"
    CURRENT_TIME = "currentTime"
    CURRENT_DATE = "currentDate"
    CALCULATED = "calculated"


class SE_SECTION_MARK(StrEnum):
    NEXT_PAGE = "nextPage"
    NEXT_COLUMN = "nextColumn"
    CONTINUOUS = "continuous"
    EVEN_PAGE = "evenPage"
    ODD_PAGE = "oddPage"


class SE_NUMBER_FORMAT(StrEnum):
    DECIMAL = "decimal"
    UPPER_ROMAN = "upperRoman"
    LOWER_ROMAN = "lowerRoman"
    UPPER_LETTER = "upperLetter"
    LOWER_LETTER = "lowerLetter"
    ORDINAL = "ordinal"
    CARDINAL_TEXT = "cardinalText"
    ORDINAL_TEXT = "ordinalText"
    HEX = "hex"
    CHICAGO = "chicago"
    IDEOGRAPH_DIGITAL = "ideographDigital"
    JAPANESE_COUNTING = "japaneseCounting"
    AIUEO = "aiueo"
    IROHA = "iroha"
    DECIMAL_FULL_WIDTH = "decimalFullWidth"
    DECIMAL_HALF_WIDTH = "decimalHalfWidth"
    JAPANESE_LEGAL = "japaneseLegal"
    JAPANESE_DIGITAL_TEN_THOUSAND = "japaneseDigitalTenThousand"
    DECIMAL_ENCLOSED_CIRCLE = "decimalEnclosedCircle"
    DECIMAL_FULL_WIDTH2 = "decimalFullWidth2"
    AIUEO_FULL_WIDTH = "aiueoFullWidth"
    IROHA_FULL_WIDTH = "irohaFullWidth"
    DECIMAL_ZERO = "decimalZero"
    BULLET = "bullet"
    GANADA = "ganada"
    CHOSUNG = "chosung"
    DECIMAL_ENCLOSED_FULLSTOP = "decimalEnclosedFullstop"
    DECIMAL_ENCLOSED_PAREN = "decimalEnclosedParen"
    DECIMAL_ENCLOSED_CIRCLE_CHINESE = "decimalEnclosedCircleChinese"
    IDEOGRAPH_ENCLOSED_CIRCLE = "ideographEnclosedCircle"
    IDEOGRAPH_TRADITIONAL = "ideographTraditional"
    IDEOGRAPH_ZODIAC = "ideographZodiac"
    IDEOGRAPH_ZODIAC_TRADITIONAL = "ideographZodiacTraditional"
    TAIWANESE_COUNTING = "taiwaneseCounting"
    IDEOGRAPH_LEGAL_TRADITIONAL = "ideographLegalTraditional"
    TAIWANESE_COUNTING_THOUSAND = "taiwaneseCountingThousand"
    TAIWANESE_DIGITAL = "taiwaneseDigital"
    CHINESE_COUNTING = "chineseCounting"
    CHINESE_LEGAL_SIMPLIFIED = "chineseLegalSimplified"
    CHINESE_COUNTING_THOUSAND = "chineseCountingThousand"
    KOREAN_DIGITAL = "koreanDigital"
    KOREAN_COUNTING = "koreanCounting"
    KOREAN_LEGAL = "koreanLegal"
    KOREAN_DIGITAL2 = "koreanDigital2"
    VIETNAMESE_COUNTING = "vietnameseCounting"
    RUSSIAN_LOWER = "russianLower"
    RUSSIAN_UPPER = "russianUpper"
    NONE = "none"
    NUMBER_IN_DASH = "numberInDash"
    HEBREW1 = "hebrew1"
    HEBREW2 = "hebrew2"
    ARABIC_ALPHA = "arabicAlpha"
    ARABIC_ABJAD = "arabicAbjad"
    HINDI_VOWELS = "hindiVowels"
    HINDI_CONSONANTS = "hindiConsonants"
    HINDI_NUMBERS = "hindiNumbers"
    HINDI_COUNTING = "hindiCounting"
    THAI_LETTERS = "thaiLetters"
    THAI_NUMBERS = "thaiNumbers"
    THAI_COUNTING = "thaiCounting"
    BAHT_TEXT = "bahtText"
    DOLLAR_TEXT = "dollarText"
    CUSTOM = "custom"


class SE_PAGE_ORIENTATION(StrEnum):
    PORTRAIT = "portrait"
    LANDSCAPE = "landscape"


class SE_PAGE_BORDER_Z_ORDER(StrEnum):
    FRONT = "front"
    BACK = "back"


class SE_PAGE_BORDER_DISPLAY(StrEnum):
    ALL_PAGES = "allPages"
    FIRST_PAGE = "firstPage"
    NOT_FIRST_PAGE = "notFirstPage"


class SE_PAGE_BORDER_OFFSET(StrEnum):
    PAGE = "page"
    TEXT = "text"


class SE_CHAPTER_SEP(StrEnum):
    HYPHEN = "hyphen"
    PERIOD = "period"
    COLON = "colon"
    EM_DASH = "emDash"
    EN_DASH = "enDash"


class SE_LINE_NUMBER_RESTART(StrEnum):
    NEW_PAGE = "newPage"
    NEW_SECTION = "newSection"
    CONTINUOUS = "continuous"


class SE_VERTICAL_JC(StrEnum):
    TOP = "top"
    CENTER = "center"
    BOTH = "both"
    BOTTOM = "bottom"


class SE_DOC_GRID(StrEnum):
    DEFAULT = "default"
    LINES = "lines"
    LINES_AND_CHARS = "linesAndChars"
    SNAP_TO_CHARS = "snapToChars"


class SE_HDR_FTR(StrEnum):
    EVEN = "even"
    DEFAULT = "default"
    FIRST = "first"


class SE_FTN_EDN(StrEnum):
    NORMAL = "normal"
    SEPARATOR = "separator"
    CONTINUATION_SEPARATOR = "continuationSeparator"
    CONTINUATION_NOTICE = "continuationNotice"


class SE_BR_TYPE(StrEnum):
    PAGE = "page"
    COLUMN = "column"
    TEXT_WRAPPING = "textWrapping"


class SE_BR_CLEAR(StrEnum):
    NONE = "none"
    LEFT = "left"
    RIGHT = "right"
    ALL = "all"


class SE_PTAB_ALIGNMENT(StrEnum):
    LEFT = "left"
    CENTER = "center"
    RIGHT = "right"


class SE_PTAB_RELATIVE_TO(StrEnum):
    MARGIN = "margin"
    INDENT = "indent"


class SE_PTAB_LEADER(StrEnum):
    NONE = "none"
    DOT = "dot"
    HYPHEN = "hyphen"
    UNDERSCORE = "underscore"
    MIDDLE_DOT = "middleDot"


class SE_HINT(StrEnum):
    DEFAULT = "default"
    EAST_ASIA = "eastAsia"


class SE_THEME(StrEnum):
    MAJOR_EAST_ASIA = "majorEastAsia"
    MAJOR_BIDI = "majorBidi"
    MAJOR_ASCII = "majorAscii"
    MAJOR_HANSI = "majorHAnsi"
    MINOR_EAST_ASIA = "minorEastAsia"
    MINOR_BIDI = "minorBidi"
    MINOR_ASCII = "minorAscii"
    MINOR_HANSI = "minorHAnsi"


class SE_RUBY_ALIGN(StrEnum):
    CENTER = "center"
    DISTRIBUTE_LETTER = "distributeLetter"
    DISTRIBUTE_SPACE = "distributeSpace"
    LEFT = "left"
    RIGHT = "right"
    RIGHT_VERTICAL = "rightVertical"


class SE_LOCK(StrEnum):
    SDT_LOCKED = "sdtLocked"
    CONTENT_LOCKED = "contentLocked"
    UNLOCKED = "unlocked"
    SDT_CONTENT_LOCKED = "sdtContentLocked"


class SE_SDT_DATE_MAPPING_TYPE(StrEnum):
    TEXT = "text"
    DATE = "date"
    DATE_TIME = "dateTime"


class SE_DIRECTION(StrEnum):
    LTR = "ltr"
    RTL = "rtl"


class SE_TBL_WIDTH(StrEnum):
    NIL = "nil"
    PCT = "pct"
    DXA = "dxa"
    AUTO = "auto"


class SE_MERGE(StrEnum):
    CONTINUE = "continue"
    RESTART = "restart"


class SE_TBL_LAYOUT_TYPE(StrEnum):
    FIXED = "fixed"
    AUTOFIT = "autofit"


class SE_TBL_OVERLAP(StrEnum):
    NEVER = "never"
    OVERLAP = "overlap"


class SE_FTN_POS(StrEnum):
    PAGE_BOTTOM = "pageBottom"
    BENEATH_TEXT = "beneathText"
    SECT_END = "sectEnd"
    DOC_END = "docEnd"


class SE_EDN_POS(StrEnum):
    SECT_END = "sectEnd"
    DOC_END = "docEnd"


class SE_RESTART_NUMBER(StrEnum):
    CONTINUOUS = "continuous"
    EACH_SECT = "eachSect"
    EACH_PAGE = "eachPage"


class SE_MAIL_MERGE_SOURCE_TYPE(StrEnum):
    DATABASE = "database"
    ADDRESS_BOOK = "addressBook"
    DOCUMENT1 = "document1"
    DOCUMENT2 = "document2"
    TEXT = "text"
    EMAIL = "email"
    NATIVE = "native"
    LEGACY = "legacy"
    MASTER = "master"


class SE_TARGET_SCREEN_SZ(StrEnum):
    SZ_544_376 = "544x376"
    SZ_640_480 = "640x480"
    SZ_720_512 = "720x512"
    SZ_800_600 = "800x600"
    SZ_1024_768 = "1024x768"
    SZ_1152_882 = "1152x882"
    SZ_1152_900 = "1152x900"
    SZ_1280_1024 = "1280x1024"
    SZ_1600_1200 = "1600x1200"
    SZ_1800_1440 = "1800x1440"
    SZ_1920_1200 = "1920x1200"


class SE_CHARACTER_SPACING(StrEnum):
    DO_NOT_COMPRESS = "doNotCompress"
    COMPRESS_PUNCTUATION = "compressPunctuation"
    COMPRESS_PUNCTUATION_AND_JAPANESE_KANA = (
        "compressPunctuationAndJapaneseKana"
    )


class SE_WML_COLOR_SCHEME_INDEX(StrEnum):
    DARK1 = "dark1"
    LIGHT1 = "light1"
    DARK2 = "dark2"
    LIGHT2 = "light2"
    ACCENT1 = "accent1"
    ACCENT2 = "accent2"
    ACCENT3 = "accent3"
    ACCENT4 = "accent4"
    ACCENT5 = "accent5"
    ACCENT6 = "accent6"
    HYPERLINK = "hyperlink"
    FOLLOWED_HYPERLINK = "followedHyperlink"
