# kindle から PDF を作成するライブラリ

## 環境構築

```terminal
pip3 install -r requirements.txt
```

## スクリーンショット

スクリーンショットは JPEG（`.jpg`）で保存します。

### デフォルト版

```terminal
python3 ./screenshot.py
```

### オプション指定版

```terminal
python3 ./screenshot.py -d right -p 500 -t 1 -q 85
```

### オプション一覧

```text
d: ページをめくる方向(left or right)
p: 全体で何ページ分のスクリーンショットを行うか
t: 何秒ごとにスクリーンショットを行うか（小数可。例: 0.5）
q / --quality: JPEG画質（1〜100の整数。未指定なら90）
```

## PDF 作成

### デフォルト版

JPEGとPNGをファイル名順に埋め込みます。

```terminal
python3 ./create_pdf.py
```

### 容量を小さくする

`-s` で縮小倍率を指定すると、PDFに埋め込む画像だけを縮小します。`0.5` なら縦横が半分になり、ピクセル数は約4分の1になります。

```terminal
python3 ./create_pdf.py -s 0.5
```

### オプション一覧

```text
s: PDFに埋め込む画像の縮小倍率（0より大きく1以下。未指定なら縮小しない）
```
