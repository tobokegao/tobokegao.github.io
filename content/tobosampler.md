---
title: TOBO SAMPLER
title_en: TOBO SAMPLER
description: YTPMVと音MADのための、音に合わせて映像も映せるREAPER用の無料サンプラー
description_en: A free REAPER sampler for YTPMV and otoMAD that plays video along with the sound
---

{{< lang ja >}}
TOBO SAMPLERは、REAPER用の無料のサンプラー（JSFX）です。おもにYTPMV向けに作りました。音MADにも使えます。音声ファイルか動画ファイルをドロップして鍵盤で鳴らすと、鳴らしている部分の映像がREAPERの動画ウィンドウに出ます。動画を使わなければ、普通のサンプラーとしても使えます。

<p class="win__more win__more--center"><a class="btn" href="https://github.com/tobokegao/ToboSampler/releases/latest">ダウンロード</a></p>

ReaPackからも入れられます（下の「入れかた」を見てください）。
{{< /lang >}}

{{< lang en >}}
TOBO SAMPLER is a free sampler (JSFX) for REAPER. I made it mainly for YTPMV, and it works for otoMAD too. Drop in an audio or video file and play it from the keyboard, and REAPER's Video window shows the part of the video that is playing. Without video, it works as a normal sampler.

<p class="win__more win__more--center"><a class="btn" href="https://github.com/tobokegao/ToboSampler/releases/latest">Download</a></p>

You can also install it with ReaPack (see "Install" below).
{{< /lang >}}

{{< nico sm47130871 "-zZgzf4ap80" >}}

{{< lang ja >}}
## できること

- 鳴らしかたは5種類。録音のまま（TAPE）、速さを変えずに音の高さだけ変える（VOICE）、プロジェクトのテンポに合わせて切って鳴らす（BEATS）、和音やパッド向け（SPECTRAL）、細かい粒を重ねる（GRAIN）
- VOICEには、声の高さの揺れをならす機能（FLATTEN）と、音の高さを変えても声の響きを保つ機能（FORMANT）がある
- 8種類のフィルター、音量・フィルター・音の高さのエンベロープ、ビブラート、2つのLFO、1音につき最大16音を重ねるユニゾン
- スロットが12個あるアルペジエーター。パターンを自分で打ち込める画面と、トラッカー風のステップ表もある
- 和音の音ごとに映像のマスを分けて映せる（最大16マス）。新しい音が鳴るたびに映像を左右反転させたり、90度回したりもできる
- 付属のスクリプトで、サンプラーに合わせて動く映像ごと、プロジェクトを動画として書き出せる
- 149個のパラメーターは、すべてオートメーションで動かせる
- どのつまみやボタンにも、マウスを乗せると説明が出る

<p class="doc__pic ts__mod"><a href="/img/tobosampler/mod-full.webp" target="_blank" rel="noopener" data-zoom><img src="/img/tobosampler/mod.webp" width="744" height="411" alt="2ページ目（MOD）の画面。ベロシティと鍵盤の位置のカーブ、アルペジエーター、GRAINのつまみが並ぶ" loading="lazy" decoding="async"></a></p>

## 使いかた

音声ファイルだけで使うなら、1と2は飛ばして構いません。

1. アクションリストで`ToboSampler_sync_at_startup.lua`を1回実行する。動画の同期が有効になり、次からはREAPERの起動と一緒に自動で始まる
2. 動画ウィンドウを右クリックし、「Performance tweaks (experimental)」>「Video cache」>「All media and video FX are not cached」を選ぶ。初期設定のままだと、再生中に映像が音より約1秒先に進む
3. トラックのFXに「JS: TOBO SAMPLER」を追加する
4. 音声ファイルか動画ファイルを、プラグインのウィンドウにドロップする
5. MIDIアイテムやMIDI鍵盤、画面の鍵盤で鳴らす

動画として書き出すときは、「File」>「Render...」で設定を保存してから、`ToboSampler_render_video.lua`を実行します。「Render...」だけで書き出すと、映像がサンプラーの動きに合いません。

## 入れかた

### ReaPack

1. REAPERで「Extensions」>「ReaPack」>「Import repositories...」を選び、`https://github.com/tobokegao/ToboSampler/raw/main/index.xml`を貼り付けて「OK」を押す
2. 「Extensions」>「ReaPack」>「Browse packages...」で`TOBO SAMPLER`を探し、右クリックで「Install」を選んで「Apply」を押す

### 手作業

