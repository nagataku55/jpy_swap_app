# jpy_swap_app

円金利スワップのレートを iPhone で見るための PWA。GitHub Pages で公開し、Safari の「ホーム画面に追加」で使う。

## ファイル
- `data.json` … 表示データ。**更新はこのファイルだけ書き換える。**
  - `today`, `close_date` … 日付（例 `2026/12/17`）
  - `rows` … `[テナー, realtime, close]` の配列。diff(bp) は画面で realtime − close から計算する。
- `index.html` … 画面。起動時・アプリに戻った時・「更新」ボタンで `data.json` を取り直す。
- `sw.js` … オフライン用キャッシュ。
- `manifest.webmanifest`, `icons/` … ホーム画面アイコンと全画面表示の設定。
