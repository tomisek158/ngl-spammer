from collections import deque

import os 
import sys 


_dir = os.path.dirname(os.path.abspath(__file__ ))
_venv_libs = os.path.join(_dir ,".venv-libs")
if os.path.exists(_venv_libs )and _venv_libs not in sys.path :
    sys.path.insert(0 ,_venv_libs )

import asyncio 
import httpx 
import random 
import time 
import datetime 
import threading 
import builtins 
import math 
import re 
import json 
import html 
import tempfile 

os.environ ["QT_LOGGING_RULES"]="qt.multimedia.*= false;*.debug= false;qt.multimedia.ffmpeg= false"
os.environ ["QT_FFMPEG_LOG_LEVEL"]="quiet"
os.environ ["AV_LOG_LEVEL"]="-8"
os.environ ["FFMPEG_LOG_LEVEL"]="quiet"
os.environ ["QT_FFMPEG_PROTOCOL_WHITELIST"]="file,rtp,udp,tcp,tls,https,http,crypto"
os.environ ["PYTHONWARNINGS"]="ignore"

if sys.platform =="win32":
    try :
        import ctypes 
        ctypes.cdll.msvcrt._setmode(sys.stderr.fileno(),0x8000 )
        f_null = open(os.devnull ,'w')
        os.dup2 (f_null.fileno(),2 )
    except Exception :
        pass 

try :
    from pypresence import AioPresence 
    RPC_SUPPORT = True 
except ImportError :
    RPC_SUPPORT = False 

from PyQt6.QtWidgets import(
QApplication ,QMainWindow ,QTextEdit ,QVBoxLayout ,QHBoxLayout ,
QWidget ,QLineEdit ,QLabel ,QPushButton ,QFrame ,QCheckBox ,QSlider ,QComboBox ,QPlainTextEdit ,QProgressBar ,QScrollArea 
)
from PyQt6.QtGui import QFont ,QPixmap ,QPalette ,QBrush ,QTextCursor ,QColor ,QPainter ,QIcon ,QPen ,QShortcut ,QKeySequence ,QTextDocument ,QPainterPath
from PyQt6.QtCore import Qt ,pyqtSignal ,QObject ,QThread ,pyqtSlot ,QUrl ,QTimer ,QSize 
from PyQt6.QtNetwork import QNetworkCookie 
from PyQt6.QtMultimedia import QMediaPlayer ,QAudioOutput ,QVideoSink ,QVideoFrame 
from PyQt6.QtMultimediaWidgets import QVideoWidget 
import yt_dlp 


msg_count_global =0 
username_global =""
messages_sent_total =0
actual_sent_total = 0
session_started_at = None
session_finished_at = None 
STOP_REQUESTED = False 
errors_total =0 
start_time_global = time.time()
first_msg_sent = False 
PROXY_LIST =[]
AUTH_PROXY ={}

def resource_path(relative_path ):
    try :
        base_path = sys._MEIPASS 
    except AttributeError :
        base_path = os.path.abspath(".")
    return os.path.join(base_path ,relative_path ).replace("\\","/")

def ensure_files_exist():
    if not os.path.exists("proxies.txt"):
        try :
            with open("proxies.txt","w",encoding ="utf-8")as f :
                f.write("# --- PROXY LIST ---\n")
                f.write("# Put your proxies here, one per line. (Webshare.io recommended)\n")
                f.write("# Supported formats:\n")
                f.write("#   host:port:user:pass\n")
                f.write("# ------------------\n")
        except Exception :
            pass 
    if not os.path.exists("messages.txt"):
        try :
            with open("messages.txt","w",encoding ="utf-8")as f :
                f.write("# --- MESSAGE LIST ---\n")
                f.write("# Put your messages here, one per line.\n")
                f.write("\n")
                f.write("# 1) message1\n")
                f.write("# 2) message2\n")
                f.write("# ------------------\n")
        except Exception :
            pass 

def load_proxies():
    global PROXY_LIST ,AUTH_PROXY 
    raw = load_file_lines("proxies.txt")
    parsed =[parse_proxy(l )for l in raw ]
    PROXY_LIST =[p [0 ]for p in parsed if p [0 ]]
    AUTH_PROXY ={p [0 ]:p [1 ]for p in parsed if p [0 ]and p [1 ]}
    return len(PROXY_LIST )




class DiscordRichPresence:
    def __init__(self, client_id="1369996173011845171"):
        self.rpc = None
        self.client_id = client_id
        self.start_time = time.time()

    async def connect(self):
        if not RPC_SUPPORT:
            return
        self.rpc = AioPresence(self.client_id)
        try:
            async with asyncio.timeout(0.5):
                await self.rpc.connect()
        except Exception:
            await self.close()

    async def update(self, details, state=None):
        if self.rpc:
            try:
                async with asyncio.timeout(0.25):
                    await self.rpc.update(details=details, state=state, start=self.start_time,
                        large_image="logo", large_text="NullNode NGL Spammer",
                        small_image="playing", small_text="by tomisek158 & NullPlayer")
            except Exception:
                pass

    async def close(self):
        connection, self.rpc = self.rpc, None
        writer = getattr(connection, "sock_writer", None)
        if writer:
            writer.close()
            try:
                async with asyncio.timeout(0.5):
                    await writer.wait_closed()
            except Exception:
                pass


rpc = DiscordRichPresence()




class ConsoleColors :
    RED ='</span><span style="color:#d94f4f;">'
    LOGO_RED ='</span><span style="color:#c0281e; font-family: Consolas, monospace; font-size:8.2pt; line-height:1.0; font-weight:normal;">'
    GREEN ='</span><span style="color:#4ade80;">'
    YELLOW ='</span><span style="color:#fbbf24;">'
    BLUE ='</span><span style="color:#60a5fa;">'
    CYAN ='</span><span style="color:#22d3ee;">'
    WHITE ='</span><span style="color:#d4d4d8;">'
    DIM ='</span><span style="color:#3f3f46;">'

class ConsoleStyles :
    RESET ='</span><span>'




USER_AGENTS =[
"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0",
"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15",
"Mozilla/5.0 (iPhone; CPU iPhone OS 17_2_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Mobile/15E148 Safari/604.1",
"Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
]

_send_lock = asyncio.Lock()


async def send_message(client ,username ,message ,proxy ):
    global messages_sent_total ,errors_total ,first_msg_sent ,start_time_global, actual_sent_total 
    await asyncio.sleep(random.uniform(0.3 ,1.2 ))
    ua = random.choice(USER_AGENTS )
    is_mobile ='Mobile'in ua or 'iPhone'in ua 
    platform_str =('"Windows"'if 'Windows'in ua 
    else '"macOS"'if 'Macintosh'in ua 
    else '"iOS"'if 'iPhone'in ua 
    else '"Android"')
    headers ={
    'Host':'ngl.link',
    'accept':'*/*',
    'content-type':'application/x-www-form-urlencoded; charset= UTF-8',
    'x-requested-with':'XMLHttpRequest',
    'user-agent':ua ,
    'sec-ch-ua-mobile':'?1'if is_mobile else '?0',
    'sec-ch-ua-platform':platform_str ,
    'sec-fetch-dest':'empty',
    'sec-fetch-mode':'cors',
    'sec-fetch-site':'same-origin',
    'origin':f'https://ngl.link/{username }',
    'referer':f'https://ngl.link/{username }',
    'accept-language':'en-US,en;q=0.9',
    }
    data ={
    'username':username ,
    'question':message ,
    'deviceId':'0',
    'gameSlug':'',
    'referrer':'',
    }
    try :
        target_url = os.environ.get('NGL_TARGET_URL','https://ngl.link/api/submit')
        r = await client.post(target_url ,headers = headers ,data = data )
        if r.status_code ==200 :
            ts = datetime.datetime.now().strftime("%H:%M:%S")
            async with _send_lock :
                if not first_msg_sent :
                    first_msg_sent = True 
                    start_time_global = time.time()
                actual_sent_total += 1
                messages_sent_total +=1 
                print(
                f"{ConsoleColors.GREEN }+ {ConsoleColors.DIM }| "
                f"{ConsoleColors.WHITE }Sent >> {ConsoleColors.RED }{message } "
                f"{ConsoleColors.WHITE }to {ConsoleColors.RED }{username } "
                f"{ConsoleColors.WHITE }at {ConsoleColors.RED }{ts } "
                f"{ConsoleColors.WHITE }(#{messages_sent_total }){ConsoleStyles.RESET }"
                )
            return True 
        else :
            async with _send_lock :
                errors_total +=1 
            return False 
    except Exception :
        async with _send_lock :
            errors_total +=1 
        return False 


def load_file_lines(path ):
    for enc in ['utf-8','cp1250','latin-1']:
        try :
            if os.path.exists(path ):
                with open(path ,"r",encoding = enc )as f :
                    return [l.strip()for l in f if l.strip()and not l.strip().startswith('#')]
        except Exception :
            continue 
    return []


def parse_proxy(line ):
    line = line.strip()
    if not line :
        return None ,None 
    for prefix in ["http://","https://"]:
        if line.lower().startswith(prefix ):
            line = line [len(prefix ):]
    if "@"in line :
        auth ,rest = line.split("@",1 )
        return f"http://{rest.strip()}",auth 
    parts = line.split(":")
    if len(parts )>=4 :
        return f"http://{parts [0 ]}:{parts [1 ]}",f"{parts [2 ]}:{parts [3 ]}"
    return f"http://{line.replace(' ','')}",None 


