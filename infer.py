"""
Run inference with a trained YOLOv8 model on powerline images.

Usage (from project root):
    cd powerline-fault-detection
    python infer.py              # runs on all images in ./images
    python infer.py --source images/Copy\\ of\\ IMG00108.JPG

The script will:
    - Load runs/detect/powerline_yolov8n/weights/best.pt if available,
      otherwise fall back to yolov8n.pt.
    - Save annotated images under runs/detect/powerline_inference/.
"""

import argparse
from pathlib import Path

from ultralytics import YOLO


def get_model(root: Path) -> YOLO:
    """Load the trained model if present, otherwise fall back to the base YOLOv8n model."""
    trained_weights = (
        root / "runs" / "detect" / "powerline_yolov8n" / "weights" / "best.pt"
    )

    if trained_weights.is_file():
        print(f"Loading trained model from: {trained_weights}")
        return YOLO(str(trained_weights))

    print(
        "Trained model not found. Falling back to base 'yolov8n.pt'. "
        "Train first with 'python train.py' for best results."
    )
    return YOLO("yolov8n.pt")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run YOLOv8 inference on powerline images.")
    parser.add_argument(
        "--source",
        type=str,
        default="images",
        help="Path to image or directory of images (default: 'images').",
    )
    parser.add_argument(
        "--conf",
        type=float,
        default=0.25,
        help="Confidence threshold for detections (default: 0.25).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    project_root = Path(__file__).resolve().parent
    source_path = project_root / args.source

    if not source_path.exists():
        raise FileNotFoundError(f"Source path not found: {source_path}")

    model = get_model(project_root)

    # Run prediction
    results = model.predict(
        source=str(source_path),
        conf=args.conf,
        save=True,
        project=str(project_root / "runs" / "detect"),
        name="powerline_inference",
        exist_ok=True,
    )

    print("\nInference complete.")
    print("Annotated images saved under 'runs/detect/powerline_inference/'.")
    print(f"Processed {len(results)} image(s).")


if __name__ == "__main__":
    main()


