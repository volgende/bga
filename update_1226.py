# -*- coding: utf-8 -*-
import re, io, datetime

path = r"G:\マイドライブ\70_ClaudeCodeWork\01_プロジェクト\20260419_ボードゲームアリーナ対戦成績\bga_results.html"
html = io.open(path, encoding="utf-8").read()
orig = html
today = datetime.date(2026, 12, 26)

def rep(old, new, n=1):
    global html
    c = html.count(old)
    assert c == n, "count=%d (expected %d) for: %r" % (c, n, old[:70])
    html = html.replace(old, new)

# ---------- 1. header date ----------
rep("の3人のみが参加した対戦（2026-12-12 集計）", "の3人のみが参加した対戦（2026-12-26 集計）")

# ---------- 2. cards ----------
# 2位(c2) : do aohige(50->51) before sasuken(48->50) to avoid 50-collision
rep('<span class="rank-count c2">50</span>', '<span class="rank-count c2">51</span>')  # aohige
rep('<span class="rank-count c2">48</span>', '<span class="rank-count c2">50</span>')  # sasuken
rep('<span class="rank-count c2">45</span>', '<span class="rank-count c2">46</span>')  # jin
# 3位(c3)
rep('<span class="rank-count c3">36</span>', '<span class="rank-count c3">37</span>')  # sasuken
rep('<span class="rank-count c3">30</span>', '<span class="rank-count c3">31</span>')  # aohige
rep('<span class="rank-count c3">48</span>', '<span class="rank-count c3">50</span>')  # jin
# 1位 (unique class)
rep('<span class="rank-count s">46</span>', '<span class="rank-count s">47</span>')
rep('<span class="rank-count a">50</span>', '<span class="rank-count a">52</span>')
rep('<span class="rank-count j">37</span>', '<span class="rank-count j">38</span>')
# sub / total
rep('<div class="card-sub">130戦中</div>', '<div class="card-sub">134戦中</div>', 3)
rep('<div class="total-num">130</div>', '<div class="total-num">134</div>')

# ---------- 3. chart scale 20 -> 22 ----------
# CSS heights
rep('padding-top: 0; height: 380px; padding-bottom: 0; box-sizing: border-box;',
    'padding-top: 0; height: 420px; padding-bottom: 0; box-sizing: border-box;')
rep('    height: 420px; position: relative; border-left: 2px solid #ccc;',
    '    height: 460px; position: relative; border-left: 2px solid #ccc;')
rep('    display: flex; height: 400px; align-items: flex-end;',
    '    display: flex; height: 440px; align-items: flex-end;')
rep('  .pt-group { flex: 1; display: flex; align-items: flex-end; justify-content: center; gap: 4px; height: 400px; }',
    '  .pt-group { flex: 1; display: flex; align-items: flex-end; justify-content: center; gap: 4px; height: 440px; }')
# yaxis comment + add 22 label
rep('  <!-- Y軸ラベル: 上から 20,18,16,14,12,10,8,6,4,2（400px ÷ 10段階 = 40px/段） -->',
    '  <!-- Y軸ラベル: 上から 22,20,18,16,14,12,10,8,6,4,2（440px ÷ 11段階 = 40px/段） -->')
rep('      <div class="pt-yaxis">\n        <span class="pt-yl">20</span>',
    '      <div class="pt-yaxis">\n        <span class="pt-yl">22</span>\n        <span class="pt-yl">20</span>')
# gridlines: replace whole block (10 -> 11 lines)
gl_old = ('          <div class="pt-gl" style="top:20px"  title="20勝ライン"></div><!-- 20wins -->\n'
          '          <div class="pt-gl" style="top:60px"  title="18勝ライン"></div><!-- 18wins -->\n'
          '          <div class="pt-gl" style="top:100px" title="16勝ライン"></div><!-- 16wins -->\n'
          '          <div class="pt-gl" style="top:140px" title="14勝ライン"></div><!-- 14wins -->\n'
          '          <div class="pt-gl" style="top:180px" title="12勝ライン"></div><!-- 12wins -->\n'
          '          <div class="pt-gl" style="top:220px" title="10勝ライン"></div><!-- 10wins -->\n'
          '          <div class="pt-gl" style="top:260px" title="8勝ライン"></div><!-- 8wins -->\n'
          '          <div class="pt-gl" style="top:300px" title="6勝ライン"></div><!-- 6wins -->\n'
          '          <div class="pt-gl" style="top:340px" title="4勝ライン"></div><!-- 4wins -->\n'
          '          <div class="pt-gl" style="top:380px" title="2勝ライン"></div><!-- 2wins -->')