async def run_spammer():
    global messages_sent_total ,errors_total ,start_time_global ,first_msg_sent ,STOP_REQUESTED, actual_sent_total, session_started_at, session_finished_at 
    messages_sent_total =0
    actual_sent_total = 0
    session_started_at = session_finished_at = None
    errors_total =0 
    first_msg_sent = False 
    STOP_REQUESTED = False 

    ensure_files_exist()

    await rpc.connect()
    await rpc.update("Configuring")

    proxy_count = len(PROXY_LIST )
    msg_list = load_file_lines("messages.txt")

    print(ConsoleColors.LOGO_RED +"""  ███╗   ██╗ ██████╗ ██╗         ███████╗██████╗  █████╗ ███╗   ███╗███╗   ███╗███████╗██████╗ 
  ████╗  ██║██╔════╝ ██║         ██╔════╝██╔══██╗██╔══██╗████╗ ████║████╗ ████║██╔════╝██╔══██╗
  ██╔██╗ ██║██║  ███╗██║         ███████╗██████╔╝███████║██╔████╔██║██╔████╔██║█████╗  ██████╔╝
  ██║╚██╗██║██║   ██║██║         ╚════██║██╔═══╝ ██╔══██║██║╚██╔╝██║██║╚██╔╝██║██╔══╝  ██╔══██╗
  ██║ ╚████║╚██████╔╝███████╗    ███████║██║     ██║  ██║██║ ╚═╝ ██║██║ ╚═╝ ██║███████╗██║  ██║
  ╚═╝  ╚═══╝ ╚═════╝ ╚══════╝    ╚══════╝╚═╝     ╚═╝  ╚═╝╚═╝     ╚═╝╚═╝     ╚═╝╚══════╝╚═╝  ╚═╝"""+ConsoleStyles.RESET )
    print(f"  <span style='color:#555; font-size:8.5pt; font-weight:bold;'>by tomisek158 & NullPlayer | v2.0.0</span>")
    print(f"\n{ConsoleColors.GREEN }● {ConsoleColors.DIM }| {ConsoleColors.WHITE }Loaded proxies: {ConsoleColors.GREEN }{proxy_count } (working){ConsoleColors.WHITE } from proxies.txt{ConsoleStyles.RESET }\n")

    username =""
    while not username :
        username = input(f"{ConsoleColors.YELLOW }? {ConsoleColors.DIM }| {ConsoleColors.WHITE }Enter the username: {ConsoleStyles.RESET }").strip()

    msg_limit =0 
    while msg_limit <=0 :
        try :
            val = input(f"{ConsoleColors.YELLOW }? {ConsoleColors.DIM }| {ConsoleColors.WHITE }How many messages? {ConsoleStyles.RESET }")
            msg_limit = int(val.strip())
        except Exception :
            pass 

    custom_msg = input(f"{ConsoleColors.YELLOW }? {ConsoleColors.DIM }| {ConsoleColors.WHITE }Custom message(blank = use messages.txt): {ConsoleStyles.RESET }")

    await rpc.update(f"Target: {username }","Preparing!")

    if not PROXY_LIST :
        print(f"{ConsoleColors.RED }! {ConsoleColors.DIM }| {ConsoleColors.WHITE }No proxies found! Check proxies.txt{ConsoleStyles.RESET }")
        return 

    print(f"{ConsoleColors.CYAN }● {ConsoleColors.DIM }| {ConsoleColors.WHITE }Sending to: {ConsoleColors.RED }{username }{ConsoleColors.WHITE } ({msg_limit } messages)...{ConsoleStyles.RESET }")

    concurrency =10 
    proxy_tasks ={p :[]for p in PROXY_LIST }
    for i in range(msg_limit ):
        p = PROXY_LIST [i %len(PROXY_LIST )]
        m = custom_msg if custom_msg else(random.choice(msg_list )if msg_list else "Hello")
        proxy_tasks [p ].append(m )

    async def worker_for_proxy(prx ,auth ,msgs ,max_con ):
        try :
            target_url = os.environ.get('NGL_TARGET_URL','')
            use_proxy = not ('127.0.0.1'in target_url or 'localhost'in target_url )
            url_proxy = (f"http://{auth }@{prx.replace('http://','')}"if auth else prx )if use_proxy else None 
            limits = httpx.Limits(max_connections = max_con ,max_keepalive_connections = max_con )
            async with httpx.AsyncClient(proxy = url_proxy ,timeout =5.0 ,limits = limits )as c :
                q = asyncio.Queue()
                for m in msgs :
                    q.put_nowait(m )
                async def _worker():
                    while not q.empty()and not STOP_REQUESTED :
                        await send_message(c ,username ,await q.get(),prx )
                        q.task_done()
                tasks =[asyncio.create_task(_worker())for _ in range(min(len(msgs ),max_con ))]
                if tasks :
                    await asyncio.gather(*tasks )
        except Exception as e :
            global errors_total 
            async with _send_lock :
                errors_total += len(msgs )
            print(f"{ConsoleColors.RED }! {ConsoleColors.DIM }| {ConsoleColors.WHITE }Proxy error({prx }): {str(e ).split('\n')[0 ]}{ConsoleStyles.RESET }")

    async def rpc_update_loop():
        while True :
            await rpc.update(f"Target: {username }","Sending messages...")
            await asyncio.sleep(30 )

    session_started_at = time.monotonic()
    all_tasks =[
    asyncio.create_task(worker_for_proxy(p ,AUTH_PROXY.get(p ),proxy_tasks [p ],concurrency ))
    for p in PROXY_LIST if proxy_tasks [p ]
    ]
    if all_tasks :
        update_task = asyncio.create_task(rpc_update_loop())
        await asyncio.gather(*all_tasks )
        update_task.cancel()

    session_finished_at = time.monotonic()
    elapsed = session_finished_at-session_started_at if session_started_at is not None else 0
    mps = actual_sent_total /elapsed if elapsed >0 else 0 
    print(f"\n{ConsoleColors.CYAN }● {ConsoleColors.DIM }| {ConsoleColors.WHITE }Done! Stats:{ConsoleStyles.RESET }")
    print(f"{ConsoleColors.GREEN }+ {ConsoleColors.DIM }| {ConsoleColors.WHITE }Accepted: {ConsoleColors.GREEN }{actual_sent_total }{ConsoleStyles.RESET }")
    print(f"{ConsoleColors.RED }! {ConsoleColors.DIM }| {ConsoleColors.WHITE }Errors: {ConsoleColors.RED }{errors_total }{ConsoleStyles.RESET }")
    print(f"{ConsoleColors.YELLOW }? {ConsoleColors.DIM }| {ConsoleColors.WHITE }Average: {ConsoleColors.YELLOW }{mps :.2f} msg/s{ConsoleStyles.RESET }")
    print("")
    print(f"{ConsoleColors.CYAN }● {ConsoleColors.DIM }| {ConsoleColors.WHITE }Type {ConsoleColors.GREEN }reset{ConsoleColors.WHITE } to start another spam.{ConsoleStyles.RESET }\n")




class VideoBackground(QWidget ):
    def __init__(self ,parent = None ):
        super().__init__(parent )
        self._img = None 
        self.hide()

    def set_image(self ,img ):
        self._img = img 
        self.update()

    def paintEvent(self ,e ):
        if self._img and not self._img.isNull():
            p = QPainter(self )
            p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform )
            p.drawImage(self.rect(),self._img )




class InteractiveSlider(QSlider ):
    def mousePressEvent(self ,e ):
        if e.button()== Qt.MouseButton.LeftButton :
            v = self.minimum()+((self.maximum()-self.minimum())*e.position().x())/self.width()
            self.setValue(int(v ))
            self.sliderMoved.emit(int(v ))
        super().mousePressEvent(e )




class YoutubeExtractor(QThread):
    finished = pyqtSignal(str, str, str)
    progress_update = pyqtSignal(int)
    failed = pyqtSignal(str)

    def __init__(self, url):
        super().__init__()
        self.url = url
        self.audio_only = False
        self.last_error = ""

    def _progress_hook(self, data):
        if self.isInterruptionRequested():
            raise RuntimeError("Download cancelled")
        if data.get("status") == "downloading":
            total = data.get("total_bytes") or data.get("total_bytes_estimate") or 0
            if total: self.progress_update.emit(min(99, int(data.get("downloaded_bytes",0)/total*100)))

    def run(self):
        import shutil
        from pathlib import Path
        directory = Path(tempfile.mkdtemp(prefix="nullnode_yt_"))
        owner = self
        class DownloadLog:
            def debug(self, message): pass
            def warning(self, message): pass
            def error(self, message): owner.last_error = str(message)
        def executable(name):
            filename = name + (".exe" if sys.platform == "win32" else "")
            bundled = Path(resource_path(filename))
            return str(bundled) if bundled.is_file() else shutil.which(name)
        ffmpeg = executable("ffmpeg")
        runtimes = {}
        for name in ("deno", "node"):
            runtime = executable(name)
            if runtime: runtimes[name] = {"path":runtime}
        options = {
            "format": "bv[height<=480][vcodec^=avc1]+ba[ext=m4a]/b[height<=480][vcodec^=avc1]/bv*[height<=480]+ba/b[height<=480]/bv*+ba/b/ba" if ffmpeg else "b[height<=480]/b/ba",
            "format_sort": ["res:480"],
            "merge_output_format": "mp4/mkv",
            "outtmpl": str(directory / "media.%(ext)s"),
            "quiet": True, "no_warnings": True, "logger": DownloadLog(),
            "noplaylist": True, "socket_timeout": 8, "retries": 1,
            "extractor_retries": 1, "fragment_retries": 1,
            "cachedir": False, "overwrites": True,
            "progress_hooks": [self._progress_hook],
        }
        if ffmpeg: options["ffmpeg_location"] = str(Path(ffmpeg).parent)
        if runtimes: options["js_runtimes"] = runtimes
        try:
            if self.isInterruptionRequested(): raise RuntimeError("Download cancelled")
            with yt_dlp.YoutubeDL(options) as downloader:
                info = downloader.extract_info(self.url, download=True)
                if self.isInterruptionRequested(): raise RuntimeError("Download cancelled")
                if not info: raise ValueError("YouTube returned no media information")
                streams = info.get("requested_formats") or [info]
                self.audio_only = not any(item.get("vcodec") not in (None,"none") for item in streams)
                candidates = [info.get("filepath"), info.get("_filename"), downloader.prepare_filename(info)]
                candidates += [str(path) for path in directory.iterdir() if path.suffix.lower() in (".mp4",".mkv",".webm",".m4a",".mp3",".opus",".ogg",".aac",".mov")]
                for candidate in candidates:
                    if candidate and Path(candidate).is_file() and Path(candidate).suffix.lower() not in (".part",".ytdl"):
                        self.progress_update.emit(100)
                        self.finished.emit(str(candidate), self.url, info.get("thumbnail", ""))
                        return
                raise ValueError("Downloaded media file was not found")
        except Exception as exc:
            if not self.isInterruptionRequested():
                message = self.last_error or str(exc)
                if "Requested format" in message:
                    message = "No playable format. Update yt-dlp[default] and install Deno and FFmpeg."
                self.failed.emit(message[:300])
        shutil.rmtree(directory, ignore_errors=True)
        self.finished.emit("", "", "")


