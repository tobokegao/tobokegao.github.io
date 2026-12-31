# 設計判断の記録

サイトの作りを決めたときの「なぜそうしたか」を、1件1ファイルで残す。
コミットの履歴にも残るが、文言の修正や小さな追加に埋もれて探しづらいので、大事な判断だけをここに集める。

## 書き方

- ファイル名は`番号-短い名前.md`（例: `0007-font-grid.md`）。番号は続きから振る。
- 中身は次の4つ。長く書かない。
  - **日付**: 決めた日
  - **決めたこと**: 何をどうするか
  - **理由**: なぜそうしたか。試してやめた案があれば、それも書く
  - **守り方**: 作業のときに気をつけること
- 判断を変えるときは、古い記録を消さずに「0009で変更」のように書き足し、新しい記録を足す。

## 一覧

- [0001 DOSのテキスト画面の見た目](0001-dos-look.md)
- [0002 下から黄色で照らす](0002-lit-from-below.md)
- [0003 日本語と英語を一つのページに持つ](0003-both-languages.md)
- [0004 データの更新は半自動](0004-semi-automatic-data.md)
- [0005 ニュースは活動ログにする](0005-news-as-activity-log.md)
- [0006 Xのアーカイブから過去の出演を拾う](0006-x-archive.md)
- [0007 ログの行のページに本文を書けるようにする](0007-log-row-articles.md)
- [0008 デザインの一覧には小さい画像を出す](0008-design-thumbnails.md)
- [0009 読み込み先と権限をしぼる](0009-security-hardening.md)
- [0010 ページの移り変わりを速く見せる](0010-faster-page-changes.md)
- [0011 ページを移るときは真ん中の窓だけを差し替える](0011-swap-the-middle-window.md)
- [0012 リリースと動画の題名に英語の表示を足す](0012-english-titles.md)
- [0013 読み込みのメーターをCSSのアニメーションで動かす](0013-meter-in-css.md)
- [0014 履歴に足すのは、新しいページが画面に出てから](0014-history-after-paint.md)
- [0015 カードのジャケットとサムネイルはサイトに置く](0015-covers-on-the-site.md)
- [0016 ドット絵のアイコンはページの中に持つ](0016-icons-in-the-page.md)
- [0017 Aboutの人形は、ページを組み立てているあいだも回す](0017-spin-off-main-thread.md)
- [0018 決まりの点検をスクリプトにして、コミットとpushの前に回す](0018-check-gate.md)
- [0019 日本語の文では、英字・数字の前後に半角スペースを入れない](0019-no-space-around-latin.md)
- [0020 アーカイブより新しいポストは、URLから候補に足す](0020-x-posts-by-url.md)
- [0021 Xのアーカイブから、話題でつながるノートを作る](0021-notes-from-x-archive.md)
- [0022 /memo/は別のリポジトリ（tobokegao/memo）で公開する](0022-memo-in-its-own-repository.md)
- [0023 年表を「なりたち」にし、線は直角だけで引き、段はつながる相手の近くに置く](0023-timeline-layout.md)
- [0024 ジャンルのつながりはDBpediaを優先する](0024-genre-links-from-dbpedia.md)
- [0025 ジャンルを選ぶと小さな窓を開き、Wikipediaの要約を出す](0025-genre-box-with-wikipedia-summary.md)
- [0026 スクロールバーはTRACKMENTOの作りを流用する](0026-scrollbars-from-trackmento.md)
- [0027 XとBlueskyのアイコンを、四角い色地に白抜きにする](0027-x-and-bluesky-on-tiles.md)
- [0028 ReaScratchの紹介ページは、このサイトの中に置く](0028-reascratch-page.md)
- [0029 アーカイブより新しいポストとリポストは、ブラウザでプロフィールから番号を拾って足す](0029-posts-after-archive-from-browser.md)
- [0030 Xのポストとリポストは、1日1回Windowsのタスクで取り込み、プレビューまで出す](0030-daily-x-update.md)
- [0031 メモの検索で、Xと同じfrom:やsince:を使えるようにする](0031-memo-search-operators.md)
- [0032 メモのページに、ポストを引いて答える「ミニとぼけがお」を置く（AIは使わない）](0032-mini-tobokegao.md)
- [0033 相互リンク用のバナーを、昔の個人サイトのバナーの作りでGIFにする](0033-link-banners.md)
- [0034 プレビューにだけ出すものは、previewリポジトリの別の枝に置く](0034-preview-extras.md)
- [0035 リンク先のバナーは写しを置き、縦40にそろえ、小さいボタンは別の列に実寸で並べる](0035-other-sites-banners.md)
- [0036 ログの行のリンクには、行き先が分かる名前を付ける](0036-link-names.md)
- [0037 確認用ページは、このリポジトリに`renewal`をpushするだけで組み立て直す](0037-preview-from-one-push.md)
- [0038 メモの検索の索引は、Node.jsを通さずPagefindの配布物で作る](0038-pagefind-without-node.md)
- [0039 ReaScratchのページの英語表示では、デモ動画をYouTubeで出す](0039-reascratch-english-youtube.md)
- [0040 トップのリンクの下に、TRACKMENTOとReaScratchのアイコンを別の列で置く](0040-home-projects-row.md)
- [0041 リンクのカードを英語で出すための、小さな英語のページを置く](0041-english-card-pages.md)
- [0042 大衆音楽の歴史の文書から、ジャンルをなりたちに足す](0042-genres-from-history-document.md)
- [0043 記事の箇条書きに画像を入れるときは、1枚ずつ中央に置き、項目のあいだを広げる](0043-screenshots-in-lists.md)
- [0044 ツールの記事は1ページのまま、タグのボタンと文字検索で絞り込む](0044-tool-tags.md)
- [0045 メモのポストに、検索用の語をClaudeで付ける（組み立ての前に手元で）](0045-post-search-words.md)
- [0046 ミニとぼけがおは、同じ意味の語の表で、書き方の違う語もまとめて探す](0046-same-words-table.md)
- [0047 アーカイブで途中までのリポストは、全文を読み直す](0047-retweets-in-full.md)
- [0048 メモの検索の索引は、ポストを1日ごとのページにして作る](0048-search-index-by-day.md)
- [0049 Tobo Exciterのデモ動画は、ファイルをサイトに置いて出す](0049-video-file-on-the-site.md)
- [0050 Xの取り込みが止まった日は、スマホに知らせる](0050-tell-the-phone-when-x-stops.md)
- [0051 ログの行のページのYouTubeの絵は、大きいものをサイトに置く](0051-large-youtube-pictures-on-log-pages.md)
- [0052 新しいポストのタグは、サイトを更新するときにClaude Codeで付ける](0052-tag-posts-without-the-api.md)
