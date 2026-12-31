# -*- coding: utf-8 -*-
# 傾向まとめタブを130戦→138戦に更新。
# 総合/時間帯別/ジャンル別/タイトル別はメイン履歴138行から全数再計算（update_trend_138検証済）。
# 運ゲーvs戦略ゲーは主観分類のため、新規8戦を個別分類し基準130戦の値へ差分加算：
#   運寄り(+5戦): スカルキング×2(j,j), ウェルカム・トゥ(s), セレニティ(s+j), チャレンジャーズ!ビーチカップ(s)
#   戦略寄り(+3戦): オーディンの祝祭(s), キャッスルコンボ(a), アース(a)
import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
P = r"G:\マイドライブ\70_ClaudeCodeWork\01_プロジェクト\20260419_ボードゲームアリーナ対戦成績\bga_results.html"
h = open(P, encoding="utf-8").read()

def rep(old, new):
    n = h.count(old)
    assert n == 1, "期待1件, 実際%d件: %r" % (n, old[:60])
    return h.replace(old, new)

# 1. 総合サマリー 見出し
h = rep("全130戦の着順をもとに集計。", "全138戦の着順をもとに集計。")

# 2. 総合サマリー表
h = rep('<tr><td><span class="p-a">aohige nagoya</span></td><td>50</td><td>50</td><td>30</td><td><b>1.85位</b></td><td><b>38.5%</b></td><td>23.1%</td></tr>',
        '<tr><td><span class="p-a">aohige nagoya</span></td><td>52</td><td>53</td><td>33</td><td><b>1.86位</b></td><td><b>37.7%</b></td><td>23.9%</td></tr>')
h = rep('<tr><td><span class="p-s">sasuken2999</span></td><td>46</td><td>48</td><td>36</td><td>1.92位</td><td>35.4%</td><td>27.7%</td></tr>',
        '<tr><td><span class="p-s">sasuken2999</span></td><td>50</td><td>51</td><td>37</td><td>1.91位</td><td>36.2%</td><td>26.8%</td></tr>')
h = rep('<tr><td><span class="p-j">Jin2798</span></td><td>37</td><td>45</td><td>48</td><td>2.08位</td><td>28.5%</td><td>36.9%</td></tr>',
        '<tr><td><span class="p-j">Jin2798</span></td><td>40</td><td>46</td><td>52</td><td>2.09位</td><td>29.0%</td><td>37.7%</td></tr>')

# 3. 時間帯別表
h = rep('<tr><td>短（10〜20分）軽量</td><td>70</td><td><b>30勝（43%）🔵最強</b></td><td>19勝（27%）</td><td>22勝（31%）</td></tr>',
        '<tr><td>短（10〜20分）軽量</td><td>75</td><td><b>33勝（44%）🔵最強</b></td><td>19勝（25%）</td><td>25勝（33%）</td></tr>')
h = rep('<tr><td>中（30〜40分）</td><td>33</td><td>10勝（30%）</td><td><b>13勝（39%）</b></td><td>10勝（30%）</td></tr>',
        '<tr><td>中（30〜40分）</td><td>35</td><td>10勝（29%）</td><td><b>15勝（43%）</b></td><td>10勝（29%）</td></tr>')
h = rep('<tr><td>長（50分以上）重量</td><td>27</td><td>6勝（22%）</td><td><b>18勝（67%）🟢独占</b></td><td>5勝（19%）</td></tr>',
        '<tr><td>長（50分以上）重量</td><td>28</td><td>7勝（25%）</td><td><b>18勝（64%）🟢独占</b></td><td>5勝（18%）</td></tr>')

# 4. 時間帯別 補足
h = rep('さらに <b>60分以上の重量級（22戦）</b>では <b style="color:var(--a)">aohige が16勝（73%）</b>／sasuken 3勝・Jin 5勝。',
        'さらに <b>60分以上の重量級（23戦）</b>では <b style="color:var(--a)">aohige が16勝（70%）</b>／sasuken 4勝・Jin 5勝。')

# 5. sasukenブロック
h = rep('10〜20分の軽量・短時間ゲーム（短時間帯43%で3人中トップ）', '10〜20分の軽量・短時間ゲーム（短時間帯44%で3人中トップ）')
h = rep('60分以上の重量級はほぼ勝てず（22戦で3勝）', '60分以上の重量級はほぼ勝てず（23戦で4勝）')

# 6. aohigeブロック
h = rep('50分以上の重量級で<b>勝率67%</b>と圧倒的', '50分以上の重量級で<b>勝率64%</b>と圧倒的')
h = rep('90分帯は10勝で独占、エンジンビルド67%・キャッスルコンボ(3/4)も強い',
        '90分帯は10勝で独占、エンジンビルド70%・キャッスルコンボ(4/5)も強い')

# 7. Jinブロック
h = rep('20分帯は16勝と健闘（この帯で最多勝）', '20分帯は18勝と健闘（この帯で最多勝）')
h = rep('<b>スカルキング(3/5で最多)</b>が象徴で、トリックテイキング60%',
        '<b>スカルキング(5/7で最多)</b>が象徴で、トリックテイキング71%')