gl_new = ('          <div class="pt-gl" style="top:20px"  title="22勝ライン"></div><!-- 22wins -->\n'
          '          <div class="pt-gl" style="top:60px"  title="20勝ライン"></div><!-- 20wins -->\n'
          '          <div class="pt-gl" style="top:100px" title="18勝ライン"></div><!-- 18wins -->\n'
          '          <div class="pt-gl" style="top:140px" title="16勝ライン"></div><!-- 16wins -->\n'
          '          <div class="pt-gl" style="top:180px" title="14勝ライン"></div><!-- 14wins -->\n'
          '          <div class="pt-gl" style="top:220px" title="12勝ライン"></div><!-- 12wins -->\n'
          '          <div class="pt-gl" style="top:260px" title="10勝ライン"></div><!-- 10wins -->\n'
          '          <div class="pt-gl" style="top:300px" title="8勝ライン"></div><!-- 8wins -->\n'
          '          <div class="pt-gl" style="top:340px" title="6勝ライン"></div><!-- 6wins -->\n'
          '          <div class="pt-gl" style="top:380px" title="4勝ライン"></div><!-- 4wins -->\n'
          '          <div class="pt-gl" style="top:420px" title="2勝ライン"></div><!-- 2wins -->')
rep(gl_old, gl_new)
# bars: 20分 sasuken 20->21, jin 16->17 ; 30分 aohige 9->11
rep('<!-- 20分: s=20(400px), a=15(300px), j=16(320px) -->',
    '<!-- 20分: s=21(420px), a=15(300px), j=17(340px) -->')
rep('<div class="pt-bar bar-s" style="height:400px;background:var(--s)" title="sasuken2999: 20勝"><span class="pt-n">20</span></div>',
    '<div class="pt-bar bar-s" style="height:420px;background:var(--s)" title="sasuken2999: 21勝"><span class="pt-n">21</span></div>')
rep('<div class="pt-bar bar-j" style="height:320px;background:var(--j)" title="Jin2798: 16勝"><span class="pt-n">16</span></div>',
    '<div class="pt-bar bar-j" style="height:340px;background:var(--j)" title="Jin2798: 17勝"><span class="pt-n">17</span></div>')
rep('<!-- 30分: s=6(120px), a=9(180px), j=6(120px) -->',
    '<!-- 30分: s=6(120px), a=11(220px), j=6(120px) -->')
rep('<div class="pt-bar bar-a" style="height:180px;background:var(--a)" title="aohige nagoya: 9勝"><span class="pt-n">9</span></div>',
    '<div class="pt-bar bar-a" style="height:220px;background:var(--a)" title="aohige nagoya: 11勝"><span class="pt-n">11</span></div>')

# ---------- 4. x-axis 30分 : add アース ----------
rep('/ 軍扇">13タイトル ▴', '/ 軍扇 / アース">14タイトル ▴')

# ---------- 5. gs-main updates ----------
# castlecombo n4->5 : s 25%->20%, a win3->4 75%->80%
rep('game=castlecombo" target="_blank" rel="noopener">キャッスルコンボ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Castle Combo</span></div></div></td>\n        <td>4</td>\n        <td><div class="win-bar-wrap"><span class="win-num s">1</span><div class="bar-bg"><div class="bar-fill bar-s" style="width:25%"></div></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num a">3</span><div class="bar-bg"><div class="bar-fill bar-a" style="width:75%"></div></div></div></td>',
    'game=castlecombo" target="_blank" rel="noopener">キャッスルコンボ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Castle Combo</span></div></div></td>\n        <td>5</td>\n        <td><div class="win-bar-wrap"><span class="win-num s">1</span><div class="bar-bg"><div class="bar-fill bar-s" style="width:20%"></div></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num a">4</span><div class="bar-bg"><div class="bar-fill bar-a" style="width:80%"></div></div></div></td>')
# challengersbeachcup n1->2 : s 0->1 50%, j 100%->50%
rep('game=challengersbeachcup" target="_blank" rel="noopener">チャレンジャーズ！ビーチカップ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Challengers! beachcup</span></div></div></td>\n        <td>1</td>\n        <td><div class="win-bar-wrap"><span class="win-num s">0</span><div class="bar-bg"></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num a">0</span><div class="bar-bg"></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num j">1</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:100%"></div></div></div></td>',
    'game=challengersbeachcup" target="_blank" rel="noopener">チャレンジャーズ！ビーチカップ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Challengers! beachcup</span></div></div></td>\n        <td>2</td>\n        <td><div class="win-bar-wrap"><span class="win-num s">1</span><div class="bar-bg"><div class="bar-fill bar-s" style="width:50%"></div></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num a">0</span><div class="bar-bg"></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num j">1</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:50%"></div></div></div></td>')
# skullking n5->6 : a 40%->33%, j win3->4 60%->67%
rep('game=skullking" target="_blank" rel="noopener">スカルキング</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Skull King</span></div></div></td>\n        <td>5</td>\n        <td><div class="win-bar-wrap"><span class="win-num s">0</span><div class="bar-bg"></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num a">2</span><div class="bar-bg"><div class="bar-fill bar-a" style="width:40%"></div></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num j">3</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:60%"></div></div></div></td>',
    'game=skullking" target="_blank" rel="noopener">スカルキング</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Skull King</span></div></div></td>\n        <td>6</td>\n        <td><div class="win-bar-wrap"><span class="win-num s">0</span><div class="bar-bg"></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num a">2</span><div class="bar-bg"><div class="bar-fill bar-a" style="width:33%"></div></div></div></td>\n        <td><div class="win-bar-wrap"><span class="win-num j">4</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:67%"></div></div></div></td>')
