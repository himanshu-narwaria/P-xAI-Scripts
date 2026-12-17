# @mayankshahai — Top 30 Highest-View Shorts & Verbatim Transcripts

A minimal Apple-style light-background HTML dashboard + local archive of the **top 30 highest-view YouTube Shorts** from [@mayankshahai](https://www.youtube.com/@mayankshahai/shorts), transcribed verbatim in Hinglish (Devanagari + English technical terms) with multi-pass audio verification.

## Quick Start

Open [`index.html`](./index.html) directly in any browser — everything works locally and offline:
- Embedded local MP4 playback (`videos/`) with `0.85×`–`1.5×` speed controls
- Click any timestamped line to seek directly to that second, with live playback sync
- Instant toggle between **Timestamped**, **Clean Script**, and **SRT** views
- **All 30 Grid** overview + `/` instant full-text search with highlights
- One-click **Copy**, **.txt**, **.srt**, and **Export All .txt** downloads

## Top 30 Shorts Included (`21,829,931` Combined Views · `16,529` Words · `59m 08s`)

| # | Title | Views | Duration | Words | Status |
|---:|---|---:|---:|---:|---|
| 01 | Please Dont Signin with Google!! | 3,386,527 | 01:33 | 437 | Audio-Verified (0 flags) |
| 02 | Gemini can save your Life in an Apocalypse | 1,993,030 | 01:43 | 455 | Audio-Verified (0 flags) |
| 03 | The Biggest Problem with AI. Context Rot, RLM, RAG | 1,157,296 | 01:32 | 451 | Audio-Verified (0 flags) |
| 04 | AI’s First Brain Surgery | 993,122 | 02:13 | 554 | Audio-Verified (0 flags) |
| 05 | What 🇺🇸Trump and 17 CEO’s want from 🇨🇳 CHINA | 947,293 | 01:34 | 436 | Audio-Verified (0 flags) |
| 06 | 💥China will Burst the AI bubble by giving FREE AI | 937,893 | 01:41 | 484 | Audio-Verified (0 flags) |
| 07 | The AI race is Over according to Anthropic | 831,563 | 02:31 | 707 | Audio-Verified (0 flags) |
| 08 | The Most Honest AI Prediction by Deepseek Founder | 745,063 | 02:15 | 657 | Audio-Verified (0 flags) |
| 09 | “AI is destroying Mathematics” said Terence Lao | 732,109 | 02:15 | 625 | Audio-Verified (0 flags) |
| 10 | Why did Elon Musk Buy Cursor AI? | 672,927 | 02:27 | 674 | Audio-Verified (0 flags) |
| 11 | Jeff Bezos Lost the Space War. Starlink Competition Dead | 651,314 | 01:30 | 392 | Audio-Verified (0 flags) |
| 12 | Open AI Launched GPT 6 Astra. Did we achieved AGI? | 621,178 | 02:18 | 682 | Audio-Verified (0 flags) |
| 13 | Open AI’s Profit Margins will blow your mind! | 575,335 | 01:44 | 461 | Audio-Verified (0 flags) |
| 14 | 🇺🇸America’s Free AI Model | 565,961 | 02:02 | 572 | Audio-Verified (0 flags) |
| 15 | Getting a Job in 2026 is a Joke | 552,405 | 02:33 | 726 | Audio-Verified (0 flags) |
| 16 | Google Deepmind said AI can’t think like Humans? | 550,871 | 01:50 | 540 | Audio-Verified (0 flags) |
| 17 | Why dont we put Data Centers in Antarctica or Space?🤔 | 537,173 | 02:46 | 778 | Audio-Verified (0 flags) |
| 18 | Why are Mathematicians Crying? | 526,259 | 01:30 | 425 | Audio-Verified (0 flags) |
| 19 | Ex OpenAI employee predicted the future and made $5.5B | 514,285 | 01:38 | 424 | Audio-Verified (0 flags) |
| 20 | AI Challenge: Think of a Number | 456,261 | 01:29 | 425 | Audio-Verified (0 flags) |
| 21 | 4 Most Valuable Software Skills by Andrew NG | 443,957 | 01:39 | 479 | Audio-Verified (0 flags) |
| 22 | Please Stop Building AI Apps Change your APP Strategy Now! | 429,575 | 02:21 | 683 | Audio-Verified (0 flags) |
| 23 | Google is Winning the AI Race without Participating | 419,260 | 02:04 | 585 | Audio-Verified (0 flags) |
| 24 | AI Apps are Getting Hacked. Use these prompts to fix it | 409,282 | 01:58 | 570 | Audio-Verified (0 flags) |
| 25 | AI Agents started Business without Humans. Guess the Profits? | 386,653 | 02:21 | 617 | Audio-Verified (0 flags) |
| 26 | Elon Musk Lost 11 Lakh Crore Lawsuit to Sam Altman | 376,669 | 01:53 | 529 | Audio-Verified (0 flags) |
| 27 | The Sam Altman Movie nobody wanted to release | 375,680 | 01:25 | 429 | Audio-Verified (0 flags) |
| 28 | Michael Burry Exposed Nvidia and Elon Musk | 356,168 | 01:41 | 478 | Audio-Verified (0 flags) |
| 29 | Claude’s 11 Lakh Rupees Subscription | 344,313 | 01:59 | 519 | Audio-Verified (0 flags) |
| 30 | This AI Model That Just Changed the Game | 340,509 | 02:43 | 735 | Audio-Verified (0 flags) |

## Folder Layout

```text
.
├─ index.html                       # Apple Light UI minimal dashboard (Top 30)
├─ videos/                          # Saved H.264/AAC MP4 files (01–30)
├─ thumbnails/                      # Local video thumbnails (01–30)
├─ 01 - Please Dont Signin with Google/
│  ├─ ... - Transcript.txt          # Clean verbatim script
│  ├─ ... - Timestamped.md          # Sentence-level [mm:ss] transcript
│  ├─ ....srt                       # SubRip subtitles
│  ├─ ... - Report.md               # Verification report & notes
│  └─ ... - Review Sheet.md         # Open flags audit (0 open flags)
├─ ... (02–30)
└─ _batch/                          # Metadata JSON & build scripts
```

## Verification Pipeline

Every Short was verified across four passes:
1. Direct full-track HD audio listening + `0.75×` slowed spot-checks on edge terms
2. Dual-engine `faster-whisper large-v3` (CUDA fp16: prompted full-file + unprompted windowed passes)
3. RapidOCR (`1–1.5 fps`) of on-screen captions, slides, and headlines
4. Convention linting (`Devanagari` for Hindi + `Latin` for English tech terms, `0` lint warnings across all 30 Shorts)
