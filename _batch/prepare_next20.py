"""Download next 20 Mayankshah Shorts (#11-#30): HLS MP4 video, thumbnails, 16k WAV, MP3, 1fps OCR."""
import sys, os, json, re, time, glob, subprocess, traceback, urllib.request
from concurrent.futures import ProcessPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FF = r"C:\ffmpeg\bin\ffmpeg.exe"
os.environ["PATH"] = os.path.dirname(sys.executable) + os.pathsep + os.environ["PATH"]

def log(*a):
    print(time.strftime("%H:%M:%S "), *a, flush=True)

def ff(*args):
    subprocess.run([FF, "-loglevel", "error", "-y", *args], check=True)

_OCR = None
def ocr_file(f):
    global _OCR
    if _OCR is None:
        from rapidocr_onnxruntime import RapidOCR
        _OCR = RapidOCR(intra_op_num_threads=2)
    import cv2, numpy as np
    r, _ = _OCR(cv2.imdecode(np.fromfile(f, np.uint8), cv2.IMREAD_COLOR))
    lines = [(int(b[0][1]), t) for b, t, c in (r or []) if float(c) >= 0.78 and len(t.strip()) > 1]
    return [t for _, t in sorted(lines)]

def clean_display_title(raw_title):
    t = re.sub(r'(\s+#\S+)+\s*$', '', raw_title or '').strip()
    return t or raw_title

def safe_folder_name(rank, display_title):
    # Remove emojis & Windows-forbidden chars, keep ASCII-friendly clean readable title
    s = re.sub(r'[<>:"/\\|?*\r\n]', '', display_title)
    s = re.sub(r"[\u2018\u2019'`“”]", "", s)
    # Strip emoji / symbol blocks while preserving ASCII letters, digits, spaces, hyphens, &, $, %, +
    s = re.sub(r'[^\x20-\x7E]', '', s)
    s = re.sub(r'[.,!]+', '', s)
    s = re.sub(r'\s+', ' ', s).strip().rstrip('.')
    if len(s) > 60:
        s = s[:60].rsplit(' ', 1)[0].strip()
    return f"{rank:02d} - {s}"