# earth : new gs-main row (insert before mycityrb)
earth_gs = ('      <tr>\n'
'        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/earth/box/en_280.png" alt="" loading="lazy"><div class="gs-gametext"><span class="gtag">【エンジンビルド・拡大再生産】</span><a href="https://boardgamearena.com/gamepanel?game=earth" target="_blank" rel="noopener">アース</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Earth</span></div></div></td>\n'
'        <td>1</td>\n'
'        <td><div class="win-bar-wrap"><span class="win-num s">0</span><div class="bar-bg"></div></div></td>\n'
'        <td><div class="win-bar-wrap"><span class="win-num a">1</span><div class="bar-bg"><div class="bar-fill bar-a" style="width:100%"></div></div></div></td>\n'
'        <td><div class="win-bar-wrap"><span class="win-num j">0</span><div class="bar-bg"></div></div></td>\n'
'      </tr>\n')
gs_anchor = '    <tbody>\n      <tr>\n        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/mycityrb/'
rep(gs_anchor, '    <tbody>\n' + earth_gs + '      <tr>\n        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/mycityrb/')

# ---------- 6. history renumber +4 + insert 4 rows (head region) ----------
marker = "<!-- 4人戦 全対戦履歴 -->"
idx = html.index(marker)
head, tail = html[:idx], html[idx:]
n_before = len(re.findall(r'<td>\d+</td><td class="date">', head))
assert n_before == 130, "history rows=%d" % n_before
head = re.sub(r'<td>(\d+)</td><td class="date">',
              lambda m: '<td>%d</td><td class="date">' % (int(m.group(1)) + 4), head)

def hrow(num, date, rel, slug, jp, en, mins, rows):
    rr = ""
    bmap = {"b1": "1位", "b2": "2位", "b3": "3位"}
    for badge, pcls, name, score in rows:
        rr += ('          <div class="rrow"><span class="badge %s">%s</span>'
               '<span class="p-%s">%s</span><span class="score">%spt</span></div>\n'
               % (badge, bmap[badge], pcls, name, score))
    return (
'      <tr>\n'
'        <td>%d</td><td class="date">%s<br>%s</td>\n'
'        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/%s/box/en_280.png" alt="" loading="lazy"></td>\n'
'        <td class="game-name"><a href="https://boardgamearena.com/gamepanel?game=%s" target="_blank" rel="noopener">%s</a><br><span style="font-weight:400;color:#999;font-size:.78rem">%s</span></td>\n'
'        <td class="pt-time">%d</td>\n'
'        <td><div class="rank">\n%s        </div></td>\n'
'      </tr>\n\n'
% (num, date, rel, slug, slug, jp, en, mins, rr))

d25 = "2026-12-25"; r1 = "（1日前）"
new_hist = (
    hrow(1, d25, r1, "castlecombo", "キャッスルコンボ", "Castle Combo", 30,
         [("b1","a","aohige nagoya","98"), ("b2","j","Jin2798","72"), ("b3","s","sasuken2999","72")]) +
    hrow(2, d25, r1, "challengersbeachcup", "チャレンジャーズ！ビーチカップ", "Challengers! beachcup", 20,
         [("b1","s","sasuken2999","1"), ("b2","a","aohige nagoya","0"), ("b3","j","Jin2798","-1")]) +
    hrow(3, d25, r1, "skullking", "スカルキング", "Skull King", 20,
         [("b1","j","Jin2798","245"), ("b2","s","sasuken2999","110"), ("b3","a","aohige nagoya","95")]) +
    hrow(4, d25, r1, "earth", "アース", "Earth", 30,
         [("b1","a","aohige nagoya","197"), ("b2","s","sasuken2999","164"), ("b3","j","Jin2798","112")])
)
h_anchor = ('      <tr>\n        <td>5</td><td class="date">2026-12-12<br>（本日）</td>\n'
            '        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/mycityrb/')
assert head.count(h_anchor) == 1, "h_anchor count=%d" % head.count(h_anchor)
head = head.replace(h_anchor, new_hist + h_anchor, 1)
html = head + tail

# ---------- 7. relative dates recompute ----------
def relrepl(m):
    pre, y, mo, d, mid, close = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5), m.group(6)
    diff = (today - datetime.date(y, mo, d)).days
    rel = "本日" if diff == 0 else ("%d日前" % diff)
    return "%s%04d-%02d-%02d%s%s%s" % (pre, y, mo, d, mid, rel, close)
html = re.sub(r'(<td class="date">)(\d{4})-(\d{2})-(\d{2})(<br>（)[^）]*(）</td>)', relrepl, html)

# ---------- verify ----------
assert html != orig
nums = [int(x) for x in re.findall(r'<td>(\d+)</td><td class="date">', html[:html.index(marker)])]
assert sorted(nums) == list(range(1, 135)), "nums bad max=%s len=%d" % (max(nums), len(nums))
assert html.count('<div class="total-num">134</div>') == 1
assert html.count('gamemedia/earth/') == 2
io.open(path, "w", encoding="utf-8").write(html)
print("OK history rows =", len(nums), "max =", max(nums))
print("done")
