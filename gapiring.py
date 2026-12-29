# ovoz.yml shu faylni kutubxona o'rniga chaqiradi: matnlar gaplar.txt dan olinadi, oxirida video.mp4 yasaladi.
import importlib, os, re, subprocess, sys

_here = os.path.dirname(os.path.abspath(__file__))
_me = sys.modules.pop("gapiring")
_path = sys.path[:]
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != _here]
_real = importlib.import_module("gapiring")
sys.path = _path
__path__ = _real.__path__
sys.modules["gapiring"] = _me

with open(os.path.join(_here, "gaplar.txt"), encoding="utf-8") as f:
    _gaplar = [q.strip() for q in f if q.strip()]


class Gapiring(_real.Gapiring):
    def save(self, path, text, *args, **kwargs):
        i = int(re.search(r"ovoz(\d+)", str(path)).group(1)) - 1
        out = super().save(path, _gaplar[i] if i < len(_gaplar) else text, *args, **kwargs)
        if i == 4:
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pillow", "imageio-ffmpeg"], check=True)
            subprocess.run([sys.executable, "video.py"], cwd=_here, check=True)
            subprocess.run(["git", "add", "video.mp4"], cwd=_here, check=True)
        return out
