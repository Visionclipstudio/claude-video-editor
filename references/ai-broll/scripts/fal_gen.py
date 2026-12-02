"""Generate one AI image or video with fal.ai and save it locally.

Usage:
  python fal_gen.py --model <fal model id> --prompt "..." --out <path.mp4|png> [--image <start frame>] [--args '{"duration":"5","aspect_ratio":"9:16"}']

Needs env FAL_KEY (user sets it once: setx FAL_KEY "...").
Prints the result JSON and writes a log line to <out dir>/broll-log.csv (model, prompt, file).
"""
import argparse, json, os, sys, csv, datetime, urllib.request
import fal_client

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True)
ap.add_argument("--prompt", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--image", help="local start frame / reference image")
ap.add_argument("--args", default="{}", help="extra model arguments as JSON")
a = ap.parse_args()

def _load_env():
    # FAL_KEY lives in ai-broll\.env (written by fal agent-connect), never in project files
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
    if os.environ.get("FAL_KEY") or not os.path.exists(p):
        return
    for line in open(p, encoding="utf-8"):
        line = line.strip()
        if line.startswith("FAL_KEY="):
            os.environ["FAL_KEY"] = line.split("=", 1)[1].strip().strip("'\"")
_load_env()

if not os.environ.get("FAL_KEY"):
    sys.exit("FAL_KEY ni nastavljen. Uporabnik naj zažene: setx FAL_KEY \"<ključ>\" in odpre nov terminal.")

args = {"prompt": a.prompt, **json.loads(a.args)}
if a.image:
    args["image_url"] = fal_client.upload_file(a.image)

res = fal_client.subscribe(a.model, arguments=args, with_logs=False)

url = None
for key in ("video", "image"):
    v = res.get(key)
    if isinstance(v, dict) and v.get("url"):
        url = v["url"]
if not url and res.get("images"):
    url = res["images"][0]["url"]
if not url:
    print(json.dumps(res, indent=2)); sys.exit("V odgovoru ni URL-ja datoteke.")

os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
urllib.request.urlretrieve(url, a.out)

log = os.path.join(os.path.dirname(os.path.abspath(a.out)), "broll-log.csv")
new = not os.path.exists(log)
with open(log, "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["cas", "model", "prompt", "datoteka"])
    w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), a.model, a.prompt, os.path.basename(a.out)])

print(json.dumps({"saved": a.out, "model": a.model}, ensure_ascii=False))
