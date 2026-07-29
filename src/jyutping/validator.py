# 粵拼音節與格式驗證器 (validator.py)
import re
from typing import List, Tuple

INITIALS = {
    "b", "p", "m", "f", "d", "t", "n", "l",
    "g", "k", "ng", "h", "gw", "kw", "w",
    "z", "c", "s", "j", ""
}

VOWELS = {
    "aa", "aai", "aau", "aam", "aan", "aang", "aap", "aat", "aak",
    "ai", "au", "am", "an", "ang", "ap", "at", "ak",
    "e", "ei", "eu", "em", "eng", "ep", "ek",
    "i", "iu", "im", "in", "ing", "ip", "it", "ik",
    "o", "oi", "ou", "on", "ong", "ot", "ok",
    "u", "ui", "un", "ung", "ut", "uk",
    "oe", "oeng", "oek", "eo", "eun", "eut",
    "yu", "yun", "yut",
    "m", "ng"
}

JYUTPING_REGEX = re.compile(r"^([a-z]+)([1-6])$", re.IGNORECASE)


class JyutpingValidator:
    """粵拼格式驗證器。"""

    @staticmethod
    def validate_syllable(syllable: str) -> bool:
        """檢查單個音節是否為有效數字調粵拼（如 gam1, jat6）。"""
        syllable = syllable.strip().lower()
        match = JYUTPING_REGEX.match(syllable)
        if not match:
            return False
        phoneme, tone = match.groups()
        for init in sorted(INITIALS, key=len, reverse=True):
            if phoneme.startswith(init):
                final = phoneme[len(init):]
                if final in VOWELS:
                    return True
        return False

    @staticmethod
    def validate_text(jyutping_text: str) -> Tuple[bool, List[str]]:
        """檢查整段粵拼文字中的非標準音節。"""
        tokens = jyutping_text.strip().split()
        errors = []
        for token in tokens:
            cleaned = token.strip(".,;:!?，。！？")
            if cleaned and not JyutpingValidator.validate_syllable(cleaned):
                errors.append(cleaned)
        return len(errors) == 0, errors