class TerminalSignals(QObject ):
    print_html = pyqtSignal(str )
    request_input = pyqtSignal(str )
    clear_screen = pyqtSignal()


class BackendWorker(QThread):
    def __init__(self, signals):
        super().__init__()
        self.signals = signals
        self._input_event = threading.Event()
        self._input_value = ""
        self._stopping = threading.Event()
        self._loop = None
        self._task = None
        self.waiting = False

    def stop(self):
        self._stopping.set()
        self._input_event.set()
        if self._loop:
            try:
                self._loop.call_soon_threadsafe(self._cancel)
            except RuntimeError:
                pass

    def _cancel(self):
        if self._task:
            self._task.cancel()

    def run(self):
        global session_finished_at
        loop = asyncio.new_event_loop()
        self._loop = loop
        asyncio.set_event_loop(loop)
        original_print, original_input = builtins.print, builtins.input
        def render(text):
            parts = re.split(r'(<[^>]+>)', str(text))
            for i in range(0, len(parts), 2):
                parts[i] = parts[i].replace(' ', '&nbsp;').replace('\n', '<br>')
            return ''.join(parts)
        def output(*args, sep=' ', end='\n'):
            text = sep.join(map(str,args))+end
            if ConsoleColors.LOGO_RED in text:
                plain = re.sub(r'<[^>]+>', '', text)
                lines = ['<span style="color:#c0281e; font-family:Consolas; font-size:8.2pt;">'+html.escape(line).replace(' ', '&nbsp;')+'</span>' for line in plain.splitlines()]
                self.signals.print_html.emit('<br>'.join(lines))
            else:
                self.signals.print_html.emit('<span>'+render(text)+'</span>')
        def answer(prompt=''):
            if self._stopping.is_set():
                raise asyncio.CancelledError()
            self.waiting = True
            self.signals.request_input.emit('<span>'+render(prompt)+'</span>')
            self._input_event.wait()
            self._input_event.clear()
            self.waiting = False
            if self._stopping.is_set():
                raise asyncio.CancelledError()
            return self._input_value
        builtins.print, builtins.input = output, answer
        try:
            self._task = loop.create_task(run_spammer())
            if self._stopping.is_set():
                self._task.cancel()
            loop.run_until_complete(self._task)
        except asyncio.CancelledError:
            self.signals.print_html.emit('<span style="color:#c4a66a">Stopped</span>')
        except Exception as exc:
            self.signals.print_html.emit('<span style="color:#e38d86">'+html.escape(str(exc))+'</span>')
        finally:
            if session_started_at is not None and session_finished_at is None:
                session_finished_at = time.monotonic()
            builtins.print, builtins.input = original_print, original_input
            tasks = asyncio.all_tasks(loop)
            for task in tasks:
                task.cancel()
            if tasks:
                loop.run_until_complete(asyncio.gather(*tasks, return_exceptions=True))
            loop.run_until_complete(rpc.close())
            loop.run_until_complete(loop.shutdown_asyncgens())
            self._loop = None
            loop.close()

    def send_input(self, text):
        if self.waiting:
            self._input_value = text
            self._input_event.set()


