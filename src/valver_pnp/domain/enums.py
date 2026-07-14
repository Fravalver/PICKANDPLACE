from enum import IntEnum, StrEnum


class RecognitionMode(IntEnum):
    NONE = 0
    CAMERA = 1
    VACUUM = 2
    CAMERA_AND_VACUUM = 3
    BIG_IC_CAMERA = 4


class NozzleStatus(StrEnum):
    VALIDATED = "VALIDATED"
    PROVISIONAL = "PROVISIONAL"
    REQUIRES_TEST = "REQUIRES_TEST"
    CUSTOM_REQUIRED = "CUSTOM_REQUIRED"


class Polarity(StrEnum):
    NOT_APPLICABLE = "NOT_APPLICABLE"
    ANODE_CATHODE = "ANODE_CATHODE"
    PIN_1 = "PIN_1"
    CUSTOM = "CUSTOM"


class Side(StrEnum):
    TOP = "TOP"
    BOTTOM = "BOTTOM"


class SourceFormat(StrEnum):
    AI = "AI"
    PDF = "PDF"
    SVG = "SVG"
    IMAGE = "IMAGE"


class ComponentType(StrEnum):
    LED_TOP_VIEW = "LED_TOP_VIEW"
    LED_SIDE_VIEW = "LED_SIDE_VIEW"
    RESISTOR = "RESISTOR"
    CAPACITOR = "CAPACITOR"
    DIODE = "DIODE"
    IC = "IC"
    CONNECTOR = "CONNECTOR"
    TEST_POINT = "TEST_POINT"
    CUSTOM = "CUSTOM"
