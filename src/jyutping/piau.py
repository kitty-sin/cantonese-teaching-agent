# 漢字 → 粵拼自動標音模組 (piau.py)
from typing import Dict, Any, Optional, List
import pycantonese


class JyutpingPiau:
    """漢字→粵拼標音器。"""

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}

    def piau(self, hanji: str) -> Dict[str, str]:
        """
        將廣東話/粵語漢字轉成粵拼數字調。
        回傳範例：
          {
            "jyutping": "gam1 jat6 tin1 hei3 zan1 hai6 hou2",
            "hanlo": "今(gam1)日(jat6)天(tin1)氣(hei3)真(zan1)係(hai6)好(hou2)",
            "source": "pycantonese"
          }
        """
        if not hanji or not hanji.strip():
            return {"jyutping": "", "hanlo": "", "source": "pycantonese"}

        parsed = pycantonese.characters_to_jyutping(hanji)
        jyutping_parts: List[str] = []
        hanlo_parts: List[str] = []

        for item in parsed:
            char_or_word, jp = item
            if jp:
                jyutping_parts.append(jp)
                if len(char_or_word) == 1:
                    hanlo_parts.append(f"{char_or_word}({jp})")
                else:
                    # 多字詞，例如 ('今日', 'gam1 jat6')
                    jps = jp.split()
                    if len(jps) == len(char_or_word):
                        paired = "".join(f"{c}({j})" for c, j in zip(char_or_word, jps))
                        hanlo_parts.append(paired)
                    else:
                        hanlo_parts.append(f"{char_or_word}({jp})")
            else:
                jyutping_parts.append(char_or_word)
                hanlo_parts.append(char_or_word)

        return {
            "jyutping": " ".join(jyutping_parts),
            "hanlo": "".join(hanlo_parts),
            "source": "pycantonese"
        }
