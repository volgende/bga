# -*- coding: utf-8 -*-
import io
path = r"G:\マイドライブ\70_ClaudeCodeWork\01_プロジェクト\20260419_ボードゲームアリーナ対戦成績\bga_results.html"
html = io.open(path, encoding="utf-8").read()

start = html.index('<div id="tab-trend"')
end = html.index('</div><!-- /tab-trend -->') + len('</div><!-- /tab-trend -->')

new = '''<div id="tab-trend" style="display:none">

<!-- 総合サマリー -->
<div class="section">
  <h2>総合サマリー</h2>
  <p style="font-size:.85rem;color:var(--muted);margin:-6px 0 14px;padding:0 2px;">全130戦の着順をもとに集計。スコアはゲームごとに基準が異なるため、順位（1〜3位）で比較しています。</p>
  <div class="table-wrap">
  <table class="gs-table">
    <thead><tr><th>プレイヤー</th><th>1位</th><th>2位</th><th>3位</th><th>平均順位</th><th>勝率</th><th>最下位率</th></tr></thead>
    <tbody>
      <tr><td><span class="p-a">aohige nagoya</span></td><td>50</td><td>50</td><td>30</td><td><b>1.85位</b></td><td><b>38.5%</b></td><td>23.1%</td></tr>
      <tr><td><span class="p-s">sasuken2999</span></td><td>46</td><td>48</td><td>36</td><td>1.92位</td><td>35.4%</td><td>27.7%</td></tr>
      <tr><td><span class="p-j">Jin2798</span></td><td>37</td><td>45</td><td>48</td><td>2.08位</td><td>28.5%</td><td>36.9%</td></tr>
    </tbody>
  </table>
  </div>
  <p style="font-size:.82rem;color:var(--muted);margin-top:10px;padding:0 2px;">総合では <b style="color:var(--a)">aohige</b> が最も安定（平均順位・勝率トップ、最下位が最少）。ただし3人は<b>ゲームの長さ（重さ）で得意・苦手がはっきり分かれます</b>。</p>
</div>

<!-- 時間帯別 -->
<div class="section">
  <h2>ゲーム時間帯（重さ）別の勝率　★最大の特徴</h2>
  <div class="table-wrap">
  <table class="gs-table">
    <thead><tr><th>ゲーム長</th><th>戦数</th><th style="color:#74c0fc">sasuken2999</th><th style="color:#69db7c">aohige nagoya</th><th style="color:#f1948a">Jin2798</th></tr></thead>
    <tbody>
      <tr><td>短（10〜20分）軽量</td><td>70</td><td><b>30勝（43%）🔵最強</b></td><td>19勝（27%）</td><td>22勝（31%）</td></tr>
      <tr><td>中（30〜40分）</td><td>33</td><td>10勝（30%）</td><td><b>13勝（39%）</b></td><td>10勝（30%）</td></tr>
      <tr><td>長（50分以上）重量</td><td>27</td><td>6勝（22%）</td><td><b>18勝（67%）🟢独占</b></td><td>5勝（19%）</td></tr>
    </tbody>
  </table>
  </div>
  <p style="font-size:.82rem;color:var(--muted);margin-top:10px;padding:0 2px;">さらに <b>60分以上の重量級（22戦）</b>では <b style="color:var(--a)">aohige が16勝（73%）</b>／sasuken 3勝・Jin 5勝。<b>90分帯（11戦）は aohige が10勝で独占</b>。<br>→ <b style="color:var(--s)">sasuken＝短時間の瞬発型</b>、<b style="color:var(--a)">aohige＝長時間の思考型</b>、<b style="color:var(--j)">Jin＝短〜中時間で健闘するが波が大きい</b>。</p>
</div>

<!-- プレイヤー別 -->
<div class="section">
  <h2>プレイヤー別の傾向</h2>
  <div style="border-left:5px solid var(--s);background:var(--card);border-radius:10px;padding:14px 18px;margin-bottom:14px;box-shadow:0 2px 6px rgba(0,0,0,.07);">
    <div style="font-weight:800;font-size:1.05rem;color:var(--s);margin-bottom:8px;">sasuken2999 — 短時間の瞬発力タイプ</div>
    <div style="font-size:.88rem;line-height:1.75;">
      <b>得意:</b> 10〜20分の軽量・短時間ゲーム（短時間帯43%で3人中トップ）。<b>金庫:泥棒の巣窟・こねこばくはつは全勝</b>、トリオ(4/5)・タクタ(3/5)・チャレンジャーズ!(2/3)など読み合い/スピード系に強い。アブストラクト54%・推理100%も光る。<br>
      <b>苦手:</b> 60分以上の重量級はほぼ勝てず（22戦で3勝）。テラフォーミング・マーズ、アーク・ノヴァ、サイズ等の長時間ユーロで失速。長考ゲームほど弱い。<br>
      <b>ひとこと:</b> 短距離走者。軽い卓では主役、重い卓では沈みがち。
    </div>
  </div>
  <div style="border-left:5px solid var(--a);background:var(--card);border-radius:10px;padding:14px 18px;margin-bottom:14px;box-shadow:0 2px 6px rgba(0,0,0,.07);">
    <div style="font-weight:800;font-size:1.05rem;color:var(--a);margin-bottom:8px;">aohige nagoya — 重量級ユーロの本命タイプ</div>
    <div style="font-size:.88rem;line-height:1.75;">
      <b>得意:</b> 50分以上の重量級で<b>勝率67%</b>と圧倒的。<b>アーク・ノヴァ・オルレアン・アクロポリス・マウンテンゴーツ・サイズ（各2/2で全勝）</b>など中〜重量級の戦略ゲームが並ぶ。90分帯は10勝で独占、エンジンビルド67%・キャッスルコンボ(3/4)も強い。<br>
      <b>苦手:</b> 10〜20分の短時間・運要素の強い軽量ゲームは27%で3人中最下位。瞬発力勝負は分が悪い。<br>
      <b>ひとこと:</b> マラソンランナー。じっくり考える重いゲームほど強い、総合トップの実力者。
    </div>
  </div>
  <div style="border-left:5px solid var(--j);background:var(--card);border-radius:10px;padding:14px 18px;box-shadow:0 2px 6px rgba(0,0,0,.07);">
    <div style="font-weight:800;font-size:1.05rem;color:var(--j);margin-bottom:8px;">Jin2798 — ムラのある短〜中距離タイプ</div>
    <div style="font-size:.88rem;line-height:1.75;">
      <b>得意:</b> 20分帯は16勝と健闘（この帯で最多勝）。<b>スカルキング(3/5で最多)</b>が象徴で、トリックテイキング60%・ファンタジータイルズ(2/2)など運・読み合い系で勝ち切ることがある。たまに重いゲームも拾う。<br>
      <b>苦手:</b> 全体に<b>最下位が48回（36.9%）と最多</b>で安定感に欠ける。カード/タイルドラフト26%・エンジンビルド22%など構築系が低調。1位(37)より最下位(48)が多く振れ幅が大きい。<br>
      <b>ひとこと:</b> 一発はあるが安定しない。ハマると勝つが取りこぼしと最下位が多い波のあるタイプ。
    </div>
  </div>
</div>

<!-- タイトル別ハイライト -->
<div class="section">
  <h2>タイトル別ハイライト（複数回プレイ）</h2>
  <div class="table-wrap">
  <table class="gs-table">
    <thead><tr><th>傾向</th><th>タイトル例（1位数/対戦数）</th></tr></thead>
    <tbody>
      <tr><td><span class="p-s">sasuken 得意</span></td><td>金庫:泥棒の巣窟(2/2)、こねこばくはつ(2/2)、トリオ(4/5)、タクタ(3/5)、チャレンジャーズ!(2/3)</td></tr>
      <tr><td><span class="p-a">aohige 得意</span></td><td>アーク・ノヴァ・オルレアン・アクロポリス・マウンテンゴーツ・サイズ（各2/2）、キャッスルコンボ(3/4)、シフティング・ストーンズ(2/3)</td></tr>
      <tr><td><span class="p-j">Jin 得意</span></td><td>スカルキング(3/5)、ファンタジータイルズ(2/2)</td></tr>
    </tbody>
  </table>
  </div>
  <p style="font-size:.78rem;color:var(--muted);margin-top:12px;padding:0 2px;">※ 各タイトルは1〜2戦が大半のため、タイトル単位は傾向のヒント（サンプル小）。時間帯別は十分な試合数があり信頼度が高い分析です。1位タイはそれぞれに1位を計上しています。</p>
</div>


<!-- 運ゲー vs 戦略ゲーム -->
<div class="section">
  <h2>運ゲー vs 戦略ゲーム</h2>
  <p style="font-size:.85rem;color:var(--muted);margin:-6px 0 14px;padding:0 2px;">全130戦を「運要素が強い軽量ゲーム」と「戦略性が高いゲーム」に分けた勝率。</p>
  <div class="table-wrap">
  <table class="gs-table">
    <thead><tr><th style="text-align:left">カテゴリ</th><th>戦数</th><th style="color:#74c0fc">sasuken2999</th><th style="color:#69db7c">aohige nagoya</th><th style="color:#f1948a">Jin2798</th></tr></thead>
    <tbody>
      <tr><td style="text-align:left">運ゲー寄り</td><td>60</td><td style="color:var(--s);font-weight:800">35.0%（21勝）★</td><td>31.7%（19勝）</td><td>33.3%（20勝）</td></tr>
      <tr><td style="text-align:left">戦略ゲー寄り</td><td>70</td><td>35.7%（25勝）</td><td style="color:var(--a);font-weight:800">44.3%（31勝）★</td><td>24.3%（17勝）</td></tr>
    </tbody>
  </table>
  </div>
  <p style="font-size:.85rem;line-height:1.75;margin-top:12px;padding:0 2px;">
  <b style="color:var(--a)">aohige</b> は運32%→戦略44%と<b>戦略ゲームで激伸び（戦略ゲーマー）</b>。運ゲーは3人中最も苦手。<br>
  <b style="color:var(--j)">Jin</b> は運33%→戦略24%と<b>戦略ゲームで急落（運ゲーマー）</b>。運ゲーでは健闘するが先を読む重量級が苦手。<br>
  <b style="color:var(--s)">sasuken</b> は運35%／戦略36%で<b>どちらもこなすバランス型</b>。運ゲー帯では3人中トップ。</p>
</div>

<!-- ジャンル別 -->
<div class="section">
  <h2>ジャンル別の傾向</h2>
  <p style="font-size:.85rem;color:var(--muted);margin:-6px 0 14px;padding:0 2px;">メカニクスで分類した各自の1位獲得率（★＝そのジャンルの最多勝者）。</p>
  <div class="table-wrap">
  <table class="gs-table" style="text-align:center">
    <thead><tr><th style="text-align:left">ジャンル</th><th>戦数</th><th style="color:#74c0fc">sasuken</th><th style="color:#69db7c">aohige</th><th style="color:#f1948a">Jin</th></tr></thead>
    <tbody>
      <tr><td style="text-align:left">カード／タイルドラフト</td><td>19</td><td>6勝（32%）</td><td style="color:var(--a);font-weight:800">8勝（42%）★</td><td>5勝（26%）</td></tr>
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
      <tr><td style="text-align:left">タイル配置・パズル（ロール＆ライト）</td><td>2</td><td>0勝（0%）</td><td style="color:var(--a);font-weight:800">1勝（50%）★</td><td style="color:var(--j);font-weight:800">1勝（50%）★</td></tr>
    </tbody>
  </table>
  </div>
  <div style="font-size:.85rem;line-height:1.75;margin-top:14px;padding:0 2px">
    <p><b style="color:var(--a)">aohige＝重量級ユーロの王者</b>：エンジンビルド<b>67%</b>・ワーカープレイス50%・交渉トレード50%・カード/タイルドラフト42%・エリアマジョリティ43%と構築系を広く制覇。半面<b>アブストラクトは23%</b>、スピード17%など運・瞬発系は苦手。</p>
    <p><b style="color:var(--s)">sasuken＝アブストラクト＆読み合いの名手</b>：推理デダクション<b>100%</b>・アブストラクト（完全情報）<b>54%</b>・スピードアクション50%・デッキ構築50%・ブラフダイス41%。計算と瞬発の効くゲームに強いが、エンジンビルド17%・ワーカープレイス25%の重量級は苦手。</p>
    <p><b style="color:var(--j)">Jin＝トリックテイキング＆スピードの一発屋</b>：トリックテイキング（スカルキング）<b>60%</b>・ブラフダイス35%・スピードアクション33%で輝く。一方カード/タイルドラフト26%・エンジンビルド22%など構築系が苦手で、ここが戦略ゲーム全体の弱さにつながる。</p>
  </div>
  <p style="font-size:.78rem;color:var(--muted);margin-top:12px;padding:0 2px;">※ 分類は代表的なメカニクスによる主観。1〜3戦のみのジャンルは参考値。<br>※ 人狼・正体隠匿／協力型（Co-op）／謎解き・脱出／レガシー・キャンペーン／ワード系・連想／感性・表現系 に該当するゲームは今回の履歴には無し（競技性の高いユーロ/カードゲーム中心のメンバー構成）。</p>
</div>

</div><!-- /tab-trend -->'''

html2 = html[:start] + new + html[end:]
assert html2 != html
io.open(path, "w", encoding="utf-8").write(html2)
print("trend tab updated, new length diff:", len(html2)-len(html))
