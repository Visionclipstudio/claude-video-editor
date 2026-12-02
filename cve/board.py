"""Review board: one page for every video Claude is working on, across one or more projects.
Watch each render, pause, circle a spot on the frame and write a note; "Copy all for Claude" gives lines like
  my-show · s03 hook (clean-podcast 9:16) @ 0:07.40 [circle top-right: x 78% y 22%, size 20×12%]: logo too big
Re-run after every render (or tick auto-refresh) - the page picks up new versions; notes stay in the browser.

   python cve.py board <project> [<project> ...] [--out review-board.html]"""
import datetime as dt, glob, json, os
from .project import Project, TEMPLATES


def _variants(P, sid, out_dir):
    v = {}
    for f in sorted(glob.glob(P.p("build", sid, "*", "final.mp4"))):
        var = os.path.basename(os.path.dirname(f)); st, _, fmt = var.partition("@")
        ratio = fmt or "9x16"
        v[f"{st} {ratio.replace('x', ':')}"] = {"src": os.path.relpath(f, out_dir).replace("\\", "/"), "ratio": ratio}
    return v


def run(projects, out=None):
    Ps = [Project(p) for p in projects]
    out = os.path.abspath(out or os.path.join(os.path.dirname(Ps[0].dir.rstrip("/\\")), "review-board.html"))
    out_dir = os.path.dirname(out)
    data = []
    for P in Ps:
        for s in P.select(()):
            v = _variants(P, s["id"], out_dir)
            status = "rendered" if v else ("built" if glob.glob(P.p("build", s["id"], "*", "index.html")) else "in progress")
            data.append({"project": P.cfg.get("name", os.path.basename(P.dir)), "id": s["id"], "name": s.get("name", ""), "variants": v, "status": status})
    tpl = open(os.path.join(TEMPLATES, "board.html"), encoding="utf-8").read()
    html = tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False)).replace("__WHEN__", dt.datetime.now().strftime("%d.%m %H:%M"))
    open(out, "w", encoding="utf-8").write(html)
    ready = sum(1 for d in data if d["variants"])
    print(f"review board -> {out}  ({ready}/{len(data)} videos rendered)")
    return out
