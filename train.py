"""
Train a YOLOv8 model to detect powerline assets (poles, wires, etc.).

Usage:
    cd powerline-fault-detection
    python train.py

Prerequisites:
    - Install dependencies: pip install -r requirements.txt
    - Create YOLO-format labels in the 'labels/' folder for each image in 'images/'.
    - Adjust dataset.yaml if you change class names or structure.
"""

from pathlib import Path

from ultralytics import YOLO


def main() -> None:
    project_root = Path(__file__).resolve().parent

    # Paths
    data_yaml = project_root / "dataset.yaml"

    if not data_yaml.is_file():
        raise FileNotFoundError(f"dataset.yaml not found at {data_yaml}")

    # Load a small pre-trained YOLOv8 model as a starting point
    # You can switch to 'yolav8s.pt' or larger variants if you have more data/compute.
    model = YOLO("yolov8n.pt")

    # Training configuration – adjust as needed
    model.train(
        data=str(data_yaml),
        imgsz=1024,  # image size (can reduce to 640 if GPU memory is limited)
        epochs=50,
        batch=2,
        name="powerline_yolov8n",
        project=str(project_root / "runs" / "detect"),
        exist_ok=True,
        patience=10,
    )

    print("\nTraining complete.")
    print(
        "Check the 'runs/detect/powerline_yolov8n/' directory for logs and weights "
        "(best.pt, last.pt)."
    )


if __name__ == "__main__":
    main()


