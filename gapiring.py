# ovoz.yml shu faylni kutubxona o'rniga chaqiradi. Hozir: story.py ni alohida muhitda ishga tushiradi.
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
            py = "/tmp/tts/bin/python"
            env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
            cmds = (
                [sys.executable, "-m", "venv", "/tmp/tts"],
                [py, "-m", "pip", "install", "-q", "torch", "--index-url", "https://download.pytorch.org/whl/cpu"],
                [py, "-m", "pip", "install", "-q", "pocket-tts", "tokenizers<0.22", "pillow", "imageio-ffmpeg", "scipy"],
                [py, "story.py"],
            )
            with open(os.path.join(_here, "build.log"), "w") as log:
                for cmd in cmds:
                    code = subprocess.run(cmd, cwd=_here, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=720).returncode
                    log.write(f"\nEXIT {code}\n"); log.flush()
                    if code:
                        break
            subprocess.run(["git", "add", "build.log"], cwd=_here)
            if os.path.isdir(os.path.join(_here, "videolar_en")):
                subprocess.run(["git", "add", "videolar_en"], cwd=_here)
        return out
