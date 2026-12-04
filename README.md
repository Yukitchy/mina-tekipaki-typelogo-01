# tekipaki タイプロゴ10案（ChatGPT描き下ろし・赤瀬ミナ）
ボード: https://yukitchy.github.io/mina-tekipaki-typelogo-01/
- 生成: `zsh tools/gen.sh <番号> [追加指示]` → gen/N.png（案の中身は tools/concepts.tsv。並列で投げると429になるので1案ずつ）
- 切り出し: `python3 tools/cut.py 1 2 …` → out/N-word.png（透過）・N-lockup.png（正本アイコン assets/ と横組み）・N-og.jpg
- ボード: `python3 tools/build.py`
アイコンは mina-tekipaki-logo-01/seihon の正本をコピーしたもの（形は触らない）。本番反映はユウキの選択後。