1. [Releases](https://github.com/tobokegao/ToboSampler/releases/latest)からZIPファイルをダウンロードする
2. REAPERで「Options」>「Show REAPER resource path in explorer/finder...」を選ぶ
3. ZIPファイルの中の`Effects`と`Scripts`を、開いたフォルダーにコピーして、今あるフォルダーと統合する（丸ごと置き換えない）
4. 「Actions」>「Show action list...」の「New action」>「Load ReaScript...」で、`Scripts/ToboSampler/`にある3つのスクリプトを読み込む

## 動作環境

- REAPER 6.74以降
- 確かめたのは、Windows 11とREAPER 7.86の組み合わせだけです。
- 動画は、REAPERで開ける形式なら使えるはずです。確かめたのはMP4・MOV・MKV・WebM・AVIです。
- 動画を使うTOBO SAMPLERは、1つのプロジェクトに1つだけにしてください。

## 説明書

すべての機能の説明は、GitHubのREADMEにあります。

- 日本語: [README_ja.md](https://github.com/tobokegao/ToboSampler/blob/main/README_ja.md)
- 英語: [README.md](https://github.com/tobokegao/ToboSampler/blob/main/README.md)

## ライセンスとクレジット

tempma1nさんの[OtoSampler](https://github.com/tempma1n/OtoSampler) V1.2をもとに、大きく作り変えたものです。OtoSamplerの音や設定との互換性はありません。質問や不具合の報告は、元の作者ではなく、[GitHubのIssues](https://github.com/tobokegao/ToboSampler/issues)へお願いします。

ライセンスは元と同じAGPL-3.0で、ソースコードは[GitHub](https://github.com/tobokegao/ToboSampler)にあります。フィルターは、Saikeさんの[JSFX](https://github.com/JoepVanlier/JSFX)から移しました。

TOBO SAMPLERは、Claudeに手伝ってもらって作りました。
{{< /lang >}}

{{< lang en >}}
## What it does

- Five ways to play a sample: as recorded (TAPE), with the pitch changed but not the speed (VOICE), sliced to follow the project tempo (BEATS), shaped for chords and pads (SPECTRAL), and layered as tiny grains (GRAIN)
- VOICE can smooth out the wobble in a voice's pitch (FLATTEN) and keep the character of a voice when its pitch changes (FORMANT)
- Eight filter models, vibrato, two LFOs, unison of up to 16 voices per note, and envelopes for the level, filter and pitch
- An arpeggiator with 12 slots, including a pattern editor and a tracker-style step table
- Each note of a chord can get its own cell of video (up to 16), and each new note can flip or turn its video
- An included script renders the project as a video, with the picture following the sampler
- All 149 parameters can be automated
- Every knob and button shows a tooltip when you hover over it

<p class="doc__pic ts__mod"><a href="/img/tobosampler/mod-full.webp" target="_blank" rel="noopener" data-zoom><img src="/img/tobosampler/mod.webp" width="744" height="411" alt="The second page (MOD), with the velocity and note curves, the arpeggiator and the GRAIN controls" loading="lazy" decoding="async"></a></p>

## How to use it

If you only use audio files, you can skip steps 1 and 2.

1. Run the action `ToboSampler_sync_at_startup.lua` once. Video sync begins right away, and from then on it starts along with REAPER
2. Right-click the Video window and choose Performance tweaks (experimental) > Video cache > All media and video FX are not cached. With the default setting, the picture runs about a second ahead of the sound during playback
3. Add "JS: TOBO SAMPLER" to a track's FX
4. Drop an audio or video file onto the plugin's window
5. Play it with a MIDI item, a MIDI keyboard or the on-screen keyboard

To render a video, save your settings in File > Render... and then run `ToboSampler_render_video.lua`. If you use File > Render... alone, the picture will not follow the sampler.

## Install

### With ReaPack

1. In REAPER, choose Extensions > ReaPack > Import repositories..., paste `https://github.com/tobokegao/ToboSampler/raw/main/index.xml` and click OK
2. In Extensions > ReaPack > Browse packages..., find `TOBO SAMPLER`, right-click it, choose Install, and click Apply

### By hand

1. Download the ZIP file from [Releases](https://github.com/tobokegao/ToboSampler/releases/latest)
2. In REAPER, choose Options > Show REAPER resource path in explorer/finder...
3. Copy the `Effects` and `Scripts` folders from the ZIP file into the folder that opens, merging them with the folders already there (do not replace them)
4. In Actions > Show action list..., use New action > Load ReaScript... to load the three scripts in `Scripts/ToboSampler/`

## Requirements

- REAPER 6.74 or later
- Tested only on Windows 11 with REAPER 7.86.
- Any video format REAPER can open should work. Tested formats: MP4, MOV, MKV, WebM and AVI.
- Use only one TOBO SAMPLER with video in a project.

## Manuals

Every control is explained in the README on GitHub.

- English: [README.md](https://github.com/tobokegao/ToboSampler/blob/main/README.md)
- Japanese: [README_ja.md](https://github.com/tobokegao/ToboSampler/blob/main/README_ja.md)

## License and credits

TOBO SAMPLER started from [OtoSampler](https://github.com/tempma1n/OtoSampler) V1.2 by tempma1n and has been heavily reworked since. It is not compatible with OtoSampler's sound or settings. Please send questions and bug reports to [GitHub Issues](https://github.com/tobokegao/ToboSampler/issues), not to the original author.

Like the original, it is licensed under AGPL-3.0, and the source code is on [GitHub](https://github.com/tobokegao/ToboSampler). The filters were ported from Saike's [JSFX](https://github.com/JoepVanlier/JSFX).

Made with help from Claude.
{{< /lang >}}
