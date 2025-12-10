from core.noise import NoiseAnalyzer
from core.exposure import ExposureAnalyzer
from core.sharpness import SharpnessAnalyzer
from reports.generator import PDFReportGenerator

def analyze_image(path):
    noise = NoiseAnalyzer().calculate_noise_score(path)
    exposure = ExposureAnalyzer().analyze_exposure(path)
    sharpness = SharpnessAnalyzer().sharpness_score(path)

    results = {
        "noise_score": noise,
        "sharpness_score": sharpness,
        "mean_brightness": exposure["mean_brightness"],
        "highlight_clipping": exposure["highlight_clipping"],
        "shadow_clipping": exposure["shadow_clipping"]
    }

    PDFReportGenerator().generate(path, results)
    return results

if __name__ == "__main__":
    img = "samples/sample2.jpg"
    print(analyze_image(img))
