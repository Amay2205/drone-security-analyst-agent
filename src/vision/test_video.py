
from pathlib import Path

from video_processor import extract_frames


PROJECT_ROOT = Path(__file__).resolve().parents[2]

video_path = PROJECT_ROOT / "videos" / "security_test.mp4"

output_folder = PROJECT_ROOT / "data" / "sample_frames"

extract_frames(
    video_path=video_path,
    output_folder=output_folder,
    frame_interval=2
)
