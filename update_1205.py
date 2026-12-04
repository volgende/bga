# -*- coding: utf-8 -*-
import re
from datetime import date, datetime

path = r"bga_results.html"
with open(path, encoding='utf-8') as f:
    html = f.read()

today = date(2026, 12, 5)

# ════ 新規5戦（すべて3人戦）════
#  1 ポイントシティ(pointcity,10分,新)       12/05 1位aohige47/2位sas39/3位Jin34   W:aohige
#  2 トリオ(trio,10分,既存)                  12/05 1位sas1/2位Jin0/2位aohige0(タイ) W:sas
#  3 トリオ(trio,10分,既存)                  12/05 1位sas1/2位Jin0/2位aohige0(タイ) W:sas
#  4 ブラス:ランカシャー(brasslancashire,70分,新※新バケット) 12/05 1位sas101/2位Jin77/3位aohige56 W:sas
#  5 ポイントシティ(pointcity,10分,新)       12/04 1位sas64/2位Jin35/3位aohige31    W:sas

# ── 1. ヘッダー ──
html = html.replace('2026-11-27 集計', '2026-12-05 集計')

# ── 2. 相対日付（today=2026-12-05） ──
def upd_date(m):
    d = datetime.strptime(m.group(1), '%Y-%m-%d').date()
    n = (today - d).days
    return f'<td class="date">{m.group(1)}<br>（{"本日" if n==0 else str(n)+"日前"}）</td>'
html = re.sub(r'<td class="date">(\d{4}-\d{2}-\d{2})<br>（[^）]+）</td>', upd_date, html)

# ── 3. メインカード 122→127 ──
# sasuken 41/46/35→45/47/35, aohige 48/47/27→49/49/29, Jin 36/40/46→36/44/47
html = html.replace('<span class="rank-count s">41</span>', '<span class="rank-count s">45</span>')  # sas 1位
html = html.replace('<span class="rank-count a">48</span>', '<span class="rank-count a">49</span>')  # aohige 1位
# c2: aohige 47→49 を sasuken 46→47 より先に
html = html.replace('<span class="rank-count c2">47</span>', '<span class="rank-count c2">49</span>')  # aohige c2
html = html.replace('<span class="rank-count c2">46</span>', '<span class="rank-count c2">47</span>')  # sas c2
html = html.replace('<span class="rank-count c2">40</span>', '<span class="rank-count c2">44</span>')  # Jin c2
# c3: aohige 27→29, Jin 46→47 (sas c3 35 不変)
html = html.replace('<span class="rank-count c3">27</span>', '<span class="rank-count c3">29</span>')  # aohige c3
html = html.replace('<span class="rank-count c3">46</span>', '<span class="rank-count c3">47</span>')  # Jin c3
html = html.replace('<div class="card-sub">122戦中</div>', '<div class="card-sub">127戦中</div>')
html = html.replace('<div class="total-num">122</div>', '<div class="total-num">127</div>')

# ── 4a. ゲーム別成績: トリオ 3→5戦, s2(67%)→4(80%), j1(33%)→1(20%) ──
html = html.replace(
    '        <td><span class="gtag">【スピード・アクション・パズル】</span><a href="https://boardgamearena.com/gamepanel?game=trio" target="_blank" rel="noopener">トリオ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Trio</span></td>\n'
    '        <td>3</td>\n'
    '        <td><div class="win-bar-wrap"><span class="win-num s">2</span><div class="bar-bg"><div class="bar-fill bar-s" style="width:67%"></div></div></div></td>\n'
    '        <td><div class="win-bar-wrap"><span class="win-num a">0</span><div class="bar-bg"></div></div></td>\n'
    '        <td><div class="win-bar-wrap"><span class="win-num j">1</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:33%"></div></div></div></td>',
    '        <td><span class="gtag">【スピード・アクション・パズル】</span><a href="https://boardgamearena.com/gamepanel?game=trio" target="_blank" rel="noopener">トリオ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Trio</span></td>\n'
    '        <td>5</td>\n'
    '        <td><div class="win-bar-wrap"><span class="win-num s">4</span><div class="bar-bg"><div class="bar-fill bar-s" style="width:80%"></div></div></div></td>\n'
    '        <td><div class="win-bar-wrap"><span class="win-num a">0</span><div class="bar-bg"></div></div></td>\n'
    '        <td><div class="win-bar-wrap"><span class="win-num j">1</span><div class="bar-bg"><div class="bar-fill bar-j" style="width:20%"></div></div></div></td>'
)

