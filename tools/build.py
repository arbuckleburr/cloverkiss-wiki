#!/usr/bin/env python3
"""Build content/ from src/ and data/posts.json.

1. Copies src/ -> content/
2. Resolves [[Wiki Links]] and auto-links the first mention of every known page title
   (or alias, listed under `also:` in front matter) on each page.
3. Generates the monthly post archive under content/archive/.
4. Prints a report of red links (links to pages that do not exist yet).

Usage: python3 tools/build.py            (then run `hugo`)
"""
import json, re, shutil, sys, html, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "src", ROOT / "content"
POSTS = ROOT / "data" / "posts.json"
PROFILE = "https://bsky.app/profile/cloverkisscinema.club/post/"

def split_front(text):
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[4:end], text[end + 5:]
    return "", text

def fm_get(front, key):
    m = re.search(rf"^{key}:\s*(.+)$", front, re.M)
    if not m:
        return None
    v = m.group(1).strip()
    if v.startswith("["):
        return [x.strip().strip('"\'') for x in v.strip("[]").split(",") if x.strip()]
    return v.strip('"\'')

def url_for(path):
    rel = path.relative_to(OUT).with_suffix("")
    parts = list(rel.parts)
    if parts[-1] == "_index":
        parts = parts[:-1]
    return "/" + "/".join(parts) + ("/" if parts else "")

def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT)

    pages, names = {}, {}   # path -> (front, body); name -> url
    for p in sorted(OUT.rglob("*.md")):
        front, body = split_front(p.read_text())
        pages[p] = (front, body)
        if p.name == "_index.md":
            continue
        title = fm_get(front, "title")
        if not title:
            continue
        u = url_for(p)
        names[title] = u
        for a in fm_get(front, "also") or []:
            names[a] = u

    # longest first so "Pop Crenshaw" wins over "Pop"
    ordered = sorted(names, key=len, reverse=True)
    auto_re = re.compile(r"(?<![\w/])(" + "|".join(re.escape(n) for n in ordered) + r")(?![\w])") if ordered else None
    skip_re = re.compile(
        r"(\[[^\]]*\]\([^)]*\))|(\{\{[<%].*?[>%]\}\})|(<[^>]+>)|(\[\[.*?\]\])|(^#{1,6} .*$)|(`[^`]*`)|(^\s*>.*$)",
        re.M)
    wiki_re = re.compile(r"\[\[([^\]|#]+)(#[^\]|]+)?(?:\|([^\]]+))?\]\]")
    red = collections.Counter()

    def wikilink(m, selfurl):
        target, anchor, label = m.group(1).strip(), m.group(2) or "", m.group(3)
        label = label or target
        u = names.get(target)
        if not u:
            red[target] += 1
            return f'<span class="redlink" title="This page does not exist yet">{label}</span>'
        return f"[{label}]({u}{anchor})"

    def process(body, selfurl, own_names):
        body = wiki_re.sub(lambda m: wikilink(m, selfurl), body)
        if not auto_re:
            return body
        used = set()
        out, pos = [], 0
        def link_text(seg):
            def rep(m):
                n = m.group(1)
                u = names[n]
                if u == selfurl or n in used or u in used:
                    return n
                used.add(n); used.add(u)
                return f"[{n}]({u})"
            return auto_re.sub(rep, seg)
        # mark urls already linked by wikilinks as used so we don't double-link
        for m in re.finditer(r"\]\((/[^)#]*)\)", body):
            used.add(m.group(1))
        for m in skip_re.finditer(body):
            out.append(link_text(body[pos:m.start()]))
            out.append(m.group(0))
            pos = m.end()
        out.append(link_text(body[pos:]))
        return "".join(out)

    for p, (front, body) in pages.items():
        selfurl = url_for(p)
        # wikilinks in front matter (infobox values)
        front2 = wiki_re.sub(lambda m: wikilink(m, selfurl), front)
        body2 = process(body, selfurl, set())
        p.write_text(f"---\n{front2}\n---\n{body2}")

    gen_archive()
    if red:
        print("RED LINKS (pages that do not exist yet):", file=sys.stderr)
        for k, v in red.most_common():
            print(f"  {k}  x{v}", file=sys.stderr)
    print(f"built {len(pages)} pages", file=sys.stderr)

def gen_archive():
    posts = json.loads(POSTS.read_text())
    bymonth = collections.OrderedDict()
    for p in posts:
        bymonth.setdefault(p["createdAt"][:7], []).append(p)
    adir = OUT / "archive"
    adir.mkdir(exist_ok=True)
    import calendar
    months = sorted(bymonth)
    lines = ["---", 'title: "Marquee Archive"', "weight: 90", "hide_list: true",
             'blurb: "Every post from the cinema, month by month, with links to the originals."', "---",
             "A complete record of what the marquee has said, in order. Each entry links to the original post.", ""]
    for m in reversed(months):
        y, mo = m.split("-")
        lines.append(f"- [{calendar.month_name[int(mo)]} {y}](/archive/{m}/) ({len(bymonth[m])} posts)")
    (adir / "_index.md").write_text("\n".join(lines) + "\n")
    for m in months:
        y, mo = m.split("-")
        parts = ["---", f'title: "Marquee Archive: {calendar.month_name[int(mo)]} {y}"', "---", '<div class="post-archive">']
        for p in bymonth[m]:
            txt = html.escape(p["text"]).replace("\n", "<br>\n")
            cls = "post reply" if p["reply"] else "post"
            parts.append(f'<article class="{cls}"><div class="meta">{p["createdAt"][:10]}{" (reply)" if p["reply"] else ""} · <a href="{PROFILE}{p["rkey"]}" rel="noopener">original post</a></div><p>{txt}</p></article>')
        parts.append("</div>")
        (adir / f"{m}.md").write_text("\n".join(parts) + "\n")

if __name__ == "__main__":
    main()
