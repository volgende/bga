# -*- coding: utf-8 -*-
# 2026-12-31 対戦成績更新（+4戦 計138戦）
# 新規4戦（すべて2026-12-31）:
#   スカルキング(skullking,既存,20分): 1位Jin270 / 2位sasuken180 / 3位aohige160
#   ウェルカム・トゥ(welcometo,新規12分→10分): 1位sasuken81 / 2位aohige67 / 3位Jin52
#   セレニティ(serenity,新規6分→10分): 1位タイ sasuken18 & Jin18 / 3位aohige17
#   オーディンの祝祭(feastforodin,新規63分→60分): 1位sasuken72 / 2位aohige44 / 3位Jin19
import re, io

p = r"G:\マイドライブ\70_ClaudeCodeWork\01_プロジェクト\20260419_ボードゲームアリーナ対戦成績\bga_results.html"
with io.open(p, encoding="utf-8") as f:
    h = f.read()
orig = h

def rep(old, new, n=1):
    global h
    c = h.count(old)
    assert c == n, "期待%d件, 実際%d件: %r" % (n, c, old[:70])
    h = h.replace(old, new)

# ---- 1. 相対日付を一括 +5日（前回集計12-26 → 今回12-31）----
def plus5(m):
    return "（%d日前）" % (int(m.group(1)) + 5)
h, nday = re.subn(r"（(\d+)日前）", plus5, h)
assert nday > 100, "相対日付置換数が少なすぎ: %d" % nday

# ---- 2. ヘッダー集計日 ----
rep("の3人のみが参加した対戦（2026-12-26 集計）", "の3人のみが参加した対戦（2026-12-31 集計）")

# ---- 3. カード（1位/2位/3位）----
# sasuken: 47/50/37 -> 50/51/37
rep(
'''    <div class="card-player s">sasuken2999</div>
    <div class="rank-breakdown">
      <div class="rank-item">
        <span class="medal medal-1">1位</span>
        <span class="rank-count s">47</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-2">2位</span>
        <span class="rank-count c2">50</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-3">3位</span>
        <span class="rank-count c3">37</span>
      </div>
    </div>''',
'''    <div class="card-player s">sasuken2999</div>
    <div class="rank-breakdown">
      <div class="rank-item">
        <span class="medal medal-1">1位</span>
        <span class="rank-count s">50</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-2">2位</span>
        <span class="rank-count c2">51</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-3">3位</span>
        <span class="rank-count c3">37</span>
      </div>
    </div>''')

# aohige: 52/51/31 -> 52/53/33
rep(
'''    <div class="card-player a">aohige nagoya</div>
    <div class="rank-breakdown">
      <div class="rank-item">
        <span class="medal medal-1">1位</span>
        <span class="rank-count a">52</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-2">2位</span>
        <span class="rank-count c2">51</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-3">3位</span>
        <span class="rank-count c3">31</span>
      </div>
    </div>''',
'''    <div class="card-player a">aohige nagoya</div>
    <div class="rank-breakdown">
      <div class="rank-item">
        <span class="medal medal-1">1位</span>
        <span class="rank-count a">52</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-2">2位</span>
        <span class="rank-count c2">53</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-3">3位</span>
        <span class="rank-count c3">33</span>
      </div>
    </div>''')

# Jin: 38/46/50 -> 40/46/52
rep(
'''    <div class="card-player j">Jin2798</div>
    <div class="rank-breakdown">
      <div class="rank-item">
        <span class="medal medal-1">1位</span>
        <span class="rank-count j">38</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-2">2位</span>
        <span class="rank-count c2">46</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-3">3位</span>
        <span class="rank-count c3">50</span>
      </div>
    </div>''',
'''    <div class="card-player j">Jin2798</div>
    <div class="rank-breakdown">
      <div class="rank-item">
        <span class="medal medal-1">1位</span>
        <span class="rank-count j">40</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-2">2位</span>
        <span class="rank-count c2">46</span>
      </div>
      <div class="rank-item">
        <span class="medal medal-3">3位</span>
        <span class="rank-count c3">52</span>
      </div>
    </div>''')

# ---- 4. N戦中 / 総対戦数 ----
assert h.count("134戦中") == 3
h = h.replace("134戦中", "138戦中")
rep('<div class="total-num">134</div>', '<div class="total-num">138</div>')