# ── 4b. ゲーム別成績: 新規2タイトル先頭追加（harmoniesの前） ──
def gs_row(genre, slug, jp, en, plays, s, a, j):
    def cell(cls, w):
        if w == 0:
            return f'<td><div class="win-bar-wrap"><span class="win-num {cls}">0</span><div class="bar-bg"></div></div></td>'
        pct = round(w / plays * 100)
        return (f'<td><div class="win-bar-wrap"><span class="win-num {cls}">{w}</span>'
                f'<div class="bar-bg"><div class="bar-fill bar-{cls}" style="width:{pct}%"></div></div></div></td>')
    return ('      <tr>\n'
            f'        <td><span class="gtag">【{genre}】</span><a href="https://boardgamearena.com/gamepanel?game={slug}" target="_blank" rel="noopener">{jp}</a><br>'
            f'<span style="font-weight:400;color:#999;font-size:.75rem">{en}</span></td>\n'
            f'        <td>{plays}</td>\n'
            f'        {cell("s", s)}\n        {cell("a", a)}\n        {cell("j", j)}\n      </tr>\n')
new_gs = (
    gs_row('カード／タイルドラフト','pointcity','ポイントシティ','Point City',2,1,1,0) +
    gs_row('エンジンビルド・拡大再生産','brasslancashire','ブラス: ランカシャー','Brass: Lancashire',1,1,0,0)
)
_anchor = '    <tbody>\n      <tr>\n        <td><span class="gtag">【カード／タイルドラフト】</span><a href="https://boardgamearena.com/gamepanel?game=harmonies"'
assert html.count(_anchor) == 1, f"gs anchor={html.count(_anchor)}"
html = html.replace(_anchor, '    <tbody>\n' + new_gs + '      <tr>\n        <td><span class="gtag">【カード／タイルドラフト】</span><a href="https://boardgamearena.com/gamepanel?game=harmonies"')

# ── 5. 棒グラフ ──
# 10分 s7→10(200), a3→4(80)
html = html.replace(
    '            <!-- 10分: s=7(140px), a=3(60px), j=6(120px) -->\n'
    '            <div class="pt-group">\n'
    '              <div class="pt-bar bar-s" style="height:140px;background:var(--s)" title="sasuken2999: 7勝"><span class="pt-n">7</span></div>\n'
    '              <div class="pt-bar bar-a" style="height:60px;background:var(--a)" title="aohige nagoya: 3勝"><span class="pt-n">3</span></div>\n'
    '              <div class="pt-bar bar-j" style="height:120px;background:var(--j)" title="Jin2798: 6勝"><span class="pt-n">6</span></div>\n'
    '            </div>',
    '            <!-- 10分: s=10(200px), a=4(80px), j=6(120px) -->\n'
    '            <div class="pt-group">\n'
    '              <div class="pt-bar bar-s" style="height:200px;background:var(--s)" title="sasuken2999: 10勝"><span class="pt-n">10</span></div>\n'
    '              <div class="pt-bar bar-a" style="height:80px;background:var(--a)" title="aohige nagoya: 4勝"><span class="pt-n">4</span></div>\n'
    '              <div class="pt-bar bar-j" style="height:120px;background:var(--j)" title="Jin2798: 6勝"><span class="pt-n">6</span></div>\n'
    '            </div>'
)
# 70分バケット新設（60分と80分の間）
html = html.replace(
    '            <!-- 80分: j=1(20px) -->',
    '            <!-- 70分: s=1(20px) -->\n'
    '            <div class="pt-group">\n'
    '              <div class="pt-bar bar-s" style="height:20px;background:var(--s)" title="sasuken2999: 1勝"><span class="pt-n">1</span></div>\n'
    '            </div>\n'
    '            <!-- 80分: j=1(20px) -->'
)
# X軸 70分ラベル新設（60分と80分の間）
html = html.replace(
    '          <div class="pt-xlabel">\n'
    '            <span class="pt-xl">80分</span>',
    '          <div class="pt-xlabel">\n'
    '            <span class="pt-xl">70分</span>\n'
    '            <span class="pt-xg" title="ブラス:ランカシャー">1タイトル ▴</span>\n'
    '          </div>\n'
    '          <div class="pt-xlabel">\n'
    '            <span class="pt-xl">80分</span>'
)

