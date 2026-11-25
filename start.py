#!/usr/bin/env python3
"""One-click launcher for NyayaSetu: installs what's missing, starts the server, opens the browser."""
import importlib.util, os, subprocess, sys, threading, time, traceback, webbrowser
from pathlib import Path

# Windows defaults to cp1252, which breaks Hindi/Kannada text: re-launch this script in UTF-8 mode.
os.environ["PYTHONUTF8"] = "1"; os.environ["PYTHONIOENCODING"] = "utf-8"
if not sys.flags.utf8_mode:
    sys.exit(subprocess.call([sys.executable, "-X", "utf8", os.path.abspath(__file__)] + sys.argv[1:]))

ROOT = Path(__file__).resolve().parent
APP = ROOT / "app"
PORT = int(os.environ.get("PORT", 8000))
PIP = [sys.executable, "-m", "pip", "install", "-q", "--disable-pip-version-check"]


def pick_port(start):
    import socket
    for p in range(start, start + 30):
        with socket.socket() as sk:
            sk.settimeout(.3)
            if sk.connect_ex(("127.0.0.1", p)) != 0:
                return p
    return start


def say(m): print(f"\n[NyayaSetu] {m}", flush=True)


def have(mod): return importlib.util.find_spec(mod) is not None


def ensure_python_deps():
    need = {"fastapi": "fastapi", "uvicorn": "uvicorn", "sklearn": "scikit-learn", "joblib": "joblib", "numpy": "numpy",
            "onnxruntime": "onnxruntime", "sentencepiece": "sentencepiece", "huggingface_hub": "huggingface_hub",
            "playwright": "playwright", "pypdf": "pypdf"}
    missing = [pkg for mod, pkg in need.items() if not have(mod)]
    if missing:
        say("Installing Python packages (first run only): " + ", ".join(missing))
        subprocess.check_call(PIP + missing)


def ensure_encoder():
    d = APP / "encoder"
    if (d / "model_quantized.onnx").exists() and (d / "sentencepiece.bpe.model").exists():
        return
    say("Downloading the multilingual language model (~120 MB, first run only)...")
    from huggingface_hub import hf_hub_download
    import shutil
    d.mkdir(exist_ok=True)
    for f in ("onnx/model_quantized.onnx", "sentencepiece.bpe.model"):
        shutil.copy(hf_hub_download("Xenova/multilingual-e5-small", f), d / f.split("/")[-1])


def ensure_model():
    """Use the shipped model.joblib; if it can't be loaded (different scikit-learn version), retrain."""
    mp = APP / "model.joblib"
    if mp.exists():
        r = subprocess.run([sys.executable, "-c", "import joblib,sys;joblib.load(sys.argv[1])", str(mp)], capture_output=True)
        if r.returncode == 0:
            return
        say("Saved model is incompatible with this machine's scikit-learn - retraining (a few minutes)...")
    else:
        say("Training the classifier (a few minutes, first run only)...")
    subprocess.check_call([sys.executable, "train.py"], cwd=APP)


def ensure_browser():
    """PDF needs Chromium/Chrome/Edge. Use whatever is installed; otherwise download Playwright's Chromium."""
    probe = ("from playwright.sync_api import sync_playwright\n"
             "with sync_playwright() as p:\n"
             "    for kw in ({}, {'channel':'chrome'}, {'channel':'msedge'}, {'executable_path':'/opt/pw-browsers/chromium'}):\n"
             "        try: p.chromium.launch(**kw).close(); raise SystemExit(0)\n"
             "        except SystemExit: raise\n"
             "        except Exception: pass\n"
             "raise SystemExit(1)\n")
    if subprocess.run([sys.executable, "-c", probe], capture_output=True).returncode == 0:
        return
    say("Installing a browser for PDF export (first run only, ~150 MB)...")
    subprocess.call([sys.executable, "-m", "playwright", "install", "chromium"])


def open_when_ready(url):
    import urllib.request
    for _ in range(120):
        try:
            urllib.request.urlopen(url + "/api/meta", timeout=1); break
        except Exception:
            time.sleep(1)
    say(f"Ready -> {url}   (press Ctrl+C in this window to stop)")
    if not os.environ.get("NO_BROWSER"):
        webbrowser.open(url)


def main():
    say("Starting NyayaSetu...")
    global PORT
    free = pick_port(PORT)
    if free != PORT:
        say(f"Port {PORT} is already in use (an older NyayaSetu window may still be open). Using port {free} instead - close the old black window to avoid confusion.")
        PORT = free
    ensure_python_deps(); ensure_encoder(); ensure_model(); ensure_browser()
    os.chdir(APP); sys.path.insert(0, str(APP))
    import uvicorn
    threading.Thread(target=open_when_ready, args=(f"http://localhost:{PORT}",), daemon=True).start()
    uvicorn.run("main:app", host="127.0.0.1", port=PORT, log_level="warning")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        traceback.print_exc()
        print("\n[NyayaSetu] Could not start:", e)
        input("Press Enter to close...")