# ---- 5. ゲーム別成績（gs-main）----
# 5a. skullking 既存行: 6戦 a2(33%)/j4(67%) -> 7戦 a2(29%)/j5(71%)
rep(
'''<a href="https://boardgamearena.com/gamepanel?game=skullking" target="_blank" rel="noopener">スカルキング</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Skull King</span></div></div></td>
        <td>6</td>
        <td><div class="win-bar-wrap"><span class="win-num s">0</span><div class="bar-bg"></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num a">2</span><div class="bar-bg"><div class="bar-fill bar-a" style="width:33%"></div></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num j">4</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:67%"></div></div></div></td>''',
'''<a href="https://boardgamearena.com/gamepanel?game=skullking" target="_blank" rel="noopener">スカルキング</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Skull King</span></div></div></td>
        <td>7</td>
        <td><div class="win-bar-wrap"><span class="win-num s">0</span><div class="bar-bg"></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num a">2</span><div class="bar-bg"><div class="bar-fill bar-a" style="width:29%"></div></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num j">5</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:71%"></div></div></div></td>''')

# 5b. 新規3タイトルを gs-main 先頭(アースの前)に挿入
gs_new = '''      <tr>
        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/welcometo/box/en_280.png" alt="" loading="lazy"><div class="gs-gametext"><span class="gtag">【タイル配置・パズル】</span><a href="https://boardgamearena.com/gamepanel?game=welcometo" target="_blank" rel="noopener">ウェルカム・トゥ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Welcome To...</span></div></div></td>
        <td>1</td>
        <td><div class="win-bar-wrap"><span class="win-num s">1</span><div class="bar-bg"><div class="bar-fill bar-s" style="width:100%"></div></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num a">0</span><div class="bar-bg"></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num j">0</span><div class="bar-bg"></div></div></td>
      </tr>
      <tr>
        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/serenity/box/en_280.png" alt="" loading="lazy"><div class="gs-gametext"><span class="gtag">【スピード・アクション・パズル】</span><a href="https://boardgamearena.com/gamepanel?game=serenity" target="_blank" rel="noopener">セレニティ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Serenity</span></div></div></td>
        <td>1</td>
        <td><div class="win-bar-wrap"><span class="win-num s">1</span><div class="bar-bg"><div class="bar-fill bar-s" style="width:100%"></div></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num a">0</span><div class="bar-bg"></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num j">1</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:100%"></div></div></div></td>
      </tr>
      <tr>
        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/feastforodin/box/en_280.png" alt="" loading="lazy"><div class="gs-gametext"><span class="gtag">【ワーカープレイス】</span><a href="https://boardgamearena.com/gamepanel?game=feastforodin" target="_blank" rel="noopener">オーディンの祝祭</a><br><span style="font-weight:400;color:#999;font-size:.75rem">A Feast for Odin</span></div></div></td>
        <td>1</td>
        <td><div class="win-bar-wrap"><span class="win-num s">1</span><div class="bar-bg"><div class="bar-fill bar-s" style="width:100%"></div></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num a">0</span><div class="bar-bg"></div></div></td>
        <td><div class="win-bar-wrap"><span class="win-num j">0</span><div class="bar-bg"></div></div></td>
      </tr>
'''
anchor = '''    <tbody>
      <tr>
        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/earth/box/en_280.png"'''
rep(anchor, '    <tbody>\n' + gs_new + '      <tr>\n        <td><div class="gs-gamecell"><img class="gs-thumb" src="https://x.boardgamearena.net/data/gamemedia/earth/box/en_280.png"')

# ---- 6. プレイ時間別グラフ ----
# 10分: s10->12, j6->7
rep(
'''            <!-- 10分: s=10(200px), a=4(80px), j=6(120px) -->
            <div class="pt-group">
              <div class="pt-bar bar-s" style="height:200px;background:var(--s)" title="sasuken2999: 10勝"><span class="pt-n">10</span></div>
              <div class="pt-bar bar-a" style="height:80px;background:var(--a)" title="aohige nagoya: 4勝"><span class="pt-n">4</span></div>
              <div class="pt-bar bar-j" style="height:120px;background:var(--j)" title="Jin2798: 6勝"><span class="pt-n">6</span></div>
            </div>''',
'''            <!-- 10分: s=12(240px), a=4(80px), j=7(140px) -->
            <div class="pt-group">
              <div class="pt-bar bar-s" style="height:240px;background:var(--s)" title="sasuken2999: 12勝"><span class="pt-n">12</span></div>
              <div class="pt-bar bar-a" style="height:80px;background:var(--a)" title="aohige nagoya: 4勝"><span class="pt-n">4</span></div>
              <div class="pt-bar bar-j" style="height:140px;background:var(--j)" title="Jin2798: 7勝"><span class="pt-n">7</span></div>
            </div>''')

