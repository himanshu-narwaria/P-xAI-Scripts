"""GPU Dual-Engine ASR (faster-whisper large-v3 on CUDA fp16) for Mayankshah Top 10 Shorts.
Auto-detects language (Hindi/Hinglish vs English) and produces engineA.json, clip_rechecks.json, and evidence.md."""
import sys, os, json, re, time, glob, site, wave, traceback

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for sp in site.getsitepackages():
    for d in glob.glob(os.path.join(sp, "nvidia", "*", "bin")):
        os.add_dll_directory(d)
        os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]

import numpy as np
from faster_whisper import WhisperModel

def log(*a):
    print(time.strftime("%H:%M:%S "), *a, flush=True)

def load_wav(p):
    with wave.open(p) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

def repetitive(t):
    w = t.split()
    return len(w) >= 8 and len(set(w)) / len(w) < 0.35

def vtt(path):
    if not path or not os.path.exists(path):
        return []
    raw = open(path, encoding="utf-8").read()
    rolling = "<c>" in raw
    out, cur = [], None
    for line in raw.splitlines():
        line = line.strip()
        m = re.match(r"(\d+):(\d+):([\d.]+) --> (\d+):(\d+):([\d.]+)", line)
        if m:
            g = list(map(float, m.groups()))
            cur = [g[0]*3600+g[1]*60+g[2], g[3]*3600+g[4]*60+g[5], ""]
            out.append(cur)
        elif cur is not None and line and "-->" not in line and (not rolling or "<c>" in line):
            cur[2] += " " + re.sub(r"<[^>]+>", "", line)
    seen, res = set(), []
    for s, e, t in out:
        t = t.strip()
        if t and t not in seen:
            seen.add(t)
            res.append((s, e, t))
    return res

