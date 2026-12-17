# jpy_swap_app

円金利スワップのレートを iPhone で見るための PWA。GitHub Pages で公開し、Safari の「ホーム画面に追加」で使う。

## データ
表示データは Private リポジトリ `nagataku55/jpy_swap_data` の `data.json` にあり、このリポジトリには置かない（コードのみ公開）。
アプリは iPhone に保存した読み取り専用の GitHub トークン（fine-grained、jpy_swap_data のみ、Contents: Read-only）で GitHub API から取得し、最後に取得したデータを端末に保存してオフライン時に表示する。
データ形式・フォワード計算（`tools/compute_forwards.py`、GitHub Actions）は jpy_swap_data 側を参照。

## ファイル
- `index.html` … 画面。起動時・アプリに戻った時・「Refresh」で data.json を取り直す。
- `sw.js` … 画面のオフライン用キャッシュ。
- `manifest.webmanifest`, `icons/` … ホーム画面アイコンと全画面表示の設定。
