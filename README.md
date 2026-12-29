# 数学問題集

## 最初に一度だけ
1. このフォルダの中身を math リポジトリの main に置く(`.github` フォルダも忘れずに)
2. 古い `problems/chunk_001.js` を削除する
3. Settings → Pages → Source を **GitHub Actions** にする

## 問題の追加
1. 公開ページの「問題を作る」で入力し、「問題ファイルを保存」
2. できた `.json` をリポジトリに置く(`problems/` 内がおすすめ。名前も場所も自由)
3. コミットすると数分で反映される

修正は「ファイルを開く」→保存し、元のファイルを上書き。削除はファイルを消すだけ。

## 手元で確認
`python3 build.py && python3 -m http.server -d _site`
