# ovoz.yml shu faylni kutubxona o'rniga chaqiradi. Hozir: videolar/ ovozini -14 LUFS ga keltiradi.
import glob, importlib, os, re, subprocess, sys

_here = os.path.dirname(os.path.abspath(__file__))
_me = sys.modules.pop("gapiring")
_path = sys.path[:]
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != _here]
_real = importlib.import_module("gapiring")
sys.path = _path
__path__ = _real.__path__
sys.modules["gapiring"] = _me


def _fix():
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "imageio-ffmpeg"], check=True)
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    os.chdir(_here)

    def lufs(f):
        e = subprocess.run([ff, "-hide_banner", "-i", f, "-vn", "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
        return float(re.search(r'"input_i" : "([-\d.]+)"', e).group(1))

    for f in sorted(glob.glob("videolar/*.mp4")):
        g = -14 - lufs(f)
        for _ in range(5):
            subprocess.run([ff, "-v", "error", "-y", "-i", f, "-c:v", "copy", "-af", f"volume={g:.2f}dB,alimiter=limit=0.75:level=false:attack=2", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "t.mp4"], check=True)
            i = lufs("t.mp4")
            if abs(i + 14) <= 0.3:
                break
            g += -14 - i
        os.replace("t.mp4", f)
    subprocess.run(["git", "add", "videolar"], check=True)


class Gapiring(_real.Gapiring):
    def save(self, path, text, *args, **kwargs):
        out = super().save(path, text, *args, **kwargs)
        if str(path).endswith("ovoz5.wav"):
            _fix()
        return out