class TickBox(QCheckBox):
    """Native checkbox behavior with a consistent dark-theme indicator."""
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        y = (self.height()-14)//2
        painter.setPen(QPen(QColor("#b83a30" if self.isChecked() else "#777782"), 1))
        painter.setBrush(QColor("#b83a30" if self.isChecked() else "#19191f"))
        painter.drawRoundedRect(1, y, 14, 14, 3, 3)
        if self.isChecked():
            pen = QPen(QColor("#f4f4f5"), 1.7); pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen)
            path = QPainterPath(); path.moveTo(4,y+7); path.lineTo(7,y+10); path.lineTo(12,y+4); painter.drawPath(path)
        painter.setPen(QColor("#d4d4d8" if self.isEnabled() else "#777782"))
        metrics = self.fontMetrics()
        painter.drawText(22, (self.height()+metrics.ascent()-metrics.descent())//2, self.text())
        if self.hasFocus():
            painter.setPen(QPen(QColor("#b56660"),1)); painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawRoundedRect(self.rect().adjusted(0,0,-1,-1),3,3)


def media_icon(name):
    pixmap = QPixmap(24, 24)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    pen = QPen(QColor("#e4e4e7"), 1.7)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    painter.setPen(pen)
    if name == "play":
        path = QPainterPath(); path.moveTo(8, 5); path.lineTo(19, 12); path.lineTo(8, 19); path.closeSubpath()
        painter.fillPath(path, QColor("#e4e4e7"))
    elif name == "pause":
        painter.fillRect(7, 5, 3, 14, QColor("#e4e4e7")); painter.fillRect(14, 5, 3, 14, QColor("#e4e4e7"))
    elif name == "stop":
        painter.setBrush(QColor("#e4e4e7")); painter.drawRoundedRect(6, 6, 12, 12, 1, 1)
    elif name in ("volume", "mute"):
        path = QPainterPath(); path.moveTo(4, 9); path.lineTo(8, 9); path.lineTo(12, 5); path.lineTo(12, 19); path.lineTo(8, 15); path.lineTo(4, 15); path.closeSubpath()
        painter.drawPath(path)
        if name == "mute": painter.drawLine(16, 8, 21, 16); painter.drawLine(21,8,16,16)
        else: painter.drawArc(10, 5, 11, 14, -65*16, 130*16)
    painter.end()
    return QIcon(pixmap)


def preferences_path():
    directory = os.path.dirname(sys.executable) if getattr(sys, "frozen", False) else os.path.dirname(os.path.abspath(__file__))
    return os.path.join(directory, "gui_preferences.json")


class YoutubeController(QFrame):
    def __init__(self, parent=None, on_load=None, on_playpause=None, on_stop=None, on_seek=None, on_volume=None):
        super().__init__(parent)
        self._on_load, self._on_playpause, self._on_stop = on_load, on_playpause, on_stop
        self._on_seek, self._on_volume = on_seek, on_volume
        self._loaded_url = ""
        self._loop_enabled = True
        self.setFixedSize(300, 324)
        self.setStyleSheet("""
            QFrame {background:#0f0f14; border:1px solid #2b2b35; border-radius:10px;}
            QLabel, QCheckBox {background:transparent; border:none; color:#b8b8c0; font-size:12px;}
            QLineEdit {background:#19191f; color:#e4e4e7; border:1px solid #40404b; border-radius:6px; padding:8px; font-size:12px;}
            QLineEdit:focus {border-color:#b56660;}
            QPushButton {background:#24242c; color:#e4e4e7; border:1px solid #40404b; border-radius:6px; padding:6px;}
            QPushButton:hover {background:#32323b;}
            QPushButton:focus {border-color:#b56660;}
            QPushButton:disabled {background:#19191e; color:#777782;}
            QSlider {border:none; background:transparent;}
            QSlider::groove:horizontal {height:4px; background:#393943; border-radius:2px;}
            QSlider::sub-page:horizontal {background:#b83a30; border-radius:2px;} QSlider::handle:horizontal:disabled {background:#62626c;}
            QSlider::handle:horizontal {width:12px; background:#d4d4d8; margin:-4px 0; border-radius:6px;}
        """)
        layout = QVBoxLayout(self); layout.setContentsMargins(16,16,16,16); layout.setSpacing(12)
        header = QHBoxLayout()
        title = QLabel("YouTube player"); title.setStyleSheet("font-size:13px; font-weight:600; color:#e4e4e7;")
        header.addWidget(title); header.addStretch()
        self.lbl_status = QLabel("Idle"); header.addWidget(self.lbl_status); layout.addLayout(header)
        self.url_input = QLineEdit(); self.url_input.setPlaceholderText("Paste YouTube URL")
        self.url_input.setAccessibleName("YouTube URL"); self.url_input.returnPressed.connect(self._handle_play); layout.addWidget(self.url_input)
        self.dl_progress_bar = QProgressBar(); self.dl_progress_bar.setRange(0,100); self.dl_progress_bar.setTextVisible(False); self.dl_progress_bar.setFixedHeight(4)
        self.dl_progress_bar.setStyleSheet("QProgressBar {border:none; background:#393943;} QProgressBar::chunk {background:#b83a30;}")
        self.dl_progress_bar.hide(); layout.addWidget(self.dl_progress_bar)
        controls = QHBoxLayout(); controls.setSpacing(8)
        self.btn_play = QPushButton(); self.btn_stop = QPushButton()
        for button, name, label in ((self.btn_play,"play","Play / pause"),(self.btn_stop,"stop","Stop playback")):
            button.setFixedSize(40,36); button.setIcon(media_icon(name)); button.setIconSize(QSize(20,20)); button.setToolTip(label); button.setAccessibleName(label); controls.addWidget(button)
        self.btn_play.setStyleSheet("QPushButton {background:#b52f26; border:1px solid #b52f26;} QPushButton:hover {background:#c63b30;} QPushButton:focus {border:1px solid #e4a39a;}")
        self.btn_play.clicked.connect(self._handle_play); self.btn_stop.clicked.connect(self._handle_stop)
        controls.addStretch()
        self.btn_loop = TickBox("Repeat"); self.btn_loop.setChecked(True); self.btn_loop.toggled.connect(self._set_loop); controls.addWidget(self.btn_loop); layout.addLayout(controls)
        self.seek_slider = InteractiveSlider(Qt.Orientation.Horizontal); self.seek_slider.setRange(0,1000); self.seek_slider.setEnabled(False); self.seek_slider.setAccessibleName("Playback position")
        self.seek_slider.sliderMoved.connect(self._seek)
        self.seek_slider.sliderReleased.connect(self._seek)
        self.seek_slider.actionTriggered.connect(lambda action: self._seek(self.seek_slider.sliderPosition()))
        layout.addWidget(self.seek_slider)
        self.lbl_time = QLabel("0:00 / 0:00"); self.lbl_time.setStyleSheet("font-family:Consolas; color:#b8b8c0; font-size:12px;"); layout.addWidget(self.lbl_time)
        volume = QHBoxLayout()
        self.mute_button = QPushButton(); self.mute_button.setCheckable(True); self.mute_button.setFixedSize(32,28)
        self.mute_button.setIcon(media_icon("volume")); self.mute_button.setToolTip("Mute"); self.mute_button.setAccessibleName("Mute")
        self.mute_button.toggled.connect(self._mute); self._last_volume = 100
        volume.addWidget(self.mute_button)
        self.vol_slider = InteractiveSlider(Qt.Orientation.Horizontal); self.vol_slider.setRange(0,100); self.vol_slider.setValue(100); self.vol_slider.setAccessibleName("Volume")
        self.lbl_volume = QLabel("100%"); self.lbl_volume.setMinimumWidth(38)
        self.vol_slider.valueChanged.connect(self._volume_changed); volume.addWidget(self.vol_slider,1); volume.addWidget(self.lbl_volume); layout.addLayout(volume)
        self.hide()

    def set_playing(self, playing):
        self.btn_play.setIcon(media_icon("pause" if playing else "play"))
        self.btn_play.setToolTip("Pause" if playing else "Play")
        self.btn_play.setAccessibleName("Pause" if playing else "Play")

    def _handle_play(self):
        url = self.url_input.text().strip()
        parsed = QUrl(url)
        if url and url != self._loaded_url:
            if parsed.scheme() != "https" or parsed.host() not in ("youtube.com","www.youtube.com","m.youtube.com","youtu.be"):
                self.lbl_status.setText("Check URL"); self.url_input.setFocus(); return
            if self._on_load: self._on_load(url)
        elif self._loaded_url and self._on_playpause:
            self._on_playpause()
        else:
            self.lbl_status.setText("Paste a URL")
            self.url_input.setFocus()

    def _handle_stop(self):
        if self._on_stop: self._on_stop()

    def _set_loop(self, enabled):
        self._loop_enabled = enabled

    def _toggle_loop(self):
        self.btn_loop.toggle()

    def is_loop_enabled(self):
        return self.btn_loop.isChecked()

    def _seek(self, value=None):
        if self._on_seek:
            self._on_seek((self.seek_slider.value() if value is None else value)/1000)

    def _mute(self, muted):
        if muted:
            self._last_volume = max(1, self.vol_slider.value())
            self.vol_slider.setValue(0)
        else:
            self.vol_slider.setValue(self._last_volume)

    def _volume_changed(self, value):
        self.mute_button.blockSignals(True)
        self.mute_button.setChecked(value == 0)
        self.mute_button.blockSignals(False)
        self.mute_button.setIcon(media_icon("mute" if value == 0 else "volume"))
        self.mute_button.setToolTip("Unmute" if value == 0 else "Mute")
        self.mute_button.setAccessibleName("Unmute" if value == 0 else "Mute")
        self.lbl_volume.setText(f"{value}%")
        if self._on_volume: self._on_volume(value)

    def update_download_progress(self, pct):
        self.dl_progress_bar.show(); self.dl_progress_bar.setValue(max(0,min(100,pct)))
        self.lbl_status.setText(f"Loading {pct}%")

    def update_position(self, current_sec, total_sec):
        self.seek_slider.setEnabled(total_sec>0)
        if total_sec>0 and not self.seek_slider.isSliderDown(): self.seek_slider.setValue(int(current_sec/total_sec*1000))
        def stamp(value):
            value=max(0,int(value)); hours=value//3600
            return f"{hours}:{value//60%60:02d}:{value%60:02d}" if hours else f"{value//60}:{value%60:02d}"
        self.lbl_time.setText(f"{stamp(current_sec)} / {stamp(total_sec)}")


class StartupWorkerThread(QThread ):
    line_signal = pyqtSignal(str )
    license_failed = pyqtSignal(str )
    finished = pyqtSignal(list ,dict )

    def _emit_line(self ,tag ,msg ,color_msg ,sleep_after =0.25 ):
        if tag =="OK":
            prefix ="[  OK  ] "
            prefix_color ="#22d3ee"
        elif tag =="FAIL":
            prefix ="[FAILED] "
            prefix_color ="#ef4444"
        else :
            prefix ="[ INFO ] "
            prefix_color ="#fbbf24"

        html =(
        f'<span style="color:{prefix_color };">{prefix }</span>'
        f'<span style="color:{color_msg };">{msg }</span><br>'
        )
        self.line_signal.emit(html )


    def run(self ):
        import httpx 
        import concurrent.futures 
        import time 

        header ="NullNode NGL Spammer - System Boot"
        self.line_signal.emit(f'<span style="color:#c0281e;">{header }</span><br>')


        self._emit_line("OK","Loading proxies from proxies.txt...","#b8b8c0",0.35 )

        load_proxies()
        raw_proxies = list(PROXY_LIST )
        auth_dict = dict(AUTH_PROXY )
        total = len(raw_proxies )

        self._emit_line("INFO",f"Found {total } proxies in list.","#b8b8c0",0.25 )

        if total ==0 :
            self._emit_line("OK","No proxies loaded. Starting in offline mode.","#fbbf24",0.4 )
            self.finished.emit([],{})
            return 

        self._emit_line("OK",f"Testing {total } proxies for connectivity...","#b8b8c0",0.2 )

        working_list =[]
        working_auth ={}
        working_count =0 

        def check_one(p ):
            auth = auth_dict.get(p )
            url_proxy = f"http://{auth }@{p.replace('http://','')}"if auth else p 
            try :
                with httpx.Client(proxy = url_proxy ,timeout =3.0 )as client :
                    r = client.get("https://ngl.link",follow_redirects = True )
                    if r.status_code ==200 :
                        return p ,True 
            except Exception :
                pass 
            return p ,False 

        with concurrent.futures.ThreadPoolExecutor(max_workers = min(15 ,total ))as ex :
            for future in concurrent.futures.as_completed({ex.submit(check_one ,p ):p for p in raw_proxies }):
                p ,ok = future.result()
                if ok :
                    working_list.append(p )
                    if p in auth_dict :
                        working_auth [p ]= auth_dict [p ]
                    working_count +=1 
                    self._emit_line("OK",f"{p }","#4ade80",0.02 )
                else :
                    self._emit_line("FAIL",f"{p }","#ef4444",0.01 )

        self._emit_line("OK",f"Boot complete.  Active proxies: {working_count }/{total }","#4ade80",0.4 )
        self.line_signal.emit("<br>")
        self.finished.emit(working_list ,working_auth )


class TerminalBootWindow(QWidget ):
    """Separate standalone terminal window that types out boot messages."""
    boot_done = pyqtSignal()
    license_failed = pyqtSignal(str )

    def __init__(self ):
        super().__init__()
        self.setWindowTitle("NullNode Spammer - System Boot")
        self.setFixedSize(750 ,420 )
        self.setWindowFlags(
        Qt.WindowType.FramelessWindowHint |
        Qt.WindowType.WindowStaysOnTopHint 
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground )
        screen = QApplication.primaryScreen().availableGeometry()
        self.move(
        (screen.width()-self.width())//2 ,
        (screen.height()-self.height())//2 ,
        )
        self._drag_pos = None 


        outer = QVBoxLayout(self )
        outer.setContentsMargins(0 ,0 ,0 ,0 )

        card = QFrame()
        card.setObjectName("boot_card")
        card.setStyleSheet("""
            QFrame#boot_card {
                background: #090909;
                border: 1px solid #1e1e28;
                border-radius: 10px;
            }
        """)
        outer.addWidget(card )

        cl = QVBoxLayout(card )
        cl.setContentsMargins(0 ,0 ,0 ,0 )
        cl.setSpacing(0 )


        bar = QFrame()
        bar.setFixedHeight(32 )
        bar.setStyleSheet("""
            background: #111118;
            border-top-left-radius: 9px;
            border-top-right-radius: 9px;
            border-bottom: 1px solid #1a1a28;
        """)
        bl = QHBoxLayout(bar )
        bl.setContentsMargins(12 ,0 ,10 ,0 )
        bl.setSpacing(6 )
        for col in ["#ff5f57","#febc2e","#28c840"]:
            dot = QLabel()
            dot.setFixedSize(10 ,10 )
            dot.setStyleSheet(f"background:{col }; border-radius:5px;")
            bl.addWidget(dot )
        bl.addStretch()
        bar_title = QLabel("nullnode@spammer: ~")
        bar_title.setStyleSheet(
        "color:#555566; font-family:'Consolas'; font-size:9px; background:transparent;"
        )
        bl.addWidget(bar_title )
        bl.addStretch()
        cl.addWidget(bar )


        self.term = QTextEdit()
        self.term.setReadOnly(True )
        self.term.setStyleSheet("""
            QTextEdit {
                background: #090909;
                color: #cccccc;
                border: none;
                padding: 14px 18px;
            }
            QScrollBar:vertical { width: 0px; }
        """)
        self.term.setFont(QFont("Consolas",10 ))
        cl.addWidget(self.term )


        self._bg_player = QMediaPlayer()
        self._bg_audio = QAudioOutput()
        self._bg_player.setAudioOutput(self._bg_audio )
        self._bg_audio.setVolume(0.3 )
        bg_path = resource_path("zvuky.mp3")
        self._bg_enabled = False 
        if os.path.exists(bg_path ):
            self._bg_player.setSource(QUrl.fromLocalFile(bg_path ))
        self._bg_player.mediaStatusChanged.connect(self._on_bg_media_status )
        self._bg_enabled = True
        try:
            with open(preferences_path(), encoding="utf-8") as file:
                self._bg_enabled = json.load(file).get("startup_sound", True) is True
        except (OSError, ValueError, TypeError, AttributeError):
            pass

        self._thread = StartupWorkerThread()
        self._thread.line_signal.connect(self._on_line )
        self._thread.license_failed.connect(self._on_license_failed )
        self._thread.license_failed.connect(self.license_failed.emit )
        self._thread.finished.connect(self._on_finished )

    def _on_bg_media_status(self ,status ):
        if status == QMediaPlayer.MediaStatus.EndOfMedia :
            self._bg_player.play()

    def start(self ):
        self.show()
        if self._bg_enabled :
            self._bg_player.play()
        self._thread.start()

    @pyqtSlot(str )
    def _on_line(self ,html ):
        cursor = self.term.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End )
        self.term.setTextCursor(cursor )
        self.term.insertHtml(html )
        self.term.ensureCursorVisible()


    def _on_license_failed(self ,reason ):
        if self._bg_enabled :
            self._bg_player.stop()
        cursor = self.term.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End )
        fmt = cursor.charFormat()
        fmt.setForeground(QColor("#ef4444"))
        cursor.setCharFormat(fmt )
        cursor.insertText(f"\nACCESS DENIED: {reason }\nClosing...")
        self.term.setTextCursor(cursor )
        QTimer.singleShot(300 ,sys.exit )


    def _on_finished(self ,working_list ,working_auth ):
        if self._bg_enabled :
            self._bg_player.stop()
        global PROXY_LIST ,AUTH_PROXY 
        PROXY_LIST = working_list 
        AUTH_PROXY = working_auth 
        QTimer.singleShot(0 ,self._close_and_emit )

    def _close_and_emit(self ):
        self.hide()
        self.boot_done.emit()


    def mousePressEvent(self ,e ):
        if e.button()== Qt.MouseButton.LeftButton :
            self._drag_pos = e.globalPosition().toPoint()-self.frameGeometry().topLeft()

    def mouseMoveEvent(self ,e ):
        if self._drag_pos and e.buttons()== Qt.MouseButton.LeftButton :
            self.move(e.globalPosition().toPoint()-self._drag_pos )

    def mouseReleaseEvent(self ,e ):
        self._drag_pos = None 




