#!/usr/bin/env python3
"""Project ACX website (Detritus78.github.io): turns page sources (the join guide, the kill task list) into standalone pages.

The source is ~/Work/ac/wiki-drafts/acx-join-guide.html, which is also the claude.ai preview: a page body without
<html>/<head>, as the artifact host adds those. This wraps it in a full document at join/index.html. Run it after
editing the source, then commit and push.

    python3 -I build.py
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DRAFTS = pathlib.Path.home() / "Work/ac/wiki-drafts"
# (source page body, output, where the body starts)
PAGES = [
    (DRAFTS / "acx-home.html", HERE / "index.html", '<div class="page">'),   # 2026-12-10: the main page
    (DRAFTS / "acx-commands.html", HERE / "commands/index.html", '<div class="page">'),
    (DRAFTS / "acx-changes.html", HERE / "changes/index.html", '<div class="page">'),   # 2026-12-13: what's different
    (DRAFTS / "acx-changelog.html", HERE / "changelog/index.html", '<div class="page">'),   # 2026-12-14: changelog
    (DRAFTS / "acx-join-guide.html", HERE / "join/index.html", '<div class="page">'),
    (DRAFTS / "acx-kill-tasks.html", HERE / "kill-tasks/index.html", '<p class="home">'),   # 2026-11-29: the kill task list
]

for source, out, marker in PAGES:
    page = source.read_text()
    cut = page.index(marker)
    head, body = page[:cut].rstrip(), page[cut:].strip()
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>:root{{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
{head}
</head>
<body>
{body}
</body>
</html>
""")
    print("wrote", out.relative_to(HERE))
