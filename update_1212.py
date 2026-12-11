# -*- coding: utf-8 -*-
import re, io, datetime

path = r"G:\マイドライブ\70_ClaudeCodeWork\01_プロジェクト\20260419_ボードゲームアリーナ対戦成績\bga_results.html"
with io.open(path, encoding="utf-8") as f:
    html = f.read()
orig = html
today = datetime.date(2026, 12, 12)

def rep(old, new, n=1):
    global html
    c = html.count(old)
    assert c == n, "count=%d for: %s" % (c, old[:70])
    html = html.replace(old, new, n)

# ---------- 1. header date ----------
rep("の3人のみが参加した対戦（2026-12-05 集計）", "の3人のみが参加した対戦（2026-12-12 集計）")

# ---------- 2. cards ----------
# 1位 (unique class s/a/j)
rep('<span class="rank-count s">45</span>', '<span class="rank-count s">46</span>')
rep('<span class="rank-count a">49</span>', '<span class="rank-count a">50</span>')
rep('<span class="rank-count j">36</span>', '<span class="rank-count j">37</span>')
# 2位 c2 : sasuken47 aohige49 jin44
rep('<span class="rank-count c2">47</span>', '<span class="rank-count c2">48</span>')
rep('<span class="rank-count c2">49</span>', '<span class="rank-count c2">50</span>')
rep('<span class="rank-count c2">44</span>', '<span class="rank-count c2">45</span>')
# 3位 c3 : sasuken35 aohige29 jin47
rep('<span class="rank-count c3">35</span>', '<span class="rank-count c3">36</span>')
rep('<span class="rank-count c3">29</span>', '<span class="rank-count c3">30</span>')
rep('<span class="rank-count c3">47</span>', '<span class="rank-count c3">48</span>')
# card-sub / total
rep('<div class="card-sub">127戦中</div>', '<div class="card-sub">130戦中</div>', 3)
rep('<div class="total-num">127</div>', '<div class="total-num">130</div>')

# ---------- 3. chart bars ----------
# 20分: sasuken 19->20, aohige 14->15
rep('<!-- 20分: s=19(380px), a=14(280px), j=16(320px) -->',
    '<!-- 20分: s=20(400px), a=15(300px), j=16(320px) -->')
rep('<div class="pt-bar bar-s" style="height:380px;background:var(--s)" title="sasuken2999: 19\u52dd"><span class="pt-n">19</span></div>',
    '<div class="pt-bar bar-s" style="height:400px;background:var(--s)" title="sasuken2999: 20\u52dd"><span class="pt-n">20</span></div>')
rep('<div class="pt-bar bar-a" style="height:280px;background:var(--a)" title="aohige nagoya: 14\u52dd"><span class="pt-n">14</span></div>',
    '<div class="pt-bar bar-a" style="height:300px;background:var(--a)" title="aohige nagoya: 15\u52dd"><span class="pt-n">15</span></div>')
# 40分: jin 3->4
rep('<!-- 40分: s=4(80px), a=4(80px), j=3(60px) -->',
    '<!-- 40分: s=4(80px), a=4(80px), j=4(80px) -->')
rep('<div class="pt-bar bar-j" style="height:60px;background:var(--j)" title="Jin2798: 3\u52dd"><span class="pt-n">3</span></div>',
    '<div class="pt-bar bar-j" style="height:80px;background:var(--j)" title="Jin2798: 4\u52dd"><span class="pt-n">4</span></div>')

# ---------- 4. x-axis tooltips ----------
rep('/ \u30cf\u30fc\u30e2\u30cb\u30fc\u30ba">28\u30bf\u30a4\u30c8\u30eb \u25b4',
    '/ \u30cf\u30fc\u30e2\u30cb\u30fc\u30ba / \u7802\u6f20\u3092\u8d8a\u3048\u3066 / \u30dc\u30a4\u30c3\u30b8">30\u30bf\u30a4\u30c8\u30eb \u25b4')
rep('/ \u30a2\u30eb\u30c6\u30a3\u30e1\u30c3\u30c8\u30fb\u30ec\u30fc\u30eb\u30ed\u30fc\u30c9">8\u30bf\u30a4\u30c8\u30eb \u25b4',
    '/ \u30a2\u30eb\u30c6\u30a3\u30e1\u30c3\u30c8\u30fb\u30ec\u30fc\u30eb\u30ed\u30fc\u30c9 / \u30de\u30a4\u30b7\u30c6\u30a3: \u30ed\u30fc\u30eb&\u30d3\u30eb\u30c9">9\u30bf\u30a4\u30c8\u30eb \u25b4')

# ---------- 5. gs-main new rows ----------
def winbar(cls, n):
    if n > 0:
        return ('<div class="win-bar-wrap"><span class="win-num %s">%d</span>'
                '<div class="bar-bg"><div class="bar-fill bar-%s" style="width:100%%"></div></div></div>'
                % (cls, n, cls))
    return '<div class="win-bar-wrap"><span class="win-num %s">0</span><div class="bar-bg"></div></div>' % cls

def gsrow(slug, genre, jp, en, ws, wa, wj):
    return (
'      <tr>\n'
'        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/%s/box/en_280.png" alt="" loading="lazy"><div class="gs-gametext"><span class="gtag">%s</span><a href="https://boardgamearena.com/gamepanel?game=%s" target="_blank" rel="noopener">%s</a><br><span style="font-weight:400;color:#999;font-size:.75rem">%s</span></div></div></td>\n'
'        <td>1</td>\n'
'        <td>%s</td>\n'
'        <td>%s</td>\n'
'        <td>%s</td>\n'
'      </tr>\n'
% (slug, genre, slug, jp, en, winbar("s", ws), winbar("a", wa), winbar("j", wj)))

