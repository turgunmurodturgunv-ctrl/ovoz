# ovoz.yml shu faylni kutubxona o'rniga chaqiradi. Hozir faqat sayt videosi qayta yasaladi.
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
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pillow", "imageio-ffmpeg"], check=True)
            sys.path.insert(0, _here)
            import hafta
            hafta.V = [d for d in hafta.V if d[0] == "sayt"]
            hafta.CODE = hafta.CODE.replace("'Telegram yechim'", "'Sayt namunasi'")
            base = super().save
            hafta.run(lambda p, g: base(p, g, voice="m1", role="assistant", manner="warm"))
            subprocess.run(["git", "add", "videolar"], cwd=_here, check=True)
        return out
