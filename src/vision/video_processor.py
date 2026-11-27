
import cv2
from pathlib import Path


def extract_frames(video_path, output_folder, frame_interval=2):
    """
    Extract frames from a video at regular time intervals.

    Args:
        video_path: Input video file path.
        output_folder: Folder where extracted frames are saved.
        frame_interval: Extract one frame every N seconds.
    """

    video_path = Path(video_path)
    output_folder = Path(output_folder)

    if not video_path.exists():
        raise FileNotFoundError(
            f"Video file not found: {video_path}"
        )

    output_folder.mkdir(parents=True, exist_ok=True)

    video = cv2.VideoCapture(str(video_path))

    if not video.isOpened():
        raise ValueError("Unable to open video file.")

    fps = video.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        video.release()
        raise ValueError("Unable to determine video frame rate.")

    total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

    duration = total_frames / fps

    frame_step = max(1, int(fps * frame_interval))

    frame_id = 0
    saved_count = 0

    print(f"Video duration: {duration:.2f} seconds")
    print(f"Video FPS: {fps:.2f}")

    while True:

        success, frame = video.read()

        if not success:
            break

        if frame_id % frame_step == 0:

            timestamp = frame_id / fps

            filename = f"frame_{saved_count + 1:04d}.jpg"

            output_path = output_folder / filename

            cv2.imwrite(str(output_path), frame)

            print(
                f"Saved {filename} | "
                f"Timestamp: {timestamp:.2f}s"
            )

            saved_count += 1

        frame_id += 1

    video.release()

    print(f"\nTotal frames extracted: {saved_count}")

    return saved_count
