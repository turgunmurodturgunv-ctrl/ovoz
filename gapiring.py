# ovoz.yml shu faylni kutubxona o'rniga chaqiradi: matnlar gaplar.txt dan olinadi.
import importlib, os, re, sys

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
        return super().save(path, _gaplar[i] if i < len(_gaplar) else text, *args, **kwargs)
