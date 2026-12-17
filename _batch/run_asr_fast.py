"""Fast GPU Dual-Engine ASR (faster-whisper large-v3 on CUDA fp16) for #11-#30.
Engine A (prompted full-file, no VAD, no prev-text loop) + Engine B (10s windowed beam=3 with word timestamps) + OCR -> evidence.md."""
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

def asr_one(model, meta):
    W = os.path.join(ROOT, meta["folder"], "_work")
    M = os.path.join(W, "media")
    ev_path = os.path.join(W, "evidence.md")
    if os.path.exists(ev_path):
        return False

    audio = load_wav(os.path.join(M, "audio16k.wav"))
    _, li = model.transcribe(audio[:16000*25], beam_size=1, max_new_tokens=1)
    det_lang, det_prob = li.language, round(li.language_probability, 3)
    asr_lang = "hi" if det_lang in ("hi", "ur") else "en"
    prompt = (
        f"So, बात हो रही है AI की, जैसे OpenAI, Anthropic, Claude, Gemini, DeepSeek, Nvidia। {meta['display_title']}।"
        if asr_lang == "hi"
        else f"OpenAI, Anthropic, Claude, Google Gemini, DeepSeek, Nvidia, Elon Musk. {meta['display_title']}."
    )

    segs, _ = model.transcribe(
        audio, language=asr_lang, task="transcribe",
        temperature=0, beam_size=3, vad_filter=False,
        condition_on_previous_text=False, word_timestamps=True, initial_prompt=prompt
    )
    A = [
        {"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
         "words": [{"w": w.word, "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 3)} for w in (s.words or [])]}
        for s in segs
    ]
    json.dump({"segments": A, "detected_language": det_lang, "lang_prob": det_prob, "asr_lang": asr_lang},
              open(os.path.join(W, "engineA.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    dur = len(audio) / 16000.0
    clips = []
    t = 0.0
    while t < dur - 0.1:
        b = min(dur, round(t + 10.0, 2))
        clips.append((round(t, 2), b))
        t = b

    rows = []
    for a, b in clips:
        off = max(0, a - 0.35)
        s0 = int(off * 16000)
        s1 = int(min(dur, b + 0.35) * 16000)
        sg, _ = model.transcribe(audio[s0:s1], language=asr_lang, temperature=0, beam_size=3,
                                 condition_on_previous_text=False, word_timestamps=True)
        parts, mark = [], -9
        for x in sg:
            for w in (x.words or []):
                t_abs = off + w.start
                if t_abs - mark >= 2.0:
                    parts.append(f"⟨{t_abs:.1f}⟩")
                    mark = t_abs
                parts.append(w.word.strip())
        txt = " ".join(parts)
        plain = re.sub(r"⟨[\d.]+⟩ ", "", txt)
        if repetitive(plain):
            txt = "[REPEAT-HALLUCINATION] " + txt
        rows.append({"start": a, "end": b, "B": txt})

    ocr = json.load(open(os.path.join(W, "ocr.json"), encoding="utf-8"))
    def ocr_in(a, b):
        seen, out = set(), []
        for f in ocr:
            if a - 0.5 <= f["t"] <= b + 0.5:
                for l in f["lines"]:
                    if l not in seen:
                        seen.add(l); out.append(l)
        return " | ".join(out)

    allA = [w for s in A for w in s["words"]]
    def a_text(a, b):
        return " ".join(w["w"].strip() for w in allA if a - 0.01 <= w["s"] <= b + 0.01)

    L = [
        f"# Evidence — #{meta['rank']:02d} {meta['display_title']}",
        "",
        f"- id: {meta['id']} · url: https://youtu.be/{meta['id']} · views: {meta['view_count']:,} · duration: {meta['duration']} s · uploaded: {meta['upload_date']}",
        f"- detected language: {det_lang} ({det_prob:.2f}) · asr_lang: {asr_lang}",
        f"- description: {(meta.get('description') or '').strip()[:500] or '(empty)'}",
        "",
    ]
    for r in rows:
        a, b = r["start"], r["end"]
        L += [f"## [{a:.2f}–{b:.2f}]", f"- A: {a_text(a, b)}", f"- B: {r['B']}", f"- ocr: {ocr_in(a, b)}", ""]
    open(ev_path, "w", encoding="utf-8").write("\n".join(L))
    log(f"ASR OK #{meta['rank']:02d}", meta["id"], f"lang={det_lang}({det_prob})", f"{len(allA)} words")
    return True

if __name__ == "__main__":
    log("Loading faster-whisper large-v3 on CUDA fp16...")
    model = WhisperModel("large-v3", device="cuda", compute_type="float16")
    # Poll top30.json until all 30 videos have evidence.md (so we can run alongside prepare_next20.py!)
    idle_rounds = 0
    while True:
        p = os.path.join(ROOT, "_batch", "top30.json")
        if not os.path.exists(p):
            time.sleep(3); continue
        items = json.load(open(p, encoding="utf-8"))
        did_any = False
        done_count = 0
        for meta in items:
            W = os.path.join(ROOT, meta["folder"], "_work")
            if os.path.exists(os.path.join(W, "evidence.md")):
                done_count += 1; continue
            if not os.path.exists(os.path.join(W, "ready.flag")):
                continue
            t0 = time.time()
            try:
                if asr_one(model, meta):
                    log(f"  done in {time.time()-t0:.1f}s ({done_count+1}/{len(items)})")
                    done_count += 1; did_any = True
            except Exception:
                log("ASR FAIL", meta["id"], traceback.format_exc()[-400:])
        if done_count >= 30:
            break
        if not did_any:
            idle_rounds += 1
            if idle_rounds > 120:  # safety stop after 10 min idle
                break
            time.sleep(5)
        else:
            idle_rounds = 0
    log("ALL 30 ASR COMPLETE!")