h = rep('全体に<b>最下位が48回（36.9%）と最多</b>で安定感に欠ける',
        '全体に<b>最下位が52回（37.7%）と最多</b>で安定感に欠ける')
h = rep('エンジンビルド22%など構築系が低調。1位(37)より最下位(48)が多く',
        'エンジンビルド20%など構築系が低調。1位(40)より最下位(52)が多く')

# 8. タイトル別ハイライト
h = rep('キャッスルコンボ(3/4)、シフティング・ストーンズ(2/3)', 'キャッスルコンボ(4/5)、シフティング・ストーンズ(2/3)')
h = rep('<td>スカルキング(3/5)、ファンタジータイルズ(2/2)</td>', '<td>スカルキング(5/7)、ファンタジータイルズ(2/2)</td>')

# 9. 運/戦略 見出し
h = rep('全130戦を「運要素が強い軽量ゲーム」', '全138戦を「運要素が強い軽量ゲーム」')

# 10. 運/戦略 表
h = rep('<tr><td style="text-align:left">運ゲー寄り</td><td>60</td><td style="color:var(--s);font-weight:800">35.0%（21勝）★</td><td>31.7%（19勝）</td><td>33.3%（20勝）</td></tr>',
        '<tr><td style="text-align:left">運ゲー寄り</td><td>65</td><td style="color:var(--s);font-weight:800">36.9%（24勝）★</td><td>29.2%（19勝）</td><td>35.4%（23勝）</td></tr>')
h = rep('<tr><td style="text-align:left">戦略ゲー寄り</td><td>70</td><td>35.7%（25勝）</td><td style="color:var(--a);font-weight:800">44.3%（31勝）★</td><td>24.3%（17勝）</td></tr>',
        '<tr><td style="text-align:left">戦略ゲー寄り</td><td>73</td><td>35.6%（26勝）</td><td style="color:var(--a);font-weight:800">45.2%（33勝）★</td><td>23.3%（17勝）</td></tr>')

# 11. 運/戦略 本文
h = rep('は運32%→戦略44%と<b>戦略ゲームで激伸び（戦略ゲーマー）</b>', 'は運29%→戦略45%と<b>戦略ゲームで激伸び（戦略ゲーマー）</b>')
h = rep('は運33%→戦略24%と<b>戦略ゲームで急落（運ゲーマー）</b>', 'は運35%→戦略23%と<b>戦略ゲームで急落（運ゲーマー）</b>')
h = rep('は運35%／戦略36%で<b>どちらもこなすバランス型</b>', 'は運37%／戦略36%で<b>どちらもこなすバランス型</b>')

# 12. ジャンル別表（全12行を138戦値に更新、エンジンを戦数順で先頭へ）
old_rows = '''      <tr><td style="text-align:left">カード／タイルドラフト</td><td>19</td><td>6勝（32%）</td><td style="color:var(--a);font-weight:800">8勝（42%）★</td><td>5勝（26%）</td></tr>
      <tr><td style="text-align:left">エンジンビルド・拡大再生産</td><td>18</td><td>3勝（17%）</td><td style="color:var(--a);font-weight:800">12勝（67%）★</td><td>4勝（22%）</td></tr>
      <tr><td style="text-align:left">ブラフ・ダイス</td><td>17</td><td style="color:var(--s);font-weight:800">7勝（41%）★</td><td>4勝（24%）</td><td>6勝（35%）</td></tr>
      <tr><td style="text-align:left">ワーカープレイス</td><td>16</td><td>4勝（25%）</td><td style="color:var(--a);font-weight:800">8勝（50%）★</td><td>4勝（25%）</td></tr>
      <tr><td style="text-align:left">エリアマジョリティ・陣取り</td><td>14</td><td>5勝（36%）</td><td style="color:var(--a);font-weight:800">6勝（43%）★</td><td>4勝（29%）</td></tr>
      <tr><td style="text-align:left">アブストラクト（完全情報）</td><td>13</td><td style="color:var(--s);font-weight:800">7勝（54%）★</td><td>3勝（23%）</td><td>3勝（23%）</td></tr>
      <tr><td style="text-align:left">スピード・アクション・パズル</td><td>12</td><td style="color:var(--s);font-weight:800">6勝（50%）★</td><td>2勝（17%）</td><td>4勝（33%）</td></tr>
      <tr><td style="text-align:left">デッキ構築</td><td>6</td><td style="color:var(--s);font-weight:800">3勝（50%）★</td><td>2勝（33%）</td><td>2勝（33%）</td></tr>
      <tr><td style="text-align:left">トリックテイキング</td><td>5</td><td>0勝（0%）</td><td>2勝（40%）</td><td style="color:var(--j);font-weight:800">3勝（60%）★</td></tr>
      <tr><td style="text-align:left">交渉・トレード</td><td>4</td><td>1勝（25%）</td><td style="color:var(--a);font-weight:800">2勝（50%）★</td><td>1勝（25%）</td></tr>
      <tr><td style="text-align:left">推理・デダクション</td><td>3</td><td style="color:var(--s);font-weight:800">3勝（100%）★</td><td>0勝（0%）</td><td>0勝（0%）</td></tr>
      <tr><td style="text-align:left">タイル配置・パズル（ロール＆ライト）</td><td>2</td><td>0勝（0%）</td><td style="color:var(--a);font-weight:800">1勝（50%）★</td><td style="color:var(--j);font-weight:800">1勝（50%）★</td></tr>'''