def process_one(v, pool):
    import yt_dlp, cv2, numpy as np
    W = os.path.join(ROOT, v["folder"], "_work")
    M = os.path.join(W, "media")
    VID_DIR = os.path.join(ROOT, "videos")
    THM_DIR = os.path.join(ROOT, "thumbnails")
    os.makedirs(M, exist_ok=True)
    os.makedirs(VID_DIR, exist_ok=True)
    os.makedirs(THM_DIR, exist_ok=True)

    mp4_path = os.path.join(VID_DIR, f"{v['folder']}.mp4")
    thumb_path = os.path.join(THM_DIR, f"{v['rank']:02d}.jpg")
    ready_flag = os.path.join(W, "ready.flag")

    if os.path.exists(ready_flag) and os.path.exists(mp4_path):
        log(f"SKIP #{v['rank']:02d} (ready)", v["folder"])
        return json.load(open(os.path.join(W, "meta.json"), encoding="utf-8"))

    url = f"https://www.youtube.com/shorts/{v['id']}"
    base = dict(quiet=True, no_warnings=True, noprogress=True, sleep_interval_requests=1)

    t0 = time.time()
    with yt_dlp.YoutubeDL(base) as y:
        info = y.extract_info(url, download=False)

    keep = {k: info.get(k) for k in [
        "id", "title", "channel", "uploader", "upload_date", "duration",
        "view_count", "like_count", "comment_count", "description",
        "chapters", "tags", "channel_follower_count", "webpage_url", "thumbnail"
    ]}
    keep["rank"] = v["rank"]
    keep["folder"] = v["folder"]
    keep["display_title"] = clean_display_title(info.get("title", ""))
    keep["video_rel"] = f"videos/{v['folder']}.mp4"
    keep["thumb_rel"] = f"thumbnails/{v['rank']:02d}.jpg"
    keep["manual_subs"] = list((info.get("subtitles") or {}).keys())
    keep["auto_subs_langs"] = [k for k in (info.get("automatic_captions") or {}).keys() if k.startswith(("hi", "en"))]
    keep["fetched"] = time.strftime("%Y-%m-%d %H:%M")
    json.dump(keep, open(os.path.join(W, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    if not os.path.exists(mp4_path):
        tmp_base = os.path.join(M, "dl_video")
        for f in glob.glob(tmp_base + ".*"):
            try: os.remove(f)
            except OSError: pass
        strategies = [
            {"format": "232+234/231+234/270+234/bv*[protocol=m3u8_native][vcodec^=avc1]+ba[protocol=m3u8_native]"},
            {"format": "bv*[vcodec^=avc1][width<=1080]+ba[acodec^=mp4a]/b[ext=mp4]/bv*+ba/b"},
            {"format": "bv*[width<=1080]+ba/b", "extractor_args": {"youtube": {"player_client": ["android_vr", "web"]}}},
        ]
        last_err = None
        for idx, strat in enumerate(strategies):
            try:
                ydl_vid = {
                    **base, **strat,
                    "merge_output_format": "mp4",
                    "outtmpl": tmp_base + ".%(ext)s",
                    "ffmpeg_location": os.path.dirname(FF),
                }
                with yt_dlp.YoutubeDL(ydl_vid) as y:
                    y.download([url])
                last_err = None
                break
            except Exception as e:
                last_err = e
                log(f"dl strat {idx+1} fail {v['id']}: {str(e)[:90]}")
                for f in glob.glob(tmp_base + ".*"):
                    try: os.remove(f)
                    except OSError: pass
                time.sleep(1.5)
        if last_err:
            raise last_err
        dl_files = [f for f in glob.glob(tmp_base + ".*") if not f.endswith(".part")]
        src_vid = dl_files[0]
        probe = subprocess.check_output([
            os.path.join(os.path.dirname(FF), "ffprobe.exe"),
            "-v", "error", "-show_entries", "stream=codec_name",
            "-of", "csv=p=0", src_vid
        ], text=True).strip().splitlines()
        if "h264" in probe and "aac" in probe and src_vid.endswith(".mp4"):
            os.replace(src_vid, mp4_path)
        else:
            ff("-i", src_vid, "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", mp4_path)
            os.remove(src_vid)

    if not os.path.exists(thumb_path):
        turl = info.get("thumbnail") or f"https://i.ytimg.com/vi/{v['id']}/oar2.jpg"
        raw_thumb = os.path.join(M, "thumb_raw")
        try:
            urllib.request.urlretrieve(turl, raw_thumb)
            ff("-i", raw_thumb, "-q:v", "2", thumb_path)
            os.remove(raw_thumb)
        except Exception:
            ff("-ss", "2", "-i", mp4_path, "-vframes", "1", "-q:v", "2", thumb_path)

    wav16 = os.path.join(M, "audio16k.wav")
    mp3_path = os.path.join(M, "audio.mp3")
    if not os.path.exists(wav16):
        ff("-i", mp4_path, "-vn", "-ar", "16000", "-ac", "1", wav16)
    if not os.path.exists(mp3_path):
        ff("-i", mp4_path, "-vn", "-ac", "1", "-b:a", "64k", mp3_path)

    # 1fps OCR of on-screen text / burned-in captions
    ocr_json = os.path.join(W, "ocr.json")
    if not os.path.exists(ocr_json):
        FR = os.path.join(W, "frames_ocr")
        if os.path.exists(FR):
            for f in glob.glob(os.path.join(FR, "*")):
                try: os.remove(f)
                except OSError: pass
        os.makedirs(FR, exist_ok=True)
        ff("-i", mp4_path, "-vf", "fps=1,scale=540:-1", os.path.join(FR, "f_%04d.png"))
        files = sorted(glob.glob(os.path.join(FR, "f_*.png")))
        keep_idx, last = [], None
        for i, f in enumerate(files):
            g = cv2.resize(cv2.imdecode(np.fromfile(f, np.uint8), cv2.IMREAD_GRAYSCALE), (54, 96)).astype(np.float32)
            if last is None or np.abs(g - last).mean() > 1.8:
                keep_idx.append(i)
                last = g
        res = dict(zip(keep_idx, pool.map(ocr_file, [files[i] for i in keep_idx])))
        timeline, prev = [], []
        for i in range(len(files)):
            prev = res.get(i, prev)
            timeline.append({"t": float(i), "lines": prev})
        for f in files:
            os.remove(f)
        os.rmdir(FR)
        json.dump(timeline, open(ocr_json, "w", encoding="utf-8"), ensure_ascii=False)

    open(ready_flag, "w").write("ok")
    log(f"OK #{v['rank']:02d}", v["id"], f"{keep['view_count']:,} views", f"{keep['duration']}s", f"({time.time()-t0:.1f}s)")
    time.sleep(1.0)
    return keep

if __name__ == "__main__":
    top10 = json.load(open(os.path.join(ROOT, "_batch", "top10.json"), encoding="utf-8"))
    cands = json.load(open(os.path.join(ROOT, "_batch", "candidates_next26.json"), encoding="utf-8"))
    cands.sort(key=lambda x: x["view_count"], reverse=True)
    next20_spec = []
    for idx, c in enumerate(cands[:20], 11):
        disp = clean_display_title(c["title"])
        next20_spec.append({"rank": idx, "id": c["id"], "folder": safe_folder_name(idx, disp)})
    json.dump(next20_spec, open(os.path.join(ROOT, "_batch", "next20_spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    next20_meta = []
    with ProcessPoolExecutor(max_workers=8) as pool:
        for v in next20_spec:
            try:
                m = process_one(v, pool)
                next20_meta.append(m)
                # Keep top30.json updated incrementally so GPU ASR can start early!
                combined = sorted(top10 + next20_meta, key=lambda x: x["rank"])
                json.dump(combined, open(os.path.join(ROOT, "_batch", "top30.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            except Exception:
                log("FAIL", v["rank"], v["id"], traceback.format_exc()[-400:])
    log("ALL NEXT 20 DOWNLOADS + OCR COMPLETE!")
