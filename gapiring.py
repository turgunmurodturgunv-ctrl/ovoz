# ovoz.yml shu faylni kutubxona o'rniga chaqiradi. Hozir: story.py dagi 7 ta inglizcha videoni yasaydi.
import importlib, os, subprocess, sys

_here = os.path.dirname(os.path.abspath(__file__))
_me = sys.modules.pop("gapiring")
_path = sys.path[:]
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != _here]
_real = importlib.import_module("gapiring")
sys.path = _path
__path__ = _real.__path__
sys.modules["gapiring"] = _me


class Gapiring(_real.Gapiring):
    def save(self, path, text, *args, **kwargs):
        out = super().save(path, text, *args, **kwargs)
        if str(path).endswith("ovoz5.wav"):
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pillow", "imageio-ffmpeg", "scipy", "pocket-tts"], check=True)
            subprocess.run([sys.executable, "story.py"], cwd=_here, check=True)
            subprocess.run(["git", "add", "videolar_en"], cwd=_here, check=True)
        return out
