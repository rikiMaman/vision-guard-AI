import cv2
import numpy as np

class ArtifactAnalyzer:

    def detect_jpeg_blocking(self, image_path: str) -> float:
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            raise ValueError("⚠️ Could not load image")

        h, w = img.shape
        block = 8
        blocks = []

        for y in range(0, h - block, block):
            for x in range(0, w - block, block):
                small = img[y:y+block, x:x+block]
                blocks.append(small.std())

        return round(float(np.mean(blocks)), 2)
