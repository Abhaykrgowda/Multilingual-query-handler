from langdetect import detect, DetectorFactory

# Ensure consistent language detection
DetectorFactory.seed = 0

def detect_language(text: str) -> str:
    try:
        return detect(text)
    except Exception:
        return "en"  # fallback