def asr_one(model, meta):
    W = os.path.join(ROOT, meta["folder"], "_work")
    M = os.path.join(W, "media")
    ev_path = os.path.join(W, "evidence.md")
    if os.path.exists(ev_path):
        log("SKIP (already done)", meta["folder"])
        return

    audio = load_wav(os.path.join(M, "audio16k.wav"))
    slow = load_wav(os.path.join(M, "slow085.wav"))

    # Detect language on first 30s
    _, li = model.transcribe(audio[:16000*30], beam_size=1, max_new_tokens=1)
    det_lang = li.language
    det_prob = round(li.language_probability, 3)

    # Choose transcription language: hi for hi/ur, en if solidly English
    if det_lang in ("hi", "ur"):
        asr_lang = "hi"
        prompt = (
            "So, बात हो रही है AI की, जैसे OpenAI, Anthropic, Claude, Gemini, DeepSeek, Google और Nvidia। "
            f"देखो, ये technology actually में काम कैसे करती है? {meta['display_title']}।"
        )
    else:
        asr_lang = "en"
        prompt = (
            "OpenAI, Anthropic, Claude, Google Gemini, DeepSeek, ChatGPT, Nvidia, Elon Musk, Sam Altman, "
            f"Dario Amodei, Terence Tao, Cursor AI, RAG, RLM, Context Rot. {meta['display_title']}."
        )

    segs, info = model.transcribe(
        audio, language=asr_lang, task="transcribe",
        temperature=0, beam_size=5, vad_filter=False,
        condition_on_previous_text=False,
        word_timestamps=True, initial_prompt=prompt
    )
    A = [
        {
            "start": round(s.start, 2),
            "end": round(s.end, 2),
            "text": s.text.strip(),
            "words": [
                {"w": w.word, "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 3)}
                for w in (s.words or [])
            ]
        }
        for s in segs
    ]
    json.dump(
        {"segments": A, "detected_language": det_lang, "lang_prob": det_prob, "asr_lang": asr_lang},
        open(os.path.join(W, "engineA.json"), "w", encoding="utf-8"),
        ensure_ascii=False, indent=1
    )

    # Build clean 9-second windows covering the entire duration (never misses any speech)
    dur = len(audio) / 16000.0
    clips = []
    t = 0.0
    while t < dur - 0.1:
        b = min(dur, round(t + 9.0, 2))
        clips.append((round(t, 2), b))
        t = b
    gaps = []

    def run_clip(arr, k, a, b):
        off = max(0, a - 0.4)
        s0 = int(off * k * 16000)
        s1 = int(min(len(arr) / 16000 / k, b + 0.4) * k * 16000)
        sg, _ = model.transcribe(
            arr[s0:s1], language=asr_lang, temperature=0, beam_size=5,
            condition_on_previous_text=False, word_timestamps=True
        )
        parts, mark = [], -9
        for x in sg:
            for w in (x.words or []):
                t_abs = off + w.start / k
                if t_abs - mark >= 2:
                    parts.append(f"⟨{t_abs:.1f}⟩")
                    mark = t_abs
                parts.append(w.word.strip())
        t = " ".join(parts)
        plain = re.sub(r"⟨[\d.]+⟩ ", "", t)
        return ("[REPEAT-HALLUCINATION] " + t) if repetitive(plain) else t

    rows = []
    for a, b in sorted(clips + gaps):
        rows.append({
            "start": a, "end": b, "gap": (a, b) in gaps,
            "B": run_clip(audio, 1.0, a, b),
            "slow": run_clip(slow, 1 / 0.85, a, b)
        })
    json.dump(rows, open(os.path.join(W, "clip_rechecks.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # Prefer matching-language auto subs
    sub_candidates = (
        glob.glob(os.path.join(M, "subs.hi-orig.vtt")) + glob.glob(os.path.join(M, "subs.hi.vtt"))
        if asr_lang == "hi"
        else glob.glob(os.path.join(M, "subs.en-orig.vtt")) + glob.glob(os.path.join(M, "subs.en.vtt"))
    )
    if not sub_candidates:
        sub_candidates = glob.glob(os.path.join(M, "subs.*.vtt"))
    subs = vtt(sub_candidates[0] if sub_candidates else None)

    ocr = json.load(open(os.path.join(W, "ocr.json"), encoding="utf-8"))
    def ocr_in(a, b):
        seen, out = set(), []
        for f in ocr:
            if a - 0.5 <= f["t"] <= b + 0.5:
                for l in f["lines"]:
                    if l not in seen:
                        seen.add(l)
                        out.append(l)
        return " | ".join(out)

    allA = [w for s in A for w in s["words"]]
    def a_text(a, b):
        return " ".join(w["w"].strip() for w in allA if a - 0.01 <= w["s"] <= b + 0.01)
    def low(a, b):
        return ", ".join(f"{w['w'].strip()}({w['p']})" for w in allA if a - 0.01 <= w["s"] <= b + 0.01 and w["p"] < 0.65)

    L = [
        f"# Evidence — #{meta['rank']:02d} {meta['display_title']}",
        "",
        f"- id: {meta['id']} · url: https://youtu.be/{meta['id']} · views: {meta['view_count']:,} · duration: {meta['duration']} s · uploaded: {meta['upload_date']}",
        f"- detected language: {det_lang} ({det_prob:.2f}) · asr_lang: {asr_lang} · manual subs: {meta['manual_subs'] or 'none'} · auto-captions: {'yes' if subs else 'no'}",
        f"- description: {(meta.get('description') or '').strip()[:600] or '(empty)'}",
        "",
    ]
    for r in rows:
        a, b = r["start"], r["end"]
        auto = " ".join(t for s, e, t in subs if s < b + 0.3 and e > a - 0.3)
        L += [
            f"## [{a:.2f}–{b:.2f}]" + ("  ⚠ GAP" if r["gap"] else ""),
            f"- A: {a_text(a, b)}",
            f"- B: {r['B']}",
            f"- slow: {r['slow']}",
            f"- auto: {auto}",
            f"- ocr: {ocr_in(a, b)}",
            f"- lowA: {low(a, b)}",
            ""
        ]
    open(ev_path, "w", encoding="utf-8").write("\n".join(L))
    log(f"ASR OK #{meta['rank']:02d}", meta["id"], f"lang={det_lang}({det_prob}) -> {asr_lang}", f"{len(allA)} words")

if __name__ == "__main__":
    top10 = json.load(open(os.path.join(ROOT, "_batch", "top10.json"), encoding="utf-8"))
    log("Loading faster-whisper large-v3 on CUDA fp16...")
    model = WhisperModel("large-v3", device="cuda", compute_type="float16")
    for meta in top10:
        t0 = time.time()
        try:
            asr_one(model, meta)
            log(f"  done in {time.time()-t0:.1f}s")
        except Exception:
            log("ASR FAIL", meta["id"], traceback.format_exc()[-500:])
    log("ALL 10 ASR COMPLETE!")
