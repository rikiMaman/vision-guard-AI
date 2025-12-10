from core.noise import NoiseAnalyzer

def test_noise_analyzer():
    analyzer = NoiseAnalyzer()
    score = analyzer.calculate_noise_score("samples/sample1.jpg")

    assert score >= 0