# 20分: j17->18
rep(
'''            <!-- 20分: s=21(420px), a=15(300px), j=17(340px) -->
            <div class="pt-group">
              <div class="pt-bar bar-s" style="height:420px;background:var(--s)" title="sasuken2999: 21勝"><span class="pt-n">21</span></div>
              <div class="pt-bar bar-a" style="height:300px;background:var(--a)" title="aohige nagoya: 15勝"><span class="pt-n">15</span></div>
              <div class="pt-bar bar-j" style="height:340px;background:var(--j)" title="Jin2798: 17勝"><span class="pt-n">17</span></div>
            </div>''',
'''            <!-- 20分: s=21(420px), a=15(300px), j=18(360px) -->
            <div class="pt-group">
              <div class="pt-bar bar-s" style="height:420px;background:var(--s)" title="sasuken2999: 21勝"><span class="pt-n">21</span></div>
              <div class="pt-bar bar-a" style="height:300px;background:var(--a)" title="aohige nagoya: 15勝"><span class="pt-n">15</span></div>
              <div class="pt-bar bar-j" style="height:360px;background:var(--j)" title="Jin2798: 18勝"><span class="pt-n">18</span></div>
            </div>''')

# 60分: s1->2
rep(
'''            <!-- 60分: s=1(20px), a=1(20px), j=1(20px) -->
            <div class="pt-group">
              <div class="pt-bar bar-s" style="height:20px;background:var(--s)" title="sasuken2999: 1勝"><span class="pt-n">1</span></div>
              <div class="pt-bar bar-a" style="height:20px;background:var(--a)" title="aohige nagoya: 1勝"><span class="pt-n">1</span></div>
              <div class="pt-bar bar-j" style="height:20px;background:var(--j)" title="Jin2798: 1勝"><span class="pt-n">1</span></div>
            </div>''',
'''            <!-- 60分: s=2(40px), a=1(20px), j=1(20px) -->
            <div class="pt-group">
              <div class="pt-bar bar-s" style="height:40px;background:var(--s)" title="sasuken2999: 2勝"><span class="pt-n">2</span></div>
              <div class="pt-bar bar-a" style="height:20px;background:var(--a)" title="aohige nagoya: 1勝"><span class="pt-n">1</span></div>
              <div class="pt-bar bar-j" style="height:20px;background:var(--j)" title="Jin2798: 1勝"><span class="pt-n">1</span></div>
            </div>''')

# X軸ラベル: 10分 11->13タイトル（ウェルカム・トゥ/セレニティ追加）
rep(
'<span class="pt-xg" title="YRO / レース・フォー・ザ・ギャラクシー / ディジットコード / ディギング・フォー・ダイノス / カルヌタ / スペースベース / トリオ / それはオレの牧場だ！ / ザ・ラスト / ヒューゴ / ポイントシティ">11タイトル ▴</span>',
'<span class="pt-xg" title="YRO / レース・フォー・ザ・ギャラクシー / ディジットコード / ディギング・フォー・ダイノス / カルヌタ / スペースベース / トリオ / それはオレの牧場だ！ / ザ・ラスト / ヒューゴ / ポイントシティ / ウェルカム・トゥ / セレニティ">13タイトル ▴</span>')

# X軸ラベル: 60分 1->2タイトル（オーディンの祝祭追加）
rep(
'<span class="pt-xg" title="グレート・ウエスタン・トレイル">1タイトル ▴</span>',
'<span class="pt-xg" title="グレート・ウエスタン・トレイル / オーディンの祝祭">2タイトル ▴</span>')

# ---- 7. 全対戦履歴（メイン=最初のht表）に新規4行を先頭挿入 + 採番 ----
ht_start = h.index('<table class="ht">')
tbody_open = h.index('<tbody>', ht_start) + len('<tbody>')
tbody_close = h.index('</tbody>', tbody_open)

