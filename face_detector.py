from __future__ import annotations

from typing import List, Tuple

import mediapipe as mp
import numpy as np
from PIL import Image

FaceBox = Tuple[int, int, int, int]


def detect_faces(image: Image.Image, min_detection_confidence: float = 0.5) -> List[FaceBox]:
    """Detect faces in a PIL image and return pixel boxes as (x, y, w, h)."""
    rgb = image.convert("RGB")
    arr = np.array(rgb)

    detector = mp.solutions.face_detection.FaceDetection(
        model_selection=1, min_detection_confidence=min_detection_confidence
    )

    results = detector.process(arr)
    detector.close()

    if not results.detections:
        return []

    h, w, _ = arr.shape
    boxes: List[FaceBox] = []

    for detection in results.detections:
        bbox = detection.location_data.relative_bounding_box
        x = max(0, int(bbox.xmin * w))
        y = max(0, int(bbox.ymin * h))
        bw = int(bbox.width * w)
        bh = int(bbox.height * h)

        bw = max(1, bw)
        bh = max(1, bh)

        if x + bw > w:
            bw = w - x
        if y + bh > h:
            bh = h - y

        if bw > 0 and bh > 0:
            boxes.append((x, y, bw, bh))

    return boxes
