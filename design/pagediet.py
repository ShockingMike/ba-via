"""pagediet.py (RUN 13, 2026-12-06): keep a prototype page under the 1.3 MB cap without touching how it looks.

diet(html) embeds every repeated <img src="data:..."> ONCE. The same figure is often written into every frame of a page
(0.4 embeds each colour of the companion in all of its frames, 0.9 the same eight poses in eight frames...). The first <img>
with a given data URI keeps it (data-dsrc="n"); every later copy gets a 1 px placeholder and data-dref="n", and a short
inline script, placed before the page's own scripts, copies the real src back before the first paint. Images inside
<script>, <style> and <template> are never touched. Pages that have no repeated image come out byte for byte the same.
"""
import re

GIF1 = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
RESTORE = ("<script>(function(){var m={};document.querySelectorAll('img[data-dsrc]').forEach(function(i){m[i.dataset.dsrc]=i.getAttribute('src')});"
           "document.querySelectorAll('img[data-dref]').forEach(function(i){i.src=m[i.dataset.dref]})})()</script>")
_IMG = re.compile(r'<img\b[^>]*?\ssrc="(data:image/[^"]+)"[^>]*>')
_SKIP = re.compile(r"<(script|style|template)\b.*?</\1>", re.S)


def diet(html):
    skip = [(m.start(), m.end()) for m in _SKIP.finditer(html)]

    def free(i):
        return not any(a <= i < b for a, b in skip)
    found = [m for m in _IMG.finditer(html) if free(m.start())]
    count = {}
    for m in found: count[m.group(1)] = count.get(m.group(1), 0) + 1
    rep = {u: n for n, u in enumerate([u for u, c in count.items() if c > 1 and u != GIF1])}   # never re-diet placeholders
    if not rep or 'data-dsrc="' in html: return html                                          # already dieted: idempotent
    out, last, seen, lastref = [], 0, set(), 0
    for m in found:
        u = m.group(1)
        if u not in rep: continue
        tag = m.group(0); k = rep[u]
        if u in seen:
            tag = tag.replace('src="%s"' % u, 'src="%s" data-dref="%d"' % (GIF1, k), 1)
        else:
            seen.add(u); tag = tag.replace('src="%s"' % u, 'src="%s" data-dsrc="%d"' % (u, k), 1)
        out.append(html[last:m.start()]); out.append(tag); last = m.end(); lastref = len("".join(out))
    out.append(html[last:]); s = "".join(out)
    i = s.find("<script", lastref)                       # the page's own scripts come after every frame
    if i < 0: i = s.rfind("</body>")
    if i < 0: i = len(s)
    return s[:i] + RESTORE + s[i:]