hist_new = '''

      <tr>
        <td>1</td><td class="date">2026-12-31<br>（本日）</td>
        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/skullking/box/en_280.png" alt="" loading="lazy"></td>
        <td class="game-name"><a href="https://boardgamearena.com/gamepanel?game=skullking" target="_blank" rel="noopener">スカルキング</a><br><span style="font-weight:400;color:#999;font-size:.78rem">Skull King</span></td>
        <td class="pt-time">20</td>
        <td><div class="rank">
          <div class="rrow"><span class="badge b1">1位</span><span class="p-j">Jin2798</span><span class="score">270pt</span></div>
          <div class="rrow"><span class="badge b2">2位</span><span class="p-s">sasuken2999</span><span class="score">180pt</span></div>
          <div class="rrow"><span class="badge b3">3位</span><span class="p-a">aohige nagoya</span><span class="score">160pt</span></div>
        </div></td>
      </tr>

      <tr>
        <td>2</td><td class="date">2026-12-31<br>（本日）</td>
        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/welcometo/box/en_280.png" alt="" loading="lazy"></td>
        <td class="game-name"><a href="https://boardgamearena.com/gamepanel?game=welcometo" target="_blank" rel="noopener">ウェルカム・トゥ</a><br><span style="font-weight:400;color:#999;font-size:.78rem">Welcome To...</span></td>
        <td class="pt-time">10</td>
        <td><div class="rank">
          <div class="rrow"><span class="badge b1">1位</span><span class="p-s">sasuken2999</span><span class="score">81pt</span></div>
          <div class="rrow"><span class="badge b2">2位</span><span class="p-a">aohige nagoya</span><span class="score">67pt</span></div>
          <div class="rrow"><span class="badge b3">3位</span><span class="p-j">Jin2798</span><span class="score">52pt</span></div>
        </div></td>
      </tr>

      <tr>
        <td>3</td><td class="date">2026-12-31<br>（本日）</td>
        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/serenity/box/en_280.png" alt="" loading="lazy"></td>
        <td class="game-name"><a href="https://boardgamearena.com/gamepanel?game=serenity" target="_blank" rel="noopener">セレニティ</a><br><span style="font-weight:400;color:#999;font-size:.78rem">Serenity</span></td>
        <td class="pt-time">10</td>
        <td><div class="rank">
          <div class="rrow"><span class="badge b1">1位</span><span class="p-s">sasuken2999</span><span class="score">18pt</span></div>
          <div class="rrow"><span class="badge b1">1位</span><span class="p-j">Jin2798</span><span class="score">18pt</span></div>
          <div class="rrow"><span class="badge b3">3位</span><span class="p-a">aohige nagoya</span><span class="score">17pt</span></div>
        </div></td>
      </tr>

      <tr>
        <td>4</td><td class="date">2026-12-31<br>（本日）</td>
        <td class="ht-thumb-cell"><img class="ht-thumb" src="https://x.boardgamearena.net/data/gamemedia/feastforodin/box/en_280.png" alt="" loading="lazy"></td>
        <td class="game-name"><a href="https://boardgamearena.com/gamepanel?game=feastforodin" target="_blank" rel="noopener">オーディンの祝祭</a><br><span style="font-weight:400;color:#999;font-size:.78rem">A Feast for Odin</span></td>
        <td class="pt-time">60</td>
        <td><div class="rank">
          <div class="rrow"><span class="badge b1">1位</span><span class="p-s">sasuken2999</span><span class="score">72pt</span></div>
          <div class="rrow"><span class="badge b2">2位</span><span class="p-a">aohige nagoya</span><span class="score">44pt</span></div>
          <div class="rrow"><span class="badge b3">3位</span><span class="p-j">Jin2798</span><span class="score">19pt</span></div>
        </div></td>
      </tr>
'''

main_body = h[tbody_open:tbody_close]
new_body = hist_new + main_body
# 採番: 各行の先頭 <td>N</td><td class="date"> を 1..n に振り直し
counter = [0]
def renum(m):
    counter[0] += 1
    return "<td>%d</td><td class=\"date\">" % counter[0]
new_body = re.sub(r'<td>\d+</td><td class="date">', renum, new_body)
assert counter[0] == 138, "メイン履歴行数 = %d (138期待)" % counter[0]
h = h[:tbody_open] + new_body + h[tbody_close:]

# ---- 書き込み ----
assert h != orig
with io.open(p, "w", encoding="utf-8") as f:
    f.write(h)

# ---- 自己検証 ----
print("OK total-num =", h.count('<div class="total-num">138</div>'))
print("OK 138戦中 =", h.count("138戦中"))
print("OK 集計日 =", h.count("2026-12-31 集計"))
print("OK メイン履歴行数 =", counter[0])
# gs-main win-num 合計（gs-mainテーブル範囲）
gs0 = h.index('id="gs-main"'); gs1 = h.index('</table>', gs0)
seg = h[gs0:gs1]
s_sum = sum(int(x) for x in re.findall(r'win-num s">(\d+)<', seg))
a_sum = sum(int(x) for x in re.findall(r'win-num a">(\d+)<', seg))
j_sum = sum(int(x) for x in re.findall(r'win-num j">(\d+)<', seg))
print("gs-main win合計 s/a/j =", s_sum, a_sum, j_sum, "(期待 50/52/40)")
assert (s_sum, a_sum, j_sum) == (50, 52, 40)
# チャート pt-n 合計
c0 = h.index('id="ms-chart"'); c1 = h.index('pt-xlabels', c0)
pt = [int(x) for x in re.findall(r'pt-n">(\d+)<', h[c0:c1])]
print("チャート pt-n 合計 =", sum(pt), "(期待 142 = 138戦+4タイ)")
assert sum(pt) == 142
print("DONE")