gs_new = (
    gsrow("mycityrb", "\u3010\u30bf\u30a4\u30eb\u914d\u7f6e\u30fb\u30d1\u30ba\u30eb\u3011", "\u30de\u30a4\u30b7\u30c6\u30a3: \u30ed\u30fc\u30eb&\u30d3\u30eb\u30c9", "My City: Roll &amp; Build", 0, 0, 1) +
    gsrow("throughthedesert", "\u3010\u30a8\u30ea\u30a2\u30de\u30b8\u30e7\u30ea\u30c6\u30a3\u30fb\u9663\u53d6\u308a\u3011", "\u7802\u6f20\u3092\u8d8a\u3048\u3066", "Through the Desert", 1, 0, 0) +
    gsrow("voyages", "\u3010\u30bf\u30a4\u30eb\u914d\u7f6e\u30fb\u30d1\u30ba\u30eb\u3011", "\u30dc\u30a4\u30c3\u30b8", "Voyages", 0, 1, 0)
)
gs_anchor = '    <tbody>\n      <tr>\n        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/pointcity/'
assert html.count(gs_anchor) == 1
html = html.replace(gs_anchor, '    <tbody>\n' + gs_new + '      <tr>\n        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/pointcity/', 1)

# ---------- 6. main history renumber + insert (head region only) ----------
marker = "<!-- 4\u4eba\u6226 \u5168\u5bfe\u6226\u5c65\u6b74 -->"
idx = html.index(marker)
head, tail = html[:idx], html[idx:]

# count existing history rows
n_before = len(re.findall(r'<td>\d+</td><td class="date">', head))
assert n_before == 127, "history rows=%d" % n_before

head = re.sub(r'<td>(\d+)</td><td class="date">',
              lambda m: '<td>%d</td><td class="date">' % (int(m.group(1)) + 3), head)

def hrow(num, date, rel, slug, jp, en, mins, rows):
    # rows: list of (badge, pcls, name, score)
    rr = ""
    for badge, pcls, name, score in rows:
        rr += ('          <div class="rrow"><span class="badge %s">%s</span>'
               '<span class="p-%s">%s</span><span class="score">%spt</span></div>\n'
               % (badge, {"b1":"1\u4f4d","b2":"2\u4f4d","b3":"3\u4f4d"}[badge], pcls, name, score))
    return (
'      <tr>\n'
'        <td>%d</td><td class="date">%s<br>%s</td>\n'
'        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/%s/box/en_280.png" alt="" loading="lazy"></td>\n'
'        <td class="game-name"><a href="https://boardgamearena.com/gamepanel?game=%s" target="_blank" rel="noopener">%s</a><br><span style="font-weight:400;color:#999;font-size:.78rem">%s</span></td>\n'
'        <td class="pt-time">%d</td>\n'
'        <td><div class="rank">\n%s        </div></td>\n'
'      </tr>\n\n'
% (num, date, rel, slug, slug, jp, en, mins, rr))

hon = "\uff08\u672c\u65e5\uff09"  # （本日）
new_hist = (
    hrow(1, "2026-12-12", hon, "mycityrb", "\u30de\u30a4\u30b7\u30c6\u30a3: \u30ed\u30fc\u30eb&\u30d3\u30eb\u30c9", "My City: Roll &amp; Build", 40,
         [("b1","j","Jin2798","302"), ("b2","s","sasuken2999","294"), ("b3","a","aohige nagoya","284")]) +
    hrow(2, "2026-12-12", hon, "throughthedesert", "\u7802\u6f20\u3092\u8d8a\u3048\u3066", "Through the Desert", 20,
         [("b1","s","sasuken2999","78"), ("b2","a","aohige nagoya","71"), ("b3","j","Jin2798","63")]) +
    hrow(3, "2026-12-11", "\uff081\u65e5\u524d\uff09", "voyages", "\u30dc\u30a4\u30c3\u30b8", "Voyages", 20,
         [("b1","a","aohige nagoya","49"), ("b2","j","Jin2798","35"), ("b3","s","sasuken2999","22")])
)
h_anchor = '      <tr>\n        <td>4</td><td class="date">2026-12-05<br>\uff08\u672c\u65e5\uff09</td>\n        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/pointcity/'
assert head.count(h_anchor) == 1, "h_anchor count=%d" % head.count(h_anchor)
head = head.replace(h_anchor, new_hist + '      <tr>\n        <td>4</td><td class="date">2026-12-05<br>\uff08\u672c\u65e5\uff09</td>\n        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/pointcity/', 1)

html = head + tail

# ---------- 7. relative dates recompute (both tables) ----------
def relrepl(m):
    pre, y, mo, d, mid, close = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5), m.group(6)
    diff = (today - datetime.date(y, mo, d)).days
    rel = "\u672c\u65e5" if diff == 0 else ("%d\u65e5\u524d" % diff)
    return "%s%04d-%02d-%02d%s%s%s" % (pre, y, mo, d, mid, rel, close)

html = re.sub(r'(<td class="date">)(\d{4})-(\d{2})-(\d{2})(<br>\uff08)[^\uff09]*(\uff09</td>)', relrepl, html)

# ---------- verify ----------
assert html != orig
nums = [int(x) for x in re.findall(r'<td>(\d+)</td><td class="date">', html[:html.index(marker)])]
assert sorted(nums) == list(range(1, 131)), "nums bad: max=%s len=%d" % (max(nums), len(nums))
assert html.count('<div class="total-num">130</div>') == 1
assert html.count('gamemedia/mycityrb/') == 2   # gs + history thumb
assert html.count('gamemedia/throughthedesert/') == 2
assert html.count('gamemedia/voyages/') == 2

with io.open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("OK main history rows =", len(nums), "max =", max(nums))
print("done")
