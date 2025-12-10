from fastapi import FastAPI, File, UploadFile
from core.noise import NoiseAnalyzer
from core.exposure import ExposureAnalyzer
from core.sharpness import SharpnessAnalyzer
from reports.generator import PDFReportGenerator

import shutil

app = FastAPI()

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    # שמירת הקובץ שהועלה
    with open("temp.jpg", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    noise = NoiseAnalyzer().calculate_noise_score("temp.jpg")
    exposure = ExposureAnalyzer().analyze_exposure("temp.jpg")
    sharpness = SharpnessAnalyzer().sharpness_score("temp.jpg")

    results = {
        "noise_score": noise,
        "sharpness_score": sharpness,
        "mean_brightness": exposure["mean_brightness"],
        "highlight_clipping": exposure["highlight_clipping"],
        "shadow_clipping": exposure["shadow_clipping"]
    }

    # Create a report in PDF
    PDFReportGenerator().generate("temp.jpg", results, output="report.pdf")

    return {
        "status": "success",
        "results": results,
        "pdf": "report.pdf"
    }
