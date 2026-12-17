from .layout import BODY, FOOTER, HEAD
from .styles import STYLES
from .app_script import SCRIPT as APP_SCRIPT
from .studies import SCRIPT as STUDIES
from .pomodoro import SCRIPT as POMODORO
from .trails import SCRIPT as TRAILS
from .backup import SCRIPT as BACKUP

HTML_PAGE = "".join((HEAD, STYLES, BODY, APP_SCRIPT, STUDIES, POMODORO, TRAILS, BACKUP, FOOTER))