# ── 6. X軸 10分 10→11 ──
html = html.replace('それはオレの牧場だ！ / ザ・ラスト / ヒューゴ">10タイトル ▴</span>',
                    'それはオレの牧場だ！ / ザ・ラスト / ヒューゴ / ポイントシティ">11タイトル ▴</span>')

# ── 7. メイン履歴 シフト+挿入 ──
marker = '</div><!-- /tab-main -->'
idx = html.index(marker)
main_part, rest_part = html[:idx], html[idx:]
for i in range(122, 0, -1):
    main_part = main_part.replace(f'<td>{i}</td><td class="date">', f'<td>{i+5}</td><td class="date">')

def rrow(badge, cls, name, score):
    return f'          <div class="rrow"><span class="badge {badge}">{badge[-1]}位</span><span class="p-{cls}">{name}</span><span class="score">{score}pt</span></div>\n'
def hist(num, dstr, dlabel, slug, jp, en, minutes, ranks):
    return ('\n      <tr>\n'
            f'        <td>{num}</td><td class="date">{dstr}<br>（{dlabel}）</td>\n'
            f'        <td class="game-name"><a href="https://boardgamearena.com/gamepanel?game={slug}" target="_blank" rel="noopener">{jp}</a><br>'
            f'<span style="font-weight:400;color:#999;font-size:.78rem">{en}</span></td>\n'
            f'        <td class="pt-time">{minutes}</td>\n'
            '        <td><div class="rank">\n' + ''.join(rrow(*r) for r in ranks) +
            '        </div></td>\n      </tr>\n')
new_rows = (
    hist(1,'2026-12-05','本日','pointcity','ポイントシティ','Point City',10,[('b1','a','aohige nagoya','47'),('b2','s','sasuken2999','39'),('b3','j','Jin2798','34')]) +
    hist(2,'2026-12-05','本日','trio','トリオ','Trio',10,[('b1','s','sasuken2999','1'),('b2','j','Jin2798','0'),('b2','a','aohige nagoya','0')]) +
    hist(3,'2026-12-05','本日','trio','トリオ','Trio',10,[('b1','s','sasuken2999','1'),('b2','j','Jin2798','0'),('b2','a','aohige nagoya','0')]) +
    hist(4,'2026-12-05','本日','brasslancashire','ブラス: ランカシャー','Brass: Lancashire',70,[('b1','s','sasuken2999','101'),('b2','j','Jin2798','77'),('b3','a','aohige nagoya','56')]) +
    hist(5,'2026-12-04','1日前','pointcity','ポイントシティ','Point City',10,[('b1','s','sasuken2999','64'),('b2','j','Jin2798','35'),('b3','a','aohige nagoya','31')])
)
_hanchor = '    <tbody>\n\n      <tr>\n        <td>6</td><td class="date">2026-11-27<br>（8日前）</td>'
assert main_part.count(_hanchor) == 1, f"hist anchor={main_part.count(_hanchor)}"
main_part = main_part.replace(_hanchor, '    <tbody>\n' + new_rows + '      <tr>\n        <td>6</td><td class="date">2026-11-27<br>（8日前）</td>')
html = main_part + rest_part

with open(path, 'w', encoding='utf-8') as f:
    f.write(html)
print("Done!")

# ════ 検証 ════
import sys; sys.stdout.reconfigure(encoding='utf-8')
with open(path, encoding='utf-8') as f:
    h = f.read()
main_h = h[:h.index(marker)]
ok = ng = 0
def chk(n, c):
    global ok, ng
    print(('OK ' if c else 'NG ')+n); ok += bool(c); ng += (not c)
