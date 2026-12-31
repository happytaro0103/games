# 作業メモ（Claude 用）：Games の一覧

> **返事・説明・質問・PR の本文・コミットメッセージは、すべて日本語で書く。英語で書かない。**（依頼者は英語が読めない）

作業の前に、親ページのリポジトリ `happytaro0103/happytaro0103.github.io` の `CLAUDE.md`（全アプリ共通の決まり）を読み、あわせて従う。
このリポジトリは**公開**。個人の情報や、非公開の内容を書かない。

## このページ
- 住所：https://happytaro0103.github.io/games/ 。テーブルゲームのアプリ（ブラックジャック・バカラ・ポーカー）の一覧と、各アプリの解説記事への入口。6言語（日本語はフォルダなし、ほかは en/・es/・ko/・zh-hans/・zh-hant/）。
- 作業用と公開用には分けず、main がそのまま公開される（GitHub Pages、main の / ）。作業メモ・説明・道具は `_config.yml` の `exclude` で公開から外す。
- 2026年12月に、親ページ（ドメインのトップ）から移した。トップは全アプリ（Games・税理士試験）への入口「happytaro0103」になった。
- ドメイン全体のもの（ads.txt・robots.txt・サイトマップの目次・所有者確認のタグ・検索結果のサイト名の構造化データ・規約・プライバシー・お問い合わせ・このサイトについて）は親ページに置く。ここのフッターのリンクは、親ページのそれらのページを指す。
- 各ゲームの左上の「Games」は、このページへ戻るリンク。

## 変更するときに必ずやること
- ページは `python3 tools/build_games.py` で作り直す（HTML を手で直さない）。終わったら `rm -rf tools/__pycache__`。
- 文言は `tools/content.py`（HOME：一覧の文言、GUIDES：解説記事の欄）。簡体字は繁体字から `tools/t2s.py` で作るので、繁体字を足したら変換されずに残った字がないか確かめ、`tools/t2s.py` に足す。
- アプリ側で記事の題名・ファイル名を変えたら、`tools/content.py` の GUIDES も直す。
- ゲームを足したら、`tools/build_games.py` の `APPS`、`tools/content.py` の HOME と GUIDES、親ページの入口（トップ）とサイトマップの目次も直す。
- ロゴ・アイコンの画像を差し替えたら、`ICON_V` と manifest.webmanifest の `?v=` を上げる。アイコンは親ページの `node tools/brand/make_brand.js ../games Games` で作る。
