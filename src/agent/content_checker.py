# 廣東話教材內容自動檢核 (content_checker.py)
import re
import unicodedata
from typing import Dict, Any, List

# 華語慣用詞 -> 建議廣東話地道用字
MANDARIN_HINTS = {
    "老闆": "老細 (lou5 sai3)",
    "一些": "啲 (di1)",
    "什麼": "乜嘢 (mat1 je5)",
    "甚麼": "乜嘢 (mat1 je5)",
    "怎麼": "點樣 (dim2 joeng2)",
    "這個": "呢個 (nei1 go3)",
    "那個": "嗰個 (go2 go3)",
    "沒有": "冇 (mou5)",
    "現在": "依家 (ji1 gaa1)",
    "漂亮": "靚 (leng3)",
    "我們": "我哋 (ngo5 dei6)",
    "你們": "你哋 (nei5 dei6)",
    "他們": "佢哋 (keoi5 dei6)",
    "一起": "一齊 (jat1 cai4)",
}

_PUNCT = "，。！？、；：「」『』（）,.!?;:\"'()…—～~ 　\n\r\t"


def _count_hanji(text: str) -> int:
    """計算 CJK 漢字數（排除標點與空白）。"""
    return sum(1 for c in text if "一" <= c <= "鿿")


def _count_syllables(jyutping: str) -> int:
    """計算粵拼 (Jyutping) 音節數。"""
    if not jyutping:
        return 0
    return len(re.findall(r"\b[a-zA-Z]+[1-6]?\b", jyutping))


def check_lesson_content(data: Dict[str, Any]) -> List[str]:
    """檢核廣東話教案內容合規性與用字適切性。"""
    warnings = []

    for idx, dia in enumerate(data.get("dialogues", [])):
        hanji = dia.get("hanji", "")
        jp = dia.get("jyutping", "")
        for m_word, yue_hint in MANDARIN_HINTS.items():
            if m_word in hanji:
                warnings.append(f"對話第 {idx+1} 句「{hanji}」包含華語用語「{m_word}」，建議改用廣東話「{yue_hint}」。")

    return warnings