new_rows = '''      <tr><td style="text-align:left">エンジンビルド・拡大再生産</td><td>20</td><td>3勝（15%）</td><td style="color:var(--a);font-weight:800">14勝（70%）★</td><td>4勝（20%）</td></tr>
      <tr><td style="text-align:left">カード／タイルドラフト</td><td>19</td><td>6勝（32%）</td><td style="color:var(--a);font-weight:800">8勝（42%）★</td><td>5勝（26%）</td></tr>
      <tr><td style="text-align:left">ブラフ・ダイス</td><td>17</td><td style="color:var(--s);font-weight:800">7勝（41%）★</td><td>4勝（24%）</td><td>6勝（35%）</td></tr>
      <tr><td style="text-align:left">ワーカープレイス</td><td>17</td><td>5勝（29%）</td><td style="color:var(--a);font-weight:800">8勝（47%）★</td><td>4勝（24%）</td></tr>
      <tr><td style="text-align:left">エリアマジョリティ・陣取り</td><td>14</td><td>5勝（36%）</td><td style="color:var(--a);font-weight:800">6勝（43%）★</td><td>4勝（29%）</td></tr>
      <tr><td style="text-align:left">アブストラクト（完全情報）</td><td>13</td><td style="color:var(--s);font-weight:800">7勝（54%）★</td><td>3勝（23%）</td><td>3勝（23%）</td></tr>
      <tr><td style="text-align:left">スピード・アクション・パズル</td><td>13</td><td style="color:var(--s);font-weight:800">7勝（54%）★</td><td>2勝（15%）</td><td>5勝（38%）</td></tr>
      <tr><td style="text-align:left">デッキ構築</td><td>7</td><td style="color:var(--s);font-weight:800">4勝（57%）★</td><td>2勝（29%）</td><td>2勝（29%）</td></tr>
      <tr><td style="text-align:left">トリックテイキング</td><td>7</td><td>0勝（0%）</td><td>2勝（29%）</td><td style="color:var(--j);font-weight:800">5勝（71%）★</td></tr>
      <tr><td style="text-align:left">交渉・トレード</td><td>4</td><td>1勝（25%）</td><td style="color:var(--a);font-weight:800">2勝（50%）★</td><td>1勝（25%）</td></tr>
      <tr><td style="text-align:left">推理・デダクション</td><td>3</td><td style="color:var(--s);font-weight:800">3勝（100%）★</td><td>0勝（0%）</td><td>0勝（0%）</td></tr>
      <tr><td style="text-align:left">タイル配置・パズル（ロール＆ライト）</td><td>3</td><td style="color:var(--s);font-weight:800">1勝（33%）★</td><td style="color:var(--a);font-weight:800">1勝（33%）★</td><td style="color:var(--j);font-weight:800">1勝（33%）★</td></tr>'''
h = rep(old_rows, new_rows)

# 13. ジャンル別 本文
h = rep('エンジンビルド<b>67%</b>・ワーカープレイス50%・交渉トレード50%・カード/タイルドラフト42%・エリアマジョリティ43%と構築系を広く制覇。半面<b>アブストラクトは23%</b>、スピード17%など運・瞬発系は苦手。',
        'エンジンビルド<b>70%</b>・ワーカープレイス47%・交渉トレード50%・カード/タイルドラフト42%・エリアマジョリティ43%と構築系を広く制覇。半面<b>アブストラクトは23%</b>、スピード15%など運・瞬発系は苦手。')
h = rep('推理デダクション<b>100%</b>・アブストラクト（完全情報）<b>54%</b>・スピードアクション50%・デッキ構築50%・ブラフダイス41%。計算と瞬発の効くゲームに強いが、エンジンビルド17%・ワーカープレイス25%の重量級は苦手。',
        '推理デダクション<b>100%</b>・アブストラクト（完全情報）<b>54%</b>・スピードアクション54%・デッキ構築57%・ブラフダイス41%。計算と瞬発の効くゲームに強いが、エンジンビルド15%・ワーカープレイス29%の重量級は苦手。')
h = rep('トリックテイキング（スカルキング）<b>60%</b>・ブラフダイス35%・スピードアクション33%で輝く。一方カード/タイルドラフト26%・エンジンビルド22%など構築系が苦手',
        'トリックテイキング（スカルキング）<b>71%</b>・ブラフダイス35%・スピードアクション38%で輝く。一方カード/タイルドラフト26%・エンジンビルド20%など構築系が苦手')

open(P, "w", encoding="utf-8").write(h)

# --- 検証: 残存130戦表記ゼロ & 138戦表記存在 ---
assert "130戦" not in h, "130戦が残存"
assert h.count("全138戦") == 2, "全138戦が2箇所に無い: %d" % h.count("全138戦")
print("OK 置換完了。残存130戦=0, 全138戦=2箇所")
