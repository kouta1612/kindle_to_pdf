import argparse
import pyautogui
import time
import os
from datetime import datetime

# スクリーンショットを保存するフォルダ名
OUTPUT_FOLDER = "book_screenshots"

def jpeg_quality(value: str) -> int:
    try:
        quality = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("画質は 1〜100 の整数で指定してください")
    if not 1 <= quality <= 100:
        raise argparse.ArgumentTypeError("画質は 1〜100 の整数で指定してください")
    return quality

def get_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument('--direction', '-d', default='left', choices=['left', 'right'], type=str)
    parser.add_argument('--pages', '-p', type=int, default=300)
    parser.add_argument('--wait', '-t', type=float, default=0.5)
    parser.add_argument('--quality', '-q', type=jpeg_quality, default=90,
                        help="JPEG画質（1〜100、デフォルト: %(default)s）")

    return parser.parse_args()

def create_dir(folder_name: str) -> str:
    desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
    output_dir = os.path.join(desktop_path, folder_name)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    return output_dir

def screenshot(dir_path, direction: str, pages, wait: float, quality: int = 90):
    for i in range(pages):
        page = i + 1
        print(f">>> {page} / {pages} ページ目を撮影中...")

        file_path = os.path.join(dir_path, get_filename())

        pyautogui.screenshot().convert("RGB").save(file_path, quality=quality)
        pyautogui.press(direction) 
        time.sleep(wait)

def get_filename() -> str:
    filename = datetime.now().strftime("%Y%m%d%H%M%S%f")
    return filename + ".jpg"

def main():
    # 引数の取得
    args = get_args()

    # デスクトップに保存先フォルダを作成
    dir_path = create_dir(OUTPUT_FOLDER)

    # スクショ準備
    print(">>> 5秒後に自動撮影を開始します。")
    print(">>> Kindleアプリをフルスクリーンで最前面に表示してください。")
    time.sleep(5)

    # スクショ
    screenshot(dir_path, args.direction, args.pages, args.wait, args.quality)

    print(f">>> 撮影が完了しました。")
    print(f"デスクトップの '{OUTPUT_FOLDER}' フォルダに画像が保存されました。")

if __name__ == "__main__":
    main()
