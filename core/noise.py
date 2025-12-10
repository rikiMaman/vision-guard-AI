import cv2
import numpy as np


class NoiseAnalyzer:

    def calculate_noise_score(self, image_path: str) -> float:
        """
        מחשב מדד רעש בסיסי לתמונה.
        ככל שהערך גבוה יותר — יש יותר רעש.
        """

        img = cv2.imread(image_path)

        if img is None:
            raise ValueError("⚠️ לא ניתן לטעון את התמונה")

        # המרה ל-YCrCb כדי להפריד בין Luma ל-Chroma
        ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
        Y, Cr, Cb = cv2.split(ycrcb)

        # חישוב רעש לומיננס (שינויים בערוץ ה-Y)
        luma_noise = np.std(Y)

        # רעש צבעוני — סטיית תקן של Cr ו-Cb
        chroma_noise = (np.std(Cr) + np.std(Cb)) / 2

        # ציון משוקלל
        noise_score = (luma_noise * 0.6) + (chroma_noise * 0.4)

        return round(float(noise_score), 2)