class SettingsPanel(QFrame ):
    def __init__(self ,parent = None ):
        super().__init__(parent )
        self.setFixedSize(280 ,490 )
        self.setStyleSheet("""
            QFrame {
                background: rgba(15, 15, 20, 0.98);
                border: 1px solid rgba(255, 255, 255, 0.08);
                border-radius: 12px;
            }
        """)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0,0,0,0)
        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea {border:none; background:transparent;} QScrollArea > QWidget > QWidget {background:transparent;} QScrollBar:vertical {background:#19191f; width:6px; border:none; margin:0;} QScrollBar::handle:vertical {background:#52525c; min-height:24px; border-radius:3px;} QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {height:0; border:none;} QComboBox {background:#202027; color:#d4d4d8; border:1px solid #44444f; border-radius:5px; padding:6px; min-height:20px; font-size:12px;} QComboBox QAbstractItemView {background:#202027; color:#d4d4d8; selection-background-color:#44444f;}")
        content = QWidget(); scroll.setWidget(content); outer.addWidget(scroll)
        l = QVBoxLayout(content)
        l.setContentsMargins(16 ,14 ,16 ,14 )
        l.setSpacing(12 )


        header = QHBoxLayout()
        header.setSpacing(8 )
        lbl_title = QLabel("Settings")
        lbl_title.setStyleSheet(
        "color: #e4e4e7; font-family: 'Segoe UI'; font-weight: 600; font-size: 11px;"
        "background: transparent; border: none;"
        )
        header.addWidget(lbl_title )
        header.addStretch()
        l.addLayout(header )


        sep = QFrame()
        sep.setFixedHeight(1 )
        sep.setStyleSheet("background: rgba(255, 255, 255, 0.08); border: none;")
        l.addWidget(sep )


        section = self._create_section("Terminal", "Text size and automatic scrolling")
        self.font_slider = InteractiveSlider(Qt.Orientation.Horizontal)
        self.font_slider.setRange(9, 18)
        self.font_slider.setValue(11)
        self.font_label = QLabel("Text size: 11 pt")
        self.font_label.setStyleSheet("color:#d4d4d8; background:transparent; border:none; font-size:12px;")
        self.font_slider.valueChanged.connect(lambda value: self.font_label.setText(f"Text size: {value} pt"))
        section.addWidget(self.font_label)
        section.addWidget(self.font_slider)
        self.follow_check = TickBox("Follow new output")
        self.follow_check.setChecked(True)
        self.follow_check.setStyleSheet("color:#d4d4d8; font-size:12px; background:transparent;")
        section.addWidget(self.follow_check)
        l.addLayout(section)

        self.history_combo = QComboBox(); self.history_combo.addItems(["250", "500", "1000", "2000"]); self.history_combo.setCurrentText("1000")
        history = self._create_section("History", "Maximum visible log lines")
        history.addWidget(self.history_combo); l.addLayout(history)
        self.timestamp_check = TickBox("Show log timestamps")
        self.background_check = TickBox("Video background"); self.background_check.setChecked(True)
        self.startup_check = TickBox("Startup sound"); self.startup_check.setChecked(True)
        for check in (self.timestamp_check, self.background_check, self.startup_check):
            check.setStyleSheet("color:#d4d4d8; font-size:12px; background:transparent;")
            l.addWidget(check)
        fps = self._create_section("Background frame rate", "Lower values reduce GUI rendering work")
        self.fps_combo = QComboBox(); self.fps_combo.addItems(["10", "15", "24", "30"]); self.fps_combo.setCurrentText("30")
        fps.addWidget(self.fps_combo); l.addLayout(fps)
        volume = self._create_section("Default volume", "Saved player volume")
        self.volume_slider = InteractiveSlider(Qt.Orientation.Horizontal); self.volume_slider.setRange(0,100); self.volume_slider.setValue(100)
        volume.addWidget(self.volume_slider); l.addLayout(volume)
        action_layout = QHBoxLayout()
        action_layout.setSpacing(8 )

        self.btn_clear = QPushButton("Clear Console")
        self.btn_clear.setFixedHeight(32 )
        self.btn_clear.setCursor(Qt.CursorShape.PointingHandCursor )
        self.btn_clear.setStyleSheet("""
            QPushButton {
                background: rgba(255, 255, 255, 0.05);
                color: #b8b8c0;
                border: 1px solid rgba(255, 255, 255, 0.08);
                border-radius: 6px;
                font-family: 'Segoe UI';
                font-size: 10px;
            }
            QPushButton:hover {
                background: rgba(255, 255, 255, 0.08);
                color: #a1a1aa;
            }
        """)

        self.btn_save = QPushButton("Save Settings")
        self.btn_save.setFixedHeight(32 )
        self.btn_save.setCursor(Qt.CursorShape.PointingHandCursor )
        self.btn_save.setStyleSheet("""
            QPushButton {
                background: #c0281e;
                color: #ffffff;
                border: none;
                border-radius: 6px;
                font-family: 'Segoe UI';
                font-size: 10px;
            }
            QPushButton:hover {
                background: #d43027;
            }
            QPushButton:pressed {
                background: #9b1f17;
            }
        """)

        action_layout.addWidget(self.btn_clear )
        action_layout.addWidget(self.btn_save )
        outer.addLayout(action_layout )
        action_layout.setContentsMargins(16,8,16,12)


        l.addStretch()

        self.hide()

    def _create_section(self ,title ,description ):
        """Helper to create a labeled section with description"""
        section = QVBoxLayout()
        section.setSpacing(8 )

        lbl = QLabel(title )
        lbl.setStyleSheet(
        "color: #ffffff; font-family: 'Segoe UI'; font-weight: 700; font-size: 12px;"
        "background: transparent; border: none; letter-spacing: 0.3px;"
        )
        section.addWidget(lbl )

        desc = QLabel(description )
        desc.setStyleSheet(
        "color: #d4d4d8; font-family: 'Segoe UI'; font-size: 10px;"
        "background: transparent; border: none; line-height: 1.5;"
        )
        desc.setWordWrap(True )
        section.addWidget(desc )

        return section 

    def _toggle_reconnect(self ):
        self._reconnect_enabled = not self._reconnect_enabled 
        self._update_reconnect_style()

    def _update_reconnect_style(self ):
        if self._reconnect_enabled :
            self.reconnect_mark.setText("✔")
            self.reconnect_check.setStyleSheet("""
                QFrame {
                    border: 1px solid rgba(255, 50, 50, 0.8);
                    border-radius: 3px;
                    background: rgba(192, 40, 30, 0.15);
                }
            """)
            self.reconnect_text.setStyleSheet("color: #ff4444; font-family: 'Segoe UI'; font-size: 11px; font-weight: 600; background: transparent; border: none;")
            self.reconnect_desc.setStyleSheet("color: #e4e4e7; font-family: 'Segoe UI'; font-size: 10px; background: transparent; border: none;")
        else :
            self.reconnect_mark.setText("")
            self.reconnect_check.setStyleSheet("""
                QFrame {
                    border: 1px solid rgba(255, 255, 255, 0.2);
                    border-radius: 3px;
                    background: rgba(0, 0, 0, 0.2);
                }
            """)
            self.reconnect_text.setStyleSheet("color: #d4d4d8; font-family: 'Segoe UI'; font-size: 11px; background: transparent; border: none;")
            self.reconnect_desc.setStyleSheet("color: #a1a1aa; font-family: 'Segoe UI'; font-size: 10px; background: transparent; border: none;")

    def _toggle_retry(self ):
        self._retry_enabled = not self._retry_enabled 
        self._update_retry_style()

    def _update_retry_style(self ):
        if self._retry_enabled :
            self.retry_mark.setText("✔")
            self.retry_check.setStyleSheet("""
                QFrame {
                    border: 1px solid rgba(255, 50, 50, 0.8);
                    border-radius: 3px;
                    background: rgba(192, 40, 30, 0.15);
                }
            """)
            self.retry_text.setStyleSheet("color: #ff4444; font-family: 'Segoe UI'; font-size: 11px; font-weight: 600; background: transparent; border: none;")
            self.retry_desc.setStyleSheet("color: #e4e4e7; font-family: 'Segoe UI'; font-size: 10px; background: transparent; border: none;")
        else :
            self.retry_mark.setText("")
            self.retry_check.setStyleSheet("""
                QFrame {
                    border: 1px solid rgba(255, 255, 255, 0.2);
                    border-radius: 3px;
                    background: rgba(0, 0, 0, 0.2);
                }
            """)
            self.retry_text.setStyleSheet("color: #d4d4d8; font-family: 'Segoe UI'; font-size: 11px; background: transparent; border: none;")
            self.retry_desc.setStyleSheet("color: #a1a1aa; font-family: 'Segoe UI'; font-size: 10px; background: transparent; border: none;")

    def is_reconnect_enabled(self ):
        return self._reconnect_enabled 

    def is_retry_enabled(self ):
        return self._retry_enabled 








WINDOW_WIDTH =1050 
WINDOW_HEIGHT =700 
TITLEBAR_HEIGHT =48 
TERMINAL_FONT_SZ =11 
ACCENT_RED ="#c0281e"
ACCENT_RED_DARK ="#8a1a12"

class SpammerMainWindow(QMainWindow ):
    def __init__(self ):
        super().__init__()
        self.setFixedSize(WINDOW_WIDTH ,WINDOW_HEIGHT )
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground )
        self.current_yt_url =''
        self._tmp_audio_path =''


        self.root_widget = QWidget(self )
        self.root_widget.setObjectName("root_widget")
        self.root_widget.setStyleSheet("""
            QWidget#root_widget {
                background: #0a0a0e;
                border: 1px solid #1a1a24;
                border-radius: 10px;
            }
        """)
        self.setCentralWidget(self.root_widget )


        self.vbg = VideoBackground(self.root_widget )
        self.vbg.setGeometry(0 ,0 ,WINDOW_WIDTH ,WINDOW_HEIGHT )


        self.video_sink = QVideoSink()
        self.video_sink.videoFrameChanged.connect(self._on_video_frame )
        self.player = QMediaPlayer()
        self.audio_out = QAudioOutput()
        self.player.setAudioOutput(self.audio_out )
        self.player.setVideoOutput(self.video_sink )
        self.player.errorOccurred.connect(self._on_media_error )
        self.player.mediaStatusChanged.connect(self._on_media_status )
        self.player.positionChanged.connect(self._on_position_changed )
        self.player.playbackStateChanged.connect(self._sync_player_state)


        self.bg_panel = QWidget(self.root_widget )
        self.bg_panel.setObjectName("bg")
        self.bg_panel.setGeometry(0 ,0 ,WINDOW_WIDTH ,WINDOW_HEIGHT )
        self._update_background(video_mode = False )

        main_layout = QVBoxLayout(self.bg_panel )
        main_layout.setContentsMargins(0 ,0 ,0 ,0 )
        main_layout.setSpacing(0 )


        self.titlebar = QWidget(self.bg_panel )
        self.titlebar.setFixedHeight(TITLEBAR_HEIGHT )
        self.titlebar.setStyleSheet("""
            background: #0d0d11;
            border-top-left-radius: 6px;
            border-top-right-radius: 6px;
            border-bottom: 1px solid #1a1a24;
        """)
        tbl = QHBoxLayout(self.titlebar )
        tbl.setContentsMargins(14 ,0 ,14 ,0 )
        tbl.setSpacing(6 )


        self.title_text = QLabel("NGL SPAMMER")
        self.title_text.setStyleSheet(
        "color: #e4e4e7;"
        " font-family: 'Segoe UI', Arial, sans-serif;"
        " font-size: 10px;"
        " font-weight: 600;"
        " letter-spacing: 1px;"
        " background: transparent;"
        )
        tbl.addWidget(self.title_text )


        tbl.addStretch()

        self.btn_yt = QPushButton("▶");self.btn_yt.setFixedSize(32 ,24 );self.btn_yt.setObjectName("yb")
        self.btn_settings = QPushButton("⚙");self.btn_settings.setFixedSize(32 ,24 );self.btn_settings.setObjectName("sb")
        self.btn_min = QPushButton("─");self.btn_min.setFixedSize(32 ,24 );self.btn_min.setObjectName("mb")
        self.btn_cls = QPushButton("✕");self.btn_cls.setFixedSize(32 ,24 );self.btn_cls.setObjectName("cb")

        self.setStyleSheet("""
            QPushButton#yb {
                color: #ffffff;
                background: rgba(255, 255, 255, 0.03);
                border: 1px solid rgba(255, 255, 255, 0.06);
                font-size: 10px;
                font-weight: 600;
                border-radius: 5px;
            }
            QPushButton#yb:hover {
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            QPushButton#sb {
                color: #ffffff;
                background: rgba(255, 255, 255, 0.03);
                border: 1px solid rgba(255, 255, 255, 0.06);
                font-size: 13px;
                border-radius: 5px;
            }
            QPushButton#sb:hover {
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            QPushButton#mb {
                color: #ffffff;
                background: rgba(255, 255, 255, 0.03);
                border: 1px solid rgba(255, 255, 255, 0.06);
                font-size: 14px;
                font-weight: 300;
                border-radius: 5px;
            }
            QPushButton#mb:hover {
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            QPushButton#cb {
                color: #ffffff;
                background: rgba(255, 255, 255, 0.03);
                border: 1px solid rgba(255, 255, 255, 0.06);
                font-size: 13px;
                border-radius: 5px;
            }
            QPushButton#cb:hover {
                background: #e81123;
                color: #ffffff;
                border: 1px solid #e81123;
            }
        """)

        self.btn_yt.setText("")
        self.btn_yt.setIcon(media_icon("play"))
        self.btn_yt.setIconSize(QSize(16,16))
        self.btn_yt.clicked.connect(self._toggle_yt_panel )
        self.btn_settings.clicked.connect(self._toggle_settings_panel )
        self.btn_min.clicked.connect(self.showMinimized )
        self.btn_cls.clicked.connect(self.close )


        self.btn_yt.setProperty("active",False )
        self.btn_settings.setProperty("active",False )

        tbl.addWidget(self.btn_yt )
        tbl.addSpacing(4 )
        tbl.addWidget(self.btn_settings )
        tbl.addSpacing(4 )
        tbl.addWidget(self.btn_min )
        tbl.addSpacing(4 )
        tbl.addWidget(self.btn_cls )
        main_layout.addWidget(self.titlebar )


        term_wrapper = QWidget()
        term_wrapper.setStyleSheet("background: transparent;")
        term_layout = QHBoxLayout(term_wrapper )
        term_layout.setContentsMargins(0 ,0 ,0 ,0 )
        term_layout.setSpacing(0 )

        self.terminal_output = QPlainTextEdit()
        self.terminal_output.setUndoRedoEnabled(False)
        self.terminal_output.setReadOnly(True )
        self.terminal_output.document().setMaximumBlockCount(150 )
        self.terminal_output.setStyleSheet("""
            QPlainTextEdit {
                background: transparent;
                color: #b8b8c0;
                border: none;
                padding: 14px 18px;
                line-height: 1.5;
                selection-background-color: rgba(192, 40, 30, 0.2);
            }
        """)
        self.terminal_output.setFont(QFont("Consolas",TERMINAL_FONT_SZ ))
        term_layout.addWidget(self.terminal_output )
        main_layout.addWidget(term_wrapper )


        self.lbl_sent = QLabel()
        self.lbl_errs = QLabel()
        self.lbl_status_bar = QLabel()
        self.lbl_status_bar.setMinimumWidth(290)
        status_row = QHBoxLayout()
        status_row.setContentsMargins(18, 4, 18, 4)
        status_row.setSpacing(16)
        for label in (self.lbl_sent, self.lbl_errs, self.lbl_status_bar):
            label.setStyleSheet("color:#b8b8c0; font-size:12px; background:transparent;")
            status_row.addWidget(label)
        status_row.addStretch()
        self.btn_stop = QPushButton("Stop")
        self.btn_reset = QPushButton("Reset")
        for button in (self.btn_stop, self.btn_reset):
            button.setStyleSheet("QPushButton {color:#d4d4d8; background:#15151b; border:1px solid #33333d; border-radius:4px; padding:5px 12px;} QPushButton:hover {background:#24242b;} QPushButton:focus {border:1px solid #b66b64;} QPushButton:disabled {color:#686872; border-color:#22222b;}")
            status_row.addWidget(button)
        self.btn_stop.clicked.connect(self._stop_backend)
        self.btn_reset.clicked.connect(self._reset_backend)
        main_layout.addLayout(status_row)


        input_wrapper = QWidget()
        input_wrapper.setFixedHeight(58 )
        input_wrapper.setStyleSheet("background: transparent; border-bottom-left-radius: 9px; border-bottom-right-radius: 9px;")
        input_wrap_layout = QHBoxLayout(input_wrapper )
        input_wrap_layout.setContentsMargins(16 ,8 ,16 ,12 )
        input_wrap_layout.setSpacing(8 )


        input_box = QFrame()
        input_box.setObjectName("input_box")
        input_box.setStyleSheet("""
            QFrame#input_box {
                background: #0b0b0f;
                border: 1px solid #1a1a24;
                border-radius: 6px;
            }
            QFrame#input_box:focus-within {
                border: 1px solid rgba(192, 40, 30, 0.4);
                background: #0d0d14;
            }
        """)
        box_layout = QHBoxLayout(input_box )
        box_layout.setContentsMargins(12 ,0 ,12 ,0 )
        box_layout.setSpacing(6 )

        prompt_lbl = QLabel(">")
        prompt_lbl.setStyleSheet("color: #c0281e; font-family: 'Consolas'; font-size: 12px; font-weight: 600; background: transparent;")
        box_layout.addWidget(prompt_lbl )

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Type command...")
        self.input_field.setStyleSheet("""
            QLineEdit {
                background: transparent;
                color: #ccccdd;
                border: none;
                font-size: 13px;
                font-family: 'Consolas';
                selection-background-color: rgba(192, 40, 30, 0.25);
            }
        """)
        self.input_field.returnPressed.connect(self._on_input_submitted )
        box_layout.addWidget(self.input_field )

        input_wrap_layout.addWidget(input_box )
        main_layout.addWidget(input_wrapper )


        self._stats_timer = QTimer()
        self._stats_timer.timeout.connect(self._refresh_stats )
        self._stats_timer.start(250)


        self.yt_panel = YoutubeController(
        self.root_widget ,
        on_load = self._start_yt_extraction ,
        on_playpause = self._toggle_playback ,
        on_stop = self._stop_video ,
        on_seek = self._seek_video ,
        on_volume = lambda v :self.audio_out.setVolume(v /100.0 ),
        )
        self.yt_panel.move(WINDOW_WIDTH-320, 56)


        self.settings_panel = SettingsPanel(self.root_widget )
        self.settings_panel.setFixedSize(300, 520)


        self.settings_panel.move(20 ,50 )

        self.settings_panel.btn_clear.clicked.connect(self._clear_terminal)
        self.settings_panel.btn_save.clicked.connect(self._save_gui_preferences)
        self.settings_panel.font_slider.valueChanged.connect(self._apply_font_size)
        self.settings_panel.history_combo.currentTextChanged.connect(lambda value: self.terminal_output.setMaximumBlockCount(int(value)))
        self.settings_panel.volume_slider.valueChanged.connect(self.yt_panel.vol_slider.setValue)
        self.yt_panel.vol_slider.valueChanged.connect(self.settings_panel.volume_slider.setValue)
        self.settings_panel.background_check.toggled.connect(self._apply_video_preference)

        self.vbg.lower()
        self.bg_panel.raise_()
        self.yt_panel.raise_()
        self.settings_panel.raise_()


        self.signals = TerminalSignals()
        self._log_buffer = deque(maxlen=5000)
        self._dropped_logs = 0
        self._log_timer = QTimer(self )
        self._log_timer.setInterval(50 )
        self._log_timer.timeout.connect(self._flush_log_buffer )
        
        self.terminal_output.document().setMaximumBlockCount(1000 )

        self.signals.print_html.connect(self._append_terminal_html )
        self.signals.request_input.connect(self._on_request_input )
        self.signals.clear_screen.connect(self._clear_terminal )

        self.backend = None
        self._closing = False
        self._restart_pending = False
        self._load_gui_preferences()
        self.btn_yt.setToolTip("YouTube player")
        self.btn_settings.setToolTip("Terminal settings")
        self.btn_stop.setToolTip("Stop the current session (Esc)")
        self.btn_reset.setToolTip("Start a new session (Ctrl+R)")
        QShortcut(QKeySequence("Ctrl+L"), self, activated=self._clear_terminal)
        QShortcut(QKeySequence("Ctrl+R"), self, activated=self._reset_backend)
        QShortcut(QKeySequence("Escape"), self, activated=self._stop_backend)
        self._refresh_stats() 

    def _clear_terminal(self):
        self._log_buffer.clear()
        self._dropped_logs = 0
        self.terminal_output.clear()


    def _append_terminal_html(self, text):
        if len(self._log_buffer) == self._log_buffer.maxlen:
            self._dropped_logs += 1
        if self.settings_panel.timestamp_check.isChecked() and '██' not in text:
            text = '<span style="color:#8e8e99">'+datetime.datetime.now().strftime('%H:%M:%S')+'</span> '+text
        self._log_buffer.append(text)
        if not self._log_timer.isActive():
            self._log_timer.start()


    def _flush_log_buffer(self):
        if not self._log_buffer:
            self._log_timer.stop()
            return
        bar = self.terminal_output.verticalScrollBar()
        follow = self.settings_panel.follow_check.isChecked() and bar.value() >= bar.maximum()-2
        position = bar.value()
        cursor = self.terminal_output.textCursor()
        entries = []
        if self._dropped_logs:
            entries.append(f'<span style="color:#c4a66a">{self._dropped_logs} older log entries omitted</span>')
            self._dropped_logs = 0
        for _ in range(min(150, len(self._log_buffer))):
            entries.append(self._log_buffer.popleft())
        batch = '</p><p>'.join(entries)
        batch = re.sub(r'<br\s*/?>', '</p><p>', batch, flags=re.IGNORECASE)
        self.terminal_output.appendHtml('<p>'+batch+'</p>')
        if follow:
            bar.setValue(bar.maximum())
        else:
            self.terminal_output.setTextCursor(cursor)
            bar.setValue(position)
        if not self._log_buffer:
            self._log_timer.stop()


    def _on_request_input(self, text):
        self._append_terminal_html(text)
        document = QTextDocument()
        document.setHtml(text)
        self.input_field.setPlaceholderText(document.toPlainText().strip())
        self.input_field.setFocus()
        self._refresh_stats()


    def _start_backend(self):
        if self._closing or (self.backend and self.backend.isRunning()):
            return
        self.backend = BackendWorker(self.signals)
        self.backend.finished.connect(self._backend_finished)
        self.backend.start()

    def _backend_finished(self):
        self._refresh_stats()
        self.input_field.setPlaceholderText("Session ended · Reset starts a new session")
        if self._restart_pending and not self._closing:
            self._restart_pending = False
            self._clear_terminal()
            self._start_backend()

    def _stop_backend(self):
        if self.backend and self.backend.isRunning():
            self.backend.stop()
            self.input_field.setPlaceholderText("Stopping…")
            self._refresh_stats()

    def _reset_backend(self):
        if self._closing:
            return
        if self.backend and self.backend.isRunning():
            self._restart_pending = True
            self._stop_backend()
        else:
            self._clear_terminal()
            self._start_backend()

    def _apply_font_size(self, size):
        font = self.terminal_output.font()
        font.setPointSize(size)
        self.terminal_output.setFont(font)

    def _load_gui_preferences(self):
        prefs = {}
        try:
            with open(preferences_path(), encoding="utf-8") as file:
                loaded = json.load(file)
            if isinstance(loaded, dict): prefs = loaded
        except (OSError, ValueError, TypeError):
            pass
        panel = self.settings_panel
        size = prefs.get("font_size", 11)
        panel.font_slider.setValue(size if type(size) is int and 9 <= size <= 18 else 11)
        panel.follow_check.setChecked(prefs.get("follow_output", True) is True)
        panel.timestamp_check.setChecked(prefs.get("timestamps", False) is True)
        panel.background_check.setChecked(prefs.get("video_background", True) is True)
        panel.startup_check.setChecked(prefs.get("startup_sound", True) is True)
        history = str(prefs.get("history_lines", 1000))
        panel.history_combo.setCurrentText(history if history in ("250","500","1000","2000") else "1000")
        fps = str(prefs.get("video_fps", 30))
        panel.fps_combo.setCurrentText(fps if fps in ("10","15","24","30") else "30")
        volume = prefs.get("volume", 100)
        panel.volume_slider.setValue(volume if type(volume) is int and 0 <= volume <= 100 else 100)
        self.yt_panel.vol_slider.setValue(panel.volume_slider.value())
        self.audio_out.setVolume(panel.volume_slider.value()/100)
        self.yt_panel.btn_loop.setChecked(prefs.get("repeat", True) is True)
        self.terminal_output.setMaximumBlockCount(int(panel.history_combo.currentText()))
        self._apply_font_size(panel.font_slider.value())

    def _apply_video_preference(self):
        active = self.settings_panel.background_check.isChecked() and not self.player.source().isEmpty()
        self._update_background(video_mode=active)
        self.vbg.setVisible(active)


    def _save_gui_preferences(self):
        panel = self.settings_panel
        prefs = {"font_size":panel.font_slider.value(), "follow_output":panel.follow_check.isChecked(),
            "history_lines":int(panel.history_combo.currentText()), "timestamps":panel.timestamp_check.isChecked(),
            "video_background":panel.background_check.isChecked(), "video_fps":int(panel.fps_combo.currentText()),
            "startup_sound":panel.startup_check.isChecked(), "volume":self.yt_panel.vol_slider.value(),
            "repeat":self.yt_panel.is_loop_enabled()}
        path = preferences_path()
        try:
            with open(path+".tmp", "w", encoding="utf-8") as file: json.dump(prefs, file, indent=2)
            os.replace(path+".tmp", path)
            self._append_terminal_html('<span style="color:#b8b8c0">Settings saved</span>')
        except OSError:
            self._append_terminal_html('<span style="color:#e38d86">Cannot save settings in this folder</span>')





    def _on_video_frame(self ,frame :QVideoFrame ):
        if frame.isValid() and self.isVisible() and not self.isMinimized() and self.settings_panel.background_check.isChecked():
            now = time.monotonic()
            if not hasattr(self ,'_last_frame_t'):
                self._last_frame_t =0 
            if now -self._last_frame_t <1 / int(self.settings_panel.fps_combo.currentText()):
                return 
            self._last_frame_t = now 
            img = frame.toImage()
            if not img.isNull():
                self.vbg.set_image(img )

    def _on_position_changed(self ,pos ):
        self.yt_panel.update_position(pos /1000 ,self.player.duration()/1000 )

    def _update_background(self ,video_mode = False ):
        if video_mode :
            s ="QWidget#bg { background: rgba(8, 8, 12, 180); border-radius: 9px; }"
        else :
            self.vbg.hide()
            p = resource_path("kokot.png")
            if os.path.exists(p ):
                s = f"QWidget#bg {{ border-image: url('{p }') 0 0 0 0 stretch stretch; border-radius: 9px; }}"
            else :
                s ="QWidget#bg { background: #08080c; border-radius: 9px; }"
        self.bg_panel.setStyleSheet(s )

    def _refresh_stats(self):
        running = bool(self.backend and self.backend.isRunning())
        waiting = bool(running and self.backend.waiting)
        state = "Waiting for input" if waiting else ("Running" if running else "Idle")
        if self._closing:
            state = "Closing"
        elif running and self.backend._stopping.is_set():
            state = "Stopping"
        self.lbl_sent.setText(f"Accepted: {actual_sent_total:,}")
        self.lbl_errs.setText(f"Errors: {errors_total:,}")
        elapsed = (session_finished_at if session_finished_at is not None else time.monotonic()) - session_started_at if session_started_at is not None else 0
        speed = actual_sent_total/elapsed if elapsed>0 else 0
        self.lbl_status_bar.setText(f"{state} · {speed:.2f} msg/s avg")
        self.btn_stop.setEnabled(running)
        self.btn_reset.setEnabled(not self._closing)


    def _toggle_yt_panel(self ):
        is_hidden = self.yt_panel.isHidden()

        if is_hidden :

            self.yt_panel.show()
            self.yt_panel.raise_()
            self.settings_panel.hide()


            self.btn_yt.setProperty("active",True )
            self.btn_settings.setProperty("active",False )
        else :

            self.yt_panel.hide()
            self.btn_yt.setProperty("active",False )


        self._update_titlebar_buttons()

    def _toggle_settings_panel(self ):
        is_hidden = self.settings_panel.isHidden()

        if is_hidden :

            self.settings_panel.show()
            self.settings_panel.raise_()
            self.yt_panel.hide()


            self.btn_settings.setProperty("active",True )
            self.btn_yt.setProperty("active",False )
        else :

            self.settings_panel.hide()
            self.btn_settings.setProperty("active",False )


        self._update_titlebar_buttons()

    def _update_titlebar_buttons(self ):
        """Update title bar button styles based on active state"""

        if self.btn_yt.property("active"):
            self.btn_yt.setStyleSheet("""
                QPushButton#yb {
                    background: #ff0000;
                    color: #ffffff;
                    border: none;
                    font-size: 10px;
                    font-weight: 600;
                    border-radius: 5px;
                }
                QPushButton#yb:hover {
                    background: #cc0000;
                }
            """)
        else :
            self.btn_yt.setStyleSheet("""
                QPushButton#yb {
                    background: rgba(255, 255, 255, 0.03);
                    color: #ffffff;
                    border: 1px solid rgba(255, 255, 255, 0.06);
                    font-size: 10px;
                    font-weight: 600;
                    border-radius: 5px;
                }
                QPushButton#yb:hover {
                    background: rgba(255, 255, 255, 0.08);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                }
            """)


        if self.btn_settings.property("active"):
            self.btn_settings.setStyleSheet("""
                QPushButton#sb {
                    background: #c0281e;
                    color: #ffffff;
                    border: none;
                    font-size: 13px;
                    border-radius: 5px;
                }
                QPushButton#sb:hover {
                    background: #d43027;
                }
            """)
        else :
            self.btn_settings.setStyleSheet("""
                QPushButton#sb {
                    color: #ffffff;
                    background: rgba(255, 255, 255, 0.03);
                    border: 1px solid rgba(255, 255, 255, 0.06);
                    font-size: 13px;
                    border-radius: 5px;
                }
                QPushButton#sb:hover {
                    background: rgba(255, 255, 255, 0.08);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                }
            """)

    def _start_yt_extraction(self, url):
        previous = getattr(self, "extractor", None)
        if previous and previous.isRunning():
            self.yt_panel.lbl_status.setText("Download in progress")
            return
        self._media_generation = getattr(self, "_media_generation", 0) + 1
        generation = self._media_generation
        self.current_yt_url = url
        self._media_error = ""
        self.yt_panel.lbl_status.setToolTip("")
        self.yt_panel.lbl_status.setText("Loading…")
        self.yt_panel.update_download_progress(0)
        self.extractor = YoutubeExtractor(url)
        self.extractor.failed.connect(lambda message: self._remember_media_error(message, generation))
        self.extractor.progress_update.connect(lambda value: self.yt_panel.update_download_progress(value) if generation == self._media_generation else None)
        self.extractor.finished.connect(lambda path, source, thumb: self._on_extraction_done(path, source, thumb, generation))
        self.extractor.start()

    def _remember_media_error(self, message, generation):
        if generation == getattr(self, "_media_generation", 0):
            self._media_error = message

    def _on_extraction_done(self, local_path, yt_url, thumb_url, generation=None):
        if self._closing or (generation is not None and generation != getattr(self, "_media_generation", 0)):
            if local_path:
                try:
                    os.remove(local_path)
                    directory = os.path.dirname(local_path)
                    if os.path.basename(directory).startswith("nullnode_yt_"):
                        import shutil
                        shutil.rmtree(directory, ignore_errors=True)
                except OSError:
                    pass
            return
        self.current_yt_url = yt_url 
        if local_path and os.path.exists(local_path ):
            self._cleanup_media()
            self._tmp_audio_path = local_path 
            self.yt_panel.lbl_status.setText("Playing")
            self.yt_panel._loaded_url = yt_url
            self.yt_panel.dl_progress_bar.hide()
            self.player.setSource(QUrl.fromLocalFile(local_path ))
            self._apply_video_preference()
            self.vbg.lower()
            self.bg_panel.raise_()
            self.yt_panel.raise_()
            self.player.play()
            self.yt_panel._loaded_url = yt_url 
        else :
            self.yt_panel.lbl_status.setText("Load failed")
            self.yt_panel.lbl_status.setToolTip(getattr(self, "_media_error", ""))
            if getattr(self, "_media_error", ""):
                self._append_terminal_html('<span style="color:#e38d86">YouTube: '+html.escape(self._media_error)+'</span>')
            self.yt_panel.dl_progress_bar.hide()
            self.yt_panel._loaded_url = ""

    def _sync_player_state(self, state):
        self.yt_panel.set_playing(state == QMediaPlayer.PlaybackState.PlayingState)
        if state == QMediaPlayer.PlaybackState.PlayingState: self.yt_panel.lbl_status.setText("Playing · audio" if getattr(getattr(self,"extractor",None),"audio_only",False) else "Playing")
        elif state == QMediaPlayer.PlaybackState.PausedState: self.yt_panel.lbl_status.setText("Paused")

    def _toggle_playback(self ):
        if self.player.playbackState()== QMediaPlayer.PlaybackState.PlayingState :
            self.player.pause()
            self.yt_panel.set_playing(False)
        else :
            self.player.play()

    def _stop_video(self ):
        self._media_generation = getattr(self, "_media_generation", 0) + 1
        extractor = getattr(self, "extractor", None)
        if extractor:
            extractor.requestInterruption()
        self.player.stop()
        self._update_background(video_mode = False )
        self.yt_panel.set_playing(False)
        self.yt_panel.lbl_status.setText("Stopped")
        self.yt_panel.dl_progress_bar.hide()
        self.yt_panel.update_position(0,0)
        self.yt_panel._loaded_url =''
        self._cleanup_media()

    def _cleanup_media(self ):
        self.player.setSource(QUrl())
        self.player.stop()
        if self._tmp_audio_path and os.path.exists(self._tmp_audio_path ):
            try :
                os.remove(self._tmp_audio_path )
                directory = os.path.dirname(self._tmp_audio_path)
                if os.path.basename(directory).startswith("nullnode_yt_"):
                    import shutil
                    shutil.rmtree(directory, ignore_errors=True)
            except Exception :
                pass 
        self._tmp_audio_path =''

    def _on_media_status(self ,status ):
        if status == QMediaPlayer.MediaStatus.EndOfMedia :
            if self.yt_panel.is_loop_enabled():
                self.player.setPosition(0 )
                self.player.play()
            else :
                self._stop_video()
                self.yt_panel.lbl_status.setText("Finished")
        elif status == QMediaPlayer.MediaStatus.InvalidMedia :
            self.yt_panel.lbl_status.setText("Load failed")
            self.yt_panel.lbl_status.setToolTip(getattr(self, "_media_error", ""))
            if getattr(self, "_media_error", ""):
                self._append_terminal_html('<span style="color:#e38d86">YouTube: '+html.escape(self._media_error)+'</span>')
            self.yt_panel.dl_progress_bar.hide()
            self.yt_panel._loaded_url = ""

    def _seek_video(self ,ratio ):
        self.player.setPosition(int(self.player.duration()*ratio ))

    def _on_media_error(self ,err ,err_str ):
        if err_str :
            self.yt_panel.lbl_status.setText("Playback failed")
            self.yt_panel.set_playing(False)



    def _on_input_submitted(self):
        text = self.input_field.text().strip()
        self.input_field.clear()
        if text.lower() == "reset":
            self._reset_backend()
        elif text.lower() in ("stop", "cancel"):
            self._stop_backend()
        elif self.backend and self.backend.waiting:
            self._append_terminal_html('<span style="color:#b8b8c0">'+html.escape(text or '[empty]')+'</span>')
            self.backend.send_input(text)
        self._refresh_stats()




    def mousePressEvent(self ,e ):
        if e.button()== Qt.MouseButton.LeftButton :
            self._drag_pos = e.globalPosition().toPoint()-self.frameGeometry().topLeft()
            self.setWindowOpacity(0.85 )

    def mouseMoveEvent(self ,e ):
        if getattr(self ,"_drag_pos",None )is not None and e.buttons()== Qt.MouseButton.LeftButton :
            self.move(e.globalPosition().toPoint()-self._drag_pos )

    def mouseReleaseEvent(self ,e ):
        if e.button()== Qt.MouseButton.LeftButton :
            self._drag_pos = None 
            self.setWindowOpacity(1.0 )

    def closeEvent(self, event):
        if not self._closing:
            self._closing = True
            self.player.stop()
            self._stop_backend()
            extractor = getattr(self, "extractor", None)
            if extractor:
                extractor.requestInterruption()
        extractor = getattr(self, "extractor", None)
        if (self.backend and self.backend.isRunning()) or (extractor and extractor.isRunning()):
            event.ignore()
            QTimer.singleShot(100, self.close)
            return
        self._stats_timer.stop()
        self._log_timer.stop()
        self._cleanup_media()
        event.accept()

















if __name__ =="__main__":
    app = QApplication(sys.argv )

    def open_main():
        win = SpammerMainWindow()
        app._main_win = win
        win.show()
        win._start_backend()

    boot_win = TerminalBootWindow()
    boot_win.boot_done.connect(open_main)
    boot_win.start()

    sys.exit(app.exec())