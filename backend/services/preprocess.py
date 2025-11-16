import re


def clean_text(text: str) -> str:
# basic cleaning
text = text.decode() if isinstance(text, bytes) else text
text = re.sub(r"\s+", " ", text)
return text.strip()