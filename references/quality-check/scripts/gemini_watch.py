#!/usr/bin/env python3
"""Gemini video review: Gemini WATCHES and LISTENS to the video (picture + sound together),
so it catches motion and sound mistakes that a frame-by-frame check misses.

Usage:
  python gemini_watch.py final.mp4                     # review, report in final.gemini.md
  python gemini_watch.py final.mp4 --fps 4 --rules EDITING-RULES.md --report-lang German
  python gemini_watch.py final.mp4 --estimate          # price estimate only, sends nothing

Needs: pip install google-genai   +  env GEMINI_API_KEY (Google AI Studio -> Get API key).
Default model gemini-4-neon ($3/M input, $15/M output). The video is uploaded to the Gemini Files API
(it expires after 48 h; the script deletes it right after the review).
"""
import argparse, json, os, subprocess, sys, time
from pathlib import Path

PRICE_IN, PRICE_OUT = 3.0, 15.0  # $/M tokens, gemini-4-neon
TOK_FRAME = {"low": 70, "high": 280}  # Gemini 4: tokens per frame
TOK_AUDIO_S = 25

PROMPT = """You are a strict senior video editor doing the final QA before this video goes to a client.
Watch the WHOLE video with sound. The video is in {lang}. Report only real problems a viewer would notice.
Check especially what still frames cannot show:
- MOTION: elements popping in before their animation, jerky/stuttering moves, a graphic that plays twice,
  disappears too fast to read, 1-3 frame flashes, frozen frames, hard jumps where a smooth transition was meant,
  text arriving AFTER the word it belongs to was already spoken.
- SPEAKER: a graphic or caption over the face, lips out of sync with the voice, cut in the middle of a word,
  doubled words, the speaker not visible while talking.
- TEXT: captions that differ from what is said (spelling, missing/extra words; accented letters missing or wrong),
  text too small, too fast to read (< ~1 s per word), cut off by the frame or 9:16 UI safe zones (right 15 %, bottom 20 %).
- SOUND: music louder than speech, sound effects during speech, clicks/pops at cuts, sudden level jumps,
  silence gaps, distortion, music ending abruptly.
- STORY: the first 2 seconds do not hook, dead moments with nothing happening, ending without a clear end card/CTA.
{rules}
Answer in {report_lang}. Format:
## Score: X/10
## Problems (worst first)
| time (m:ss.s) | category | what is wrong | suggested fix |
## Ok
One short line on what works. Do not invent problems; if unsure, say "check" in the row."""


def duration(path):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                              "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
        return float(json.loads(out)["format"]["duration"])
    except Exception:
        return None


def estimate(sec, fps, res):
    tin = sec * (fps * TOK_FRAME[res] + TOK_AUDIO_S) + 2000
    tout = 4000  # report + thinking (estimate)
    return tin, tout, tin / 1e6 * PRICE_IN + tout / 1e6 * PRICE_OUT


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--model", default=os.environ.get("GEMINI_REVIEW_MODEL", "gemini-4-neon"))
    ap.add_argument("--fps", type=float, default=3.0, help="frames per second (default 3; Gemini itself uses 1)")
    ap.add_argument("--res", choices=["low", "high"], default="low", help="low for motion, high for small text")
    ap.add_argument("--lang", default="English", help="language spoken in the video")
    ap.add_argument("--report-lang", default="English", help="language of the report")
    ap.add_argument("--rules", action="append", default=[], help="file with your rules (EDITING-RULES.md, BRAND.md ...)")
    ap.add_argument("--start", type=float, help="section start in s")
    ap.add_argument("--end", type=float, help="section end in s")
    ap.add_argument("--out", help="report .md (default <video>.gemini.md)")
    ap.add_argument("--estimate", action="store_true", help="only print the price estimate")
    ap.add_argument("--max-usd", type=float, default=1.0, help="stop if the estimate is higher (raise the value to confirm)")
    a = ap.parse_args()

    video = Path(a.video)
    if not video.exists():
        sys.exit(f"File not found: {video}")
    sec = duration(video) or 60.0
    if a.start is not None or a.end is not None:
        sec = (a.end or sec) - (a.start or 0)
    tin, tout, usd = estimate(sec, a.fps, a.res)
    print(f"Estimate: {sec:.0f} s @ {a.fps} fps ({a.res}) ~ {tin/1000:.0f}k input tokens -> ~${usd:.2f} ({a.model})")
    if a.estimate:
        return
    if usd > a.max_usd:
        sys.exit(f"Estimate ${usd:.2f} > --max-usd {a.max_usd}. Lower --fps, use --start/--end or raise --max-usd.")
    if not os.environ.get("GEMINI_API_KEY"):
        sys.exit("GEMINI_API_KEY is missing (Google AI Studio -> Get API key; Windows: setx GEMINI_API_KEY \"...\").")
    try:
        from google import genai
    except ImportError:
        sys.exit("Missing package: pip install google-genai")

    rules = ""
    for r in a.rules:
        p = Path(r)
        if p.exists():
            rules += f"\nProject rules from {p.name} (treat every violation as a problem):\n" + p.read_text(encoding="utf-8")[:12000]

    client = genai.Client()
    print("Uploading video ...")
    f = client.files.upload(file=str(video))
    while f.state.name == "PROCESSING":
        time.sleep(5)
        f = client.files.get(name=f.name)
    if f.state.name != "ACTIVE":
        sys.exit(f"Upload failed: {f.state.name}")
    processing = {"type": "static", "fps": a.fps}
    if a.start is not None:
        processing["start_offset"] = a.start
    if a.end is not None:
        processing["end_offset"] = a.end
    try:
        print(f"Gemini is watching ({a.model}) ...")
        it = client.interactions.create(
            model=a.model,
            input=[{"type": "video", "uri": f.uri, "mime_type": f.mime_type,
                    "resolution": a.res, "processing": processing},
                   {"type": "text", "text": PROMPT.format(lang=a.lang, report_lang=a.report_lang, rules=rules)}],
        )
        text = it.output_text
    finally:
        try:
            client.files.delete(name=f.name)
        except Exception:
            pass
    out = Path(a.out) if a.out else video.with_suffix(".gemini.md")
    out.write_text(f"# Gemini review: {video.name}\nmodel {a.model}, {a.fps} fps, {a.res}, estimate ~${usd:.2f}\n\n{text}\n",
                   encoding="utf-8")
    print(text)
    print(f"\n-> {out}")


if __name__ == "__main__":
    main()
