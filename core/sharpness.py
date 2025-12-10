import cv2
import numpy as np

class SharpnessAnalyzer:

    def sharpness_score(self, image_path: str) -> float:
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError("⚠️ Error loading image")

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        lap = cv2.Laplacian(gray, cv2.CV_64F)

        return round(float(lap.var()), 2)
