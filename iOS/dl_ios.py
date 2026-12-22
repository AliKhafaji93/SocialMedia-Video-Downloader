import os
import sys
import shutil
import subprocess
from urllib.parse import urlparse

DOCS = os.path.expanduser("~/Documents")
OUT_DIR = os.path.join(DOCS, "dl_out")
ERR_FILE = os.path.join(DOCS, "dl_err.txt")

os.makedirs(OUT_DIR, exist_ok=True)


def log_err(msg: str) -> None:
    try:
        with open(ERR_FILE, "w", encoding="utf-8") as f:
            f.write(msg.strip() + "\n")
    except Exception:
        pass


def clean_out_dir() -> None:
    for name in os.listdir(OUT_DIR):
        target = os.path.join(OUT_DIR, name)
        try:
            if os.path.isfile(target) or os.path.islink(target):
                os.remove(target)
            else:
                shutil.rmtree(target)
        except Exception:
            pass


def detect_site(url: str) -> str:
    host = urlparse(url).netloc.lower()
    if "youtu" in host:
        return "YouTube"
    if "instagram" in host:
        return "Instagram"
    if "tiktok" in host:
        return "TikTok"
    if "facebook" in host or "fb.watch" in host:
        return "Facebook"
    if "twitter" in host or "x.com" in host:
        return "X"
    return "Web"


if len(sys.argv) < 2:
    msg = "ERR: No URL or command provided."
    log_err(msg)
    print(msg)
    sys.exit(1)

if sys.argv[1] == "clean":
    clean_out_dir()
    print("OK: dl_out cleaned")
    sys.exit(0)

if sys.argv[1] == "update":
    res = subprocess.run(
        [sys.executable, "-m", "pip", "install", "-U", "yt-dlp"],
        text=True,
        capture_output=True,
    )
    output = (res.stdout or res.stderr).strip()
    if res.returncode != 0:
        log_err("ERR: " + output[-300:])
        print("ERR: " + output[-300:])
        sys.exit(1)
    print("OK: yt-dlp updated")
    sys.exit(0)

url = sys.argv[1].strip()
mode = sys.argv[2].strip() if len(sys.argv) > 2 else "formats"
site = detect_site(url)

if mode == "formats":
    res = subprocess.run(
        ["yt-dlp", "-F", "--no-warnings", "--no-playlist", url],
        text=True,
        capture_output=True,
    )
    if res.returncode != 0:
        err = (res.stderr or res.stdout).strip()[-300:]
        log_err("ERR: " + err)
        print("ERR: " + err)
        sys.exit(1)

    print(f"original|[{site}] Original File (No Conversion)")
    print(f"audio_m4a|[{site}] Audio Only (M4A)")

    seen = set()
    for line in res.stdout.splitlines():
        line = line.strip()
        if not line or not line[0].isdigit():
            continue
        if "audio only" in line.lower():
            continue

        parts = line.split()
        fmt_id = parts[0]
        ext = parts[1].upper() if len(parts) > 1 else "MP4"

        res_label = ""
        for token in parts[2:]:
            if "x" in token and token.replace("x", "").isdigit():
                res_label = token
                break
            if token.endswith("p") and token[:-1].isdigit():
                res_label = token
                break

        if res_label and res_label not in seen:
            seen.add(res_label)
            print(f"{fmt_id}|[{site}] Video {ext} - {res_label}")
        elif not res_label and len(seen) < 3:
            key = f"{ext}_{fmt_id}"
            if key not in seen:
                seen.add(key)
                print(f"{fmt_id}|[{site}] Video {ext} (ID {fmt_id})")
    sys.exit(0)

clean_out_dir()

out_template = os.path.join(OUT_DIR, "%(title).80s.%(ext)s")
cmd = ["yt-dlp", "--no-warnings", "--no-playlist", "-N", "4", "-o", out_template]

if mode == "original":
    cmd += ["-f", "b[ext=mp4]/b/bv*+ba/best"]
elif mode == "audio_m4a":
    cmd += ["-f", "ba[ext=m4a]/ba/bestaudio/best"]
else:
    cmd += ["-f", f"{mode}/b[ext=mp4]/b/best"]

cmd.append(url)
res = subprocess.run(cmd, text=True, capture_output=True)
if res.returncode != 0:
    err = (res.stderr or res.stdout).strip()[-300:]
    log_err("ERR: " + err)
    print("ERR: " + err)
    sys.exit(1)

files = sorted(os.listdir(OUT_DIR))
print("OK:" + (files[0] if files else "Done"))