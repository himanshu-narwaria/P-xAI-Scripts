# @mayankshahai — Top 10 Highest-View Shorts & Verbatim Transcripts

A minimal Apple-style light-background HTML dashboard + local archive of the **top 10 highest-view YouTube Shorts** from [@mayankshahai](https://www.youtube.com/@mayankshahai/shorts), transcribed verbatim in Hinglish (Devanagari + English technical terms) with multi-pass audio verification.

## Quick Start

Open [`index.html`](./index.html) directly in any browser — everything works locally and offline:
- Embedded local MP4 playback (`videos/`) with `0.85×`–`1.5×` speed controls
- Click any timestamped line to seek directly to that second, with live playback sync
- Instant toggle between **Timestamped**, **Clean Script**, and **SRT** views
- **All 10 Grid** overview + `/` instant full-text search with highlights
- One-click **Copy**, **.txt**, **.srt**, and **Export All .txt** downloads

## Top 10 Shorts Included (`12,396,823` Combined Views · `5,480` Words)

| # | Title | Views | Duration | Words | Status |
|---:|---|---:|---:|---:|---|
| 01 | Please Dont Signin with Google!! | 3,386,527 | 01:33 | 437 | Audio-Verified (0 flags) |
| 02 | Gemini can save your Life in an Apocalypse | 1,993,030 | 01:43 | 455 | Audio-Verified (0 flags) |
| 03 | The Biggest Problem with AI. Context Rot, RLM, RAG | 1,157,296 | 01:32 | 451 | Audio-Verified (0 flags) |
| 04 | AI’s First Brain Surgery | 993,122 | 02:13 | 554 | Audio-Verified (0 flags) |
| 05 | What Trump and 17 CEO’s want from CHINA | 947,293 | 01:34 | 436 | Audio-Verified (0 flags) |
| 06 | China will Burst the AI bubble by giving FREE AI | 937,893 | 01:41 | 484 | Audio-Verified (0 flags) |
| 07 | The AI race is Over according to Anthropic | 831,563 | 02:31 | 707 | Audio-Verified (0 flags) |
| 08 | The Most Honest AI Prediction by Deepseek Founder | 745,063 | 02:15 | 657 | Audio-Verified (0 flags) |
| 09 | “AI is destroying Mathematics” said Terence Lao | 732,109 | 02:15 | 625 | Audio-Verified (0 flags) |
| 10 | Why did Elon Musk Buy Cursor AI? | 672,927 | 02:27 | 674 | Audio-Verified (0 flags) |

## Folder Layout

```text
.
├─ index.html                       # Apple Light UI minimal dashboard
├─ videos/                          # Saved H.264/AAC MP4 files (01–10)
├─ thumbnails/                      # Local video thumbnails (01–10)
├─ 01 - Please Dont Signin with Google/
│  ├─ ... - Transcript.txt          # Clean verbatim script
│  ├─ ... - Timestamped.md          # Sentence-level [mm:ss] transcript
│  ├─ ....srt                       # SubRip subtitles
│  ├─ ... - Report.md               # Verification report & notes
│  └─ ... - Review Sheet.md         # Open flags audit (0 open flags)
├─ ... (02–10)
└─ _batch/                          # Metadata JSON & build scripts
```

## Verification Pipeline

Every Short was verified across four passes:
1. Direct full-track audio listening + `0.75×` slowed spot-checks on edge terms
2. Dual-engine `faster-whisper large-v3` (CUDA fp16: prompted full-file + unprompted windowed normal & `0.85×` slowed)
3. `1.5 fps` RapidOCR of on-screen captions, slides, and headlines
4. Convention linting (`Devanagari` for Hindi + `Latin` for English tech terms, `0` lint warnings across all 10 Shorts)
