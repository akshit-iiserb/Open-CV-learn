"""Play a video with OpenCV and close the window cleanly.

Run from the repo root (or anywhere) with the project venv:
    uv run python src/open_cv_learn/play_video.py
    uv run python src/open_cv_learn/play_video.py some/other.mp4

Controls: click the video window, then press `q` or Esc to quit.
Closing the window with the X button also quits.

The bug this fixes: the old loop ended with `break` but never called
`vid.release()` / `cv2.destroyAllWindows()`, and it threw away the
`cv2.waitKey(1)` result, so there was no way to quit and the window
stayed on screen forever.
"""

import argparse
from pathlib import Path

import cv2

WINDOW = "test_vid"
DEFAULT_VIDEO = Path(__file__).parent / "test.mp4"


def resize_to_height(frame, max_height: int):
    """Shrink oversized frames (test.mp4 is 2160x3840) keeping aspect."""
    if max_height <= 0 or frame.shape[0] <= max_height:
        return frame
    scale = max_height / frame.shape[0]
    size = (round(frame.shape[1] * scale), max_height)
    return cv2.resize(frame, size)


def play(path: Path, max_frames: int = 0, max_height: int = 1080) -> None:
    vid = cv2.VideoCapture(str(path))
    if not vid.isOpened():
        raise SystemExit(f"Could not open video: {path}")

    fps = vid.get(cv2.CAP_PROP_FPS) or 25
    delay_ms = max(1, round(1000 / fps))  # waitKey(1) = play as fast as possible
    shown = 0

    try:
        while True:
            success, frame = vid.read()
            if not success:
                break  # end of video

            cv2.imshow(WINDOW, resize_to_height(frame, max_height))

            key = cv2.waitKey(delay_ms) & 0xFF
            if key == ord("q") or key == 27:  # q or Esc
                break

            try:
                if cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
                    break  # user clicked the X button
            except cv2.error:
                break  # window was destroyed

            shown += 1
            if max_frames and shown >= max_frames:
                break
    finally:
        # ALWAYS clean up, even on error / Ctrl+C — this was missing before.
        vid.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", nargs="?", type=Path, default=DEFAULT_VIDEO)
    parser.add_argument("--max-frames", type=int, default=0,
                        help="quit after N frames (0 = play to the end)")
    parser.add_argument("--max-height", type=int, default=1080,
                        help="downscale tall videos to this height (0 = off)")
    args = parser.parse_args()
    play(args.video, max_frames=args.max_frames, max_height=args.max_height)
