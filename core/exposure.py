import cv2
import numpy as np

class ExposureAnalyzer:

    def analyze_exposure(self, image_path: str) -> dict:
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError("⚠️ Cannot load image for exposure analysis")

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        mean_brightness = float(np.mean(gray))

        # היסטוגרמה
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256]).flatten()

        highlight_clipping = int(hist[250:].sum())
        shadow_clipping = int(hist[:5].sum())

        return {
            "mean_brightness": round(mean_brightness, 2),
            "highlight_clipping": highlight_clipping,
            "shadow_clipping": shadow_clipping
        }
