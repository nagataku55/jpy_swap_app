# jpy_swap_app

円金利スワップのレートを iPhone で見るための PWA。GitHub Pages で公開し、Safari の「ホーム画面に追加」で使う。

## ファイル
- `data.json` … 表示データ。**更新はこのファイルだけ書き換える。**
  - `today`, `close_date` … 日付（例 `2026/12/17`）
  - `rows` … `[テナー, realtime, close]` の配列。diff(bp) は画面で realtime − close から計算する。
- `index.html` … 画面。起動時・アプリに戻った時・「更新」ボタンで `data.json` を取り直す。
- `sw.js` … オフライン用キャッシュ。
- `manifest.webmanifest`, `icons/` … ホーム画面アイコンと全画面表示の設定。

## ForwardRate
- `data.json` の `forwards` に `[名前, realtime, close]`（例 `["2Y1Y", 1.99654, 1.99020]`）を持つ。
- 計算は [jpy-swap-bdh](https://github.com/nagataku55/jpy-swap-bdh) の `curves.build_curve` / `forward_swap_rate`（QuantLib, TONA OIS, TKB, スポット T+2）を使う。realtime は today、close は close_date を評価日にする。
- 手元で計算: `pip install QuantLib` → `python tools/compute_forwards.py <jpy-swap-bdh のパス> data.json`
- main の `data.json` が更新されると GitHub Actions（`.github/workflows/forwards.yml`）が自動で再計算してコミットする。
- 表示するフォワードを増やすときは `tools/compute_forwards.py` の `SPECS` と `index.html` の `FWD` を両方変える。
