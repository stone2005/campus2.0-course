from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def rgb(value: str) -> RGBColor:
    return RGBColor.from_string(value.replace('#', '').upper())


WHITE = rgb('FFFFFF')
BLUE = rgb('1E4FA8')
DARK_BLUE = rgb('0E3F8C')
MID_BLUE = rgb('3D7BD9')
PALE_BLUE = rgb('EDF2FA')
PANEL = rgb('F7F9FC')
INFO = rgb('E8EFF8')
WARN = rgb('FFF8E1')
CODE_BG = rgb('F6F8FA')
TEXT = rgb('1A2230')
BODY = rgb('4A5568')
MUTED = rgb('8B97A8')
BORDER = rgb('D6DCE5')
ACCENT = rgb('FFC107')
DANGER = rgb('D9534F')
CODE_TEXT = rgb('24292E')
CODE_COMMENT = rgb('6A737D')
CODE_KEYWORD = rgb('D73A49')
CODE_STRING = rgb('032F62')
CODE_FUNC = rgb('6F42C1')
CODE_NUMBER = rgb('005CC5')
HEADER_SUB = rgb('C9D6EC')

FONT = 'PingFang SC'
MONO = 'Menlo'
TITLE_PT = 25.5
SUB_PT = 13.5
BODY_PT = 13.5
SMALL_PT = 11.0
TINY_PT = 9.5
CODE_PT = 11.0
SECTION_NUM_PT = 150.0
SECTION_TITLE_PT = 37.5
