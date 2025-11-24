import argparse
import sys
import cv2

#!/usr/bin/env python3
"""
OpenCV でカメラ映像を取得し、ぼかして表示する
起動時の引数 --radius でぼかしの強さを調整可能
Qキーを入力すると終了する
"""


def parse_args():
    p = argparse.ArgumentParser(description="Camera blur demo (press Q to quit)")
    p.add_argument("--radius", type=float, default=5.0,
                   help="Gaussian blur sigma (<=0 means no blur). Default: 5.0")
    p.add_argument("--camera", type=int, default=0, help="Camera index (default 0)")
    return p.parse_args()

def main():
    args = parse_args()

    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        print(f"カメラを開けませんでした (index={args.camera})", file=sys.stderr)
        sys.exit(1)

    window_name = f"Blurred Camera (radius={args.radius})"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("フレームを取得できませんでした。", file=sys.stderr)
                break

            if args.radius > 0:
                # ksize=(0,0) と sigmaX=args.radius を指定すると OpenCV が自動でカーネルを決定する
                blurred = cv2.GaussianBlur(frame, (0, 0), sigmaX=args.radius, sigmaY=args.radius)
            else:
                blurred = frame

            cv2.imshow(window_name, blurred)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == ord('Q'):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()