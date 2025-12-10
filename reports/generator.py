import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
import cv2
import numpy as np
import os

class PDFReportGenerator:

    def generate(self, image_path: str, results: dict, output="report.pdf"):
        # 1. צור קנבס PDF
        c = canvas.Canvas(output, pagesize=letter)
        c.setFont("Helvetica", 12)

        c.drawString(30, 750, "VisionGuard - Image Quality Report")
        c.drawString(30, 730, f"Image: {image_path}")

        # 2. שמירת ערכים
        y = 700
        for key, value in results.items():
            c.drawString(30, y, f"{key}: {value}")
            y -= 20

        # 3. ניתוח תמונה עבור גרפים
        img = cv2.imread(image_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # גרף היסטוגרמה
        plt.figure(figsize=(5,3))
        plt.hist(gray.ravel(), 256, [0,256])
        plt.title("Histogram (Brightness Distribution)")
        plt.xlabel("Pixel Intensity")
        plt.ylabel("Frequency")
        hist_img_path = "hist_temp.png"
        plt.savefig(hist_img_path)
        plt.close()

        # 4. הוספת הגרף ל-PDF
        c.drawImage(hist_img_path, 30, 350, width=300, height=200)

        # 5. ניקוי קבצים זמניים
        os.remove(hist_img_path)

        c.save()
        print("📄 PDF generated:", output)
