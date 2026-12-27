---
title: TOBO FX RACK
title_en: TOBO FX RACK
description: トラックのFXを横に並べて操作できる、REAPER用の無料スクリプト
description_en: A free REAPER script for viewing and controlling a track's FX side by side
---

{{< lang ja >}}
TOBO FX RACKは、自分が作ったREAPER用の無料のスクリプトです。選んだトラックのFXがドッカーに横並びで表示され、プラグインのウィンドウを開かずに操作できます。つまみをまとめて動かすマクロや、自動で動かすLFOなどのモジュレーターも付いています。

<p class="win__more win__more--center"><a class="btn" href="https://github.com/tobokegao/ToboFXRack/releases/latest">ダウンロード</a></p>

ReaPackからも入れられます（下の「入れかた」を見てください）。
{{< /lang >}}

{{< lang en >}}
TOBO FX RACK is a free script I made for REAPER. It shows the FX of the selected track side by side in a docker, so you can control them without opening each plugin's window. It also has macros that move several knobs at once, and modulators such as LFOs that move knobs for you.

<p class="win__more win__more--center"><a class="btn" href="https://github.com/tobokegao/ToboFXRack/releases/latest">Download</a></p>

You can also install it with ReaPack (see "Install" below).
{{< /lang >}}

{{< yt "IVIohe_oS_0" >}}

{{< lang ja >}}
## できること

- どのプラグインも、つまみとスイッチのパネルになる。約120個のプラグインには、カーブやメーター、ボタンの付いた専用のパネルがある
- マクロはトラックごとに8個か16個。`+`をつまみへドラッグするとつながる
- モジュレーターはトラックごとに4個。種類はLFO、エンベロープフォロワー、ステップ、ADSR、ランダム、MIDI、手描きの形、計算の8つ
- ノートを鳴らすステップシーケンサーとトラッカーがある。トラッカーはつまみも動かせる
- 並列のFXは上下に重ねて表示され、クロスフェードもできる
- FXとマクロ、モジュレーターを、ラックのプリセットとしてまとめて保存できる
- つなぐ仕組みはREAPERのパラメーターモジュレーションなので、ラックを閉じていてもプロジェクトはそのまま動く

<p class="doc__pic fr__panels"><a href="/img/tobofxrack/panels-full.webp" target="_blank" rel="noopener" data-zoom><img src="/img/tobofxrack/panels.webp" srcset="/img/tobofxrack/panels-full.webp 2x" width="744" height="324" alt="専用のパネルの例。Pro-Q 4、Megaverb、Pro-C 3、Valhalla Space Modulator" loading="lazy" decoding="async"></a></p>