chk('header 12-05', '2026-12-05 集計' in h)
chk('no old header', '2026-11-27 集計' not in h)
chk('total 127', '<div class="total-num">127</div>' in h)
chk('card-sub 127 x3', h.count('<div class="card-sub">127戦中</div>') == 3)
chk('sas s=45', '<span class="rank-count s">45</span>' in h)
chk('aohige a=49', '<span class="rank-count a">49</span>' in h)
chk('Jin j=36 kept', '<span class="rank-count j">36</span>' in h)
chk('sas c2=47', '<span class="rank-count c2">47</span>' in h)
chk('aohige c2=49', '<span class="rank-count c2">49</span>' in h)
chk('Jin c2=44', '<span class="rank-count c2">44</span>' in h)
chk('aohige c3=29', '<span class="rank-count c3">29</span>' in h)
chk('Jin c3=47', '<span class="rank-count c3">47</span>' in h)
chk('sas c3=35 kept', '<span class="rank-count c3">35</span>' in h)
chk('sum sas 45+47+35=127', 45+47+35 == 127)
chk('sum aohige 49+49+29=127', 49+49+29 == 127)
chk('sum Jin 36+44+47=127', 36+44+47 == 127)
chk('gs pointcity', 'game=pointcity" target="_blank" rel="noopener">ポイントシティ' in h)
chk('gs brass', 'game=brasslancashire" target="_blank" rel="noopener">ブラス: ランカシャー' in h)
chk('trio plays5', 'game=trio" target="_blank" rel="noopener">トリオ</a><br><span style="font-weight:400;color:#999;font-size:.75rem">Trio</span></td>\n        <td>5</td>' in h)
_gsm = main_h[main_h.index('id="ms-games"'):]; _gsm = _gsm[:_gsm.index('</table>')]
_plays = sum(int(x) for x in re.findall(r'</td>\n        <td>(\d+)</td>\n        <td><div class="win-bar-wrap"', _gsm))
chk(f'gs plays sum=127 (found {_plays})', _plays == 127)
chk('10min s=10', '<!-- 10分: s=10(200px), a=4(80px), j=6(120px) -->' in h)
chk('70min bucket new', '<!-- 70分: s=1(20px) -->' in h)
chk('70min xlabel', '<span class="pt-xl">70分</span>' in h)
chk('70min title brass', 'title="ブラス:ランカシャー">1タイトル' in h)
chk('no bar over 400', 'height:420px;background' not in h and 'height:400px;background' not in h)
chk('scale 20', h.count('<span class="pt-yl">') == 10)
# バーグループ数とX軸ラベル数の一致（12ずつ）
chk('pt-group count=12', h[h.index('pt-groups'):h.index('</div>\n        </div>\n        <!-- X軸')].count('<div class="pt-group">') == 12)
chk('pt-xlabel count=12', main_h.count('<div class="pt-xlabel">') == 12)
def bs(cls): return sum(int(x) for x in re.findall(r'pt-bar '+cls+r'[^>]*title="[^"]*: (\d+)勝"', main_h))
chk('bar sum sas=45', bs('bar-s') == 45)
chk('bar sum aohige=49', bs('bar-a') == 49)
chk('bar sum Jin=36', bs('bar-j') == 36)
chk('x10 11titles', 'ヒューゴ / ポイントシティ">11タイトル' in h)
chk('row1 pointcity today', '<td>1</td><td class="date">2026-12-05<br>（本日）</td>' in main_h)
chk('row4 brass 70', '<td class="pt-time">70</td>' in main_h)
chk('row5 pointcity 1day', '<td>5</td><td class="date">2026-12-04<br>（1日前）</td>' in main_h)
chk('row6 former1', '<td>6</td><td class="date">2026-11-27<br>（8日前）</td>' in main_h)
chk('trio tie 2xb2 aohige', main_h.count('<span class="badge b2">2位</span><span class="p-a">aohige nagoya</span><span class="score">0pt</span>') == 2)
mr = len(re.findall(r'<td>\d+</td><td class="date">', main_h))
chk(f'main 127 rows (found {mr})', mr == 127)
print(f'\nResult: {ok} OK / {ng} NG')
