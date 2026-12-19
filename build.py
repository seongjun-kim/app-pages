#!/usr/bin/env python3
"""여러 앱의 정적 안내 페이지(개인정보처리방침·약관·지원)를 만든다. 원본 md 는 각 앱 레포의 docs/legal 에 있다.
사용: python3 build.py   (apps 표의 원본을 읽어 <앱>/<페이지>/index.html 을 다시 쓴다)"""
import html, os, re, pathlib

ROOT = pathlib.Path(__file__).parent
APPS = {
    "pinsheet": {
        "name": "핀시트",
        "pages": {
            "privacy": "/Users/gimseongjun/projects/oda/docs/legal/privacy-policy.md",
            "terms": "/Users/gimseongjun/projects/oda/docs/legal/terms-of-service.md",
            "support": ROOT / "pinsheet" / "support.md",
        },
    },
}

def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"(https?://[^\s<)]+)", r'<a href="\1">\1</a>', s)
    s = re.sub(r"([\w.+-]+@[\w-]+\.[\w.]+)", r'<a href="mailto:\1">\1</a>', s)
    return s

def md(text):
    out, ul = [], False
    for line in text.splitlines():
        if line.startswith("- ") or line.startswith("  - "):
            if not ul: out.append("<ul>"); ul = True
            out.append(f"<li>{inline(line.lstrip(' -'))}</li>"); continue
        if ul: out.append("</ul>"); ul = False
        m = re.match(r"(#{1,3}) (.+)", line)
        if m: out.append(f"<h{len(m[1])}>{inline(m[2])}</h{len(m[1])}>")
        elif line.strip(): out.append(f"<p>{inline(line)}</p>")
    if ul: out.append("</ul>")
    return "\n".join(out)

TEMPLATE = """<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
:root{{--fg:#1b2030;--mut:#5b6377;--line:#e3e6ee;--bg:#fff;--pri:#2A50CD}}
@media (prefers-color-scheme:dark){{:root{{--fg:#eef0f6;--mut:#a5adc0;--line:#2b3144;--bg:#10131c;--pri:#7f9bff}}}}
html{{overflow-x:clip}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.7 -apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard","Noto Sans KR",sans-serif;overflow-x:clip;word-break:keep-all;overflow-wrap:anywhere}}
main{{max-width:720px;margin:0 auto;padding:32px 20px 64px}}
h1{{font-size:1.7rem;line-height:1.3}}h2{{font-size:1.2rem;margin-top:2.2rem;padding-top:1rem;border-top:1px solid var(--line)}}h3{{font-size:1.05rem}}
ul{{padding-left:1.2rem}}code{{background:var(--line);padding:0 .3em;border-radius:4px}}a{{color:var(--pri)}}
</style></head><body><main>
{body}
</main></body></html>
"""

for app, cfg in APPS.items():
    for page, src in cfg["pages"].items():
        text = pathlib.Path(src).read_text(encoding="utf-8")
        title = re.match(r"# (.+)", text)
        d = ROOT / app / page
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(TEMPLATE.format(title=html.escape(title[1] if title else cfg["name"]), body=md(text)), encoding="utf-8")
        print("wrote", d / "index.html")

idx = "<h1>앱 안내 페이지</h1>\n<ul>" + "".join(f'<li><a href="{a}/privacy/">{c["name"]} 개인정보처리방침</a> · <a href="{a}/terms/">이용약관</a> · <a href="{a}/support/">지원</a></li>' for a, c in APPS.items()) + "</ul>"
(ROOT / "index.html").write_text(TEMPLATE.format(title="앱 안내", body=idx), encoding="utf-8")
(ROOT / ".nojekyll").write_text("")
