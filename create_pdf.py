from contextlib import redirect_stderr
import argparse
import os
import tempfile
import img2pdf
from datetime import datetime
from typing import Optional
from PIL import Image
from PIL.JpegImagePlugin import get_sampling

# PDFを保存するフォルダ名(スクショ画像もここにある前提)
OUTPUT_FOLDER = "book_screenshots"

desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
output_dir = os.path.join(desktop_path, OUTPUT_FOLDER)

def get_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument('--scale', '-s', type=scale_factor, default=None)
    return parser.parse_args()

def scale_factor(value: str) -> float:
    try:
        scale = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("倍率には数値を指定してください")
    if scale <= 0 or scale > 1:
        raise argparse.ArgumentTypeError("倍率は 0 より大きく 1 以下にしてください（例: 0.5）")
    return scale

def generate_filename() -> str:
    now = datetime.now()
    return now.strftime("%Y%m%d%H%M%S") + ".pdf"

def collect_images(folder: str) -> list[str]:
    images = []
    for fname in sorted(os.listdir(folder)):
        if fname.lower().endswith((".jpg", ".jpeg", ".png")):
            images.append(os.path.join(folder, fname))
    return images

def resize_image(src: str, dest: str, scale: float) -> None:
    with Image.open(src) as image:
        width = max(1, round(image.width * scale))
        height = max(1, round(image.height * scale))
        resized = image.resize((width, height), Image.Resampling.LANCZOS)
        if image.format == "JPEG":
            resized.save(dest, optimize=True, qtables=image.quantization,
                         subsampling=get_sampling(image))
        else:
            resized.save(dest, optimize=True)

def scaled_copies(images: list[str], scale: float, tmp_dir: str) -> list[str]:
    copies = []
    for path in images:
        dest = os.path.join(tmp_dir, os.path.basename(path))
        resize_image(path, dest, scale)
        copies.append(dest)
    return copies

def write_pdf(images: list[str], output_path: str) -> None:
    with open(output_path, "wb") as f:
        with open(os.devnull, "w") as devnull:
            with redirect_stderr(devnull): # ライブラリ警告ログ削除
                f.write(img2pdf.convert(images)) # PDFに変換

def create_pdf(folder: str, filename: str, scale: Optional[float] = None) -> None:
    print(f"PDF作成中：{filename}")

    images = collect_images(folder)
    if not images:
        print("JPEG・PNG画像が見つかりませんでした。")
        return

    output_path = os.path.join(output_dir, filename)
    if scale is None or scale == 1:
        write_pdf(images, output_path)
    else:
        print(f"画像を {scale} 倍に縮小してPDFへ埋め込みます。")
        with tempfile.TemporaryDirectory() as tmp_dir:
            write_pdf(scaled_copies(images, scale, tmp_dir), output_path)

    print("PDFが完成しました。")

def main():
    args = get_args()

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    create_pdf(output_dir, generate_filename(), args.scale)

if __name__ == "__main__":
    main()