専用のパネルがあるプラグインの一覧と画像は、[説明書](https://github.com/tobokegao/ToboFXRack/blob/main/docs/manual_ja.md#専用のパネル一覧)にあります。プラグイン本体は入っていません。お持ちのプラグインをトラックに足すと、そのパネルが出ます。

<p class="doc__pic fr__tracker"><a href="/img/tobofxrack/tracker-full.webp" target="_blank" rel="noopener" data-zoom><img src="/img/tobofxrack/tracker.webp" srcset="/img/tobofxrack/tracker-full.webp 2x" width="658" height="164" alt="トラッカーのパネル。音量、音の高さ、命令を16行の表に書き込む" loading="lazy" decoding="async"></a></p>

## 使いかた

1. 「Actions」>「Show action list...」で`Tobo_FX_Rack.lua`を検索して実行し、FXの入ったトラックを選ぶ
2. つまみを上下にドラッグして動かす。Shiftを押しながらだと細かく動き、ダブルクリックで初期値に戻る
3. マクロの`+`をつまみへドラッグして、マクロを回す。動く範囲の変更とつながりの解除は、つまみの右クリックでできる
4. MODのパネルでLFOなどの種類を選び、同じように`+`をつまみへドラッグする
5. ラックの何もない所を右クリックすると、メニューが出る。拡大率、レベルメーター、ステップシーケンサー、トラッカー、プリセットなどを選べる

専用のパネルは、ヘッダーの「Knobs」を押すと普通のつまみに切り替わります。

## 入れかた

### ReaPack

1. REAPERで「Extensions」>「ReaPack」>「Import repositories...」を選び、`https://github.com/tobokegao/ToboFXRack/raw/main/index.xml`を貼り付けて「OK」を押す
2. 「Extensions」>「ReaPack」>「Browse packages...」で`Tobo FX Rack`を探し、右クリックで「Install」を選ぶ。ReaImGuiがまだなら、`ReaImGui`も同じように選ぶ。最後に「Apply」を押す
3. ReaImGuiを新しく入れたり更新したりしたときは、REAPERを再起動する

### 手作業

ReaImGuiは、先にReaPackで入れておいてください。

1. [Releases](https://github.com/tobokegao/ToboFXRack/releases/latest)からZIPファイルをダウンロードする
2. REAPERで「Options」>「Show REAPER resource path in explorer/finder...」を選ぶ
3. ZIPファイルの中の`Tobo FX Rack`フォルダーを、開いた場所の`Scripts`フォルダーに丸ごと入れる
4. 「Actions」>「Show action list...」の「New action」>「Load ReaScript...」で、`Tobo_FX_Rack.lua`を読み込む

## 動作環境

- REAPER 7以降
- [ReaImGui](https://forum.cockos.com/showthread.php?t=250419) 0.10以降（[ReaPack](https://reapack.com/)で入れられます）
- 確かめたのは、Windows 11とREAPER 7.86の組み合わせだけです。
- js_ReaScriptAPIは、なくても動きます。あると、折りたたんだパネルの名前が横倒しの文字になり、ReaFirのパネルでノイズを覚えさせられます。
- 専用のパネルは、自分のPCに入っているバージョンに合わせて作っています。プラグインの更新で名前や値がずれることがありますが、その場合も「Knobs」の表示は使えます。

## 説明書

画像つきの説明書がGitHubにあります。

- 日本語: [manual_ja.md](https://github.com/tobokegao/ToboFXRack/blob/main/docs/manual_ja.md)
- 英語: [manual.md](https://github.com/tobokegao/ToboFXRack/blob/main/docs/manual.md)

## ライセンスとクレジット

ライセンスはAGPL-3.0で、ソースコードは[GitHub](https://github.com/tobokegao/ToboFXRack)にあります。含まれているほかの作者の成果は、[THIRD_PARTY_NOTICES.md](https://github.com/tobokegao/ToboFXRack/blob/main/THIRD_PARTY_NOTICES.md)にまとめています。質問や不具合の報告は、プラグインの作者ではなく、[GitHubのIssues](https://github.com/tobokegao/ToboFXRack/issues)へお願いします。

製品名はそれぞれの権利者のもので、対応状況を示すためだけに使っています。TOBO FX RACKは独立したプロジェクトで、それぞれの権利者とは関係がなく、承認も受けていません。

TOBO FX RACKは、Claudeに手伝ってもらって作りました。
{{< /lang >}}

{{< lang en >}}
## What it does

- Any plugin gets a panel with its knobs and switches, and about 120 plugins get a panel made for them, with their curves, meters and buttons
- 8 or 16 macros per track. Drag a macro's `+` onto a knob to link them
- 4 modulators per track, of eight kinds: LFO, envelope follower, steps, ADSR, random, MIDI, drawn shapes and math
- A step sequencer and a tracker that play notes. The tracker can also move knobs
- FX in parallel are stacked in the rack and can be crossfaded
- Rack presets save a track's FX together with its macros and modulators
- Links use REAPER's own parameter modulation, so a project keeps working while the rack is closed

<p class="doc__pic fr__panels"><a href="/img/tobofxrack/panels-full.webp" target="_blank" rel="noopener" data-zoom><img src="/img/tobofxrack/panels.webp" srcset="/img/tobofxrack/panels-full.webp 2x" width="744" height="324" alt="Some of the custom panels: Pro-Q 4, Megaverb, Pro-C 3 and Valhalla Space Modulator" loading="lazy" decoding="async"></a></p>

The [manual](https://github.com/tobokegao/ToboFXRack/blob/main/docs/manual.md#custom-panels) lists the plugins with their own panel, with a picture of each. The plugins themselves are not included. A panel appears when you add a plugin you already have.

<p class="doc__pic fr__tracker"><a href="/img/tobofxrack/tracker-full.webp" target="_blank" rel="noopener" data-zoom><img src="/img/tobofxrack/tracker.webp" srcset="/img/tobofxrack/tracker-full.webp 2x" width="658" height="164" alt="The tracker panel, a table of 16 rows for level, pitch and commands" loading="lazy" decoding="async"></a></p>

## How to use it

1. In Actions > Show action list..., search for `Tobo_FX_Rack.lua` and run it. Then select a track that has FX
2. Drag a knob up or down to change it. Hold Shift for fine steps, and double-click to reset it
3. Drag the `+` of a macro onto a knob, then turn the macro. Right-click the knob to set the range or remove the link
4. In the MOD panel, choose a kind such as LFO and drag its `+` onto a knob in the same way
5. Right-click an empty part of the rack for the menu, with zoom, level meters, the step sequencer, the tracker, presets and more

In a custom panel, click Knobs in the header to switch to the plain knobs.

## Install

### With ReaPack

1. In REAPER, choose Extensions > ReaPack > Import repositories..., paste `https://github.com/tobokegao/ToboFXRack/raw/main/index.xml` and click OK
2. In Extensions > ReaPack > Browse packages..., find `Tobo FX Rack`, right-click it and choose Install. If you do not have ReaImGui yet, do the same for `ReaImGui`. Then click Apply
3. Restart REAPER if you have just installed or updated ReaImGui

### By hand

Install ReaImGui with ReaPack first.

1. Download the ZIP file from [Releases](https://github.com/tobokegao/ToboFXRack/releases/latest)
2. In REAPER, choose Options > Show REAPER resource path in explorer/finder...
3. Copy the whole `Tobo FX Rack` folder from the ZIP file into the `Scripts` folder there
4. In Actions > Show action list..., use New action > Load ReaScript... to load `Tobo_FX_Rack.lua`

## Requirements

- REAPER 7 or later
- [ReaImGui](https://forum.cockos.com/showthread.php?t=250419) 0.10 or later (install it with [ReaPack](https://reapack.com/))
- Tested only on Windows 11 with REAPER 7.86.
- js_ReaScriptAPI is optional. With it, the names on folded panels are written sideways, and the ReaFir panel can learn a noise profile.
- The custom panels were made for the versions installed on my computer. If a plugin update changes its parameters, a panel can show wrong names or values, but the Knobs view still works.

## Manuals

Manuals with pictures are on GitHub.

- English: [manual.md](https://github.com/tobokegao/ToboFXRack/blob/main/docs/manual.md)
- Japanese: [manual_ja.md](https://github.com/tobokegao/ToboFXRack/blob/main/docs/manual_ja.md)

## License and credits

TOBO FX RACK is licensed under AGPL-3.0, and the source code is on [GitHub](https://github.com/tobokegao/ToboFXRack). The work of others that is included is listed in [THIRD_PARTY_NOTICES.md](https://github.com/tobokegao/ToboFXRack/blob/main/THIRD_PARTY_NOTICES.md). Please send questions and bug reports to [GitHub Issues](https://github.com/tobokegao/ToboFXRack/issues), not to the authors of the plugins.

All product names are the property of their respective owners and are used only to show compatibility. TOBO FX RACK is an independent project and is not affiliated with or endorsed by them.

Made with help from Claude.
{{< /lang >}}
