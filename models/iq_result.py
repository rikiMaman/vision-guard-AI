from dataclasses import dataclass

@dataclass
class IQResult:
    image_path: str
    noise_score: float
