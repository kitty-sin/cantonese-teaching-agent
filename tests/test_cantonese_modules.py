# 粵語模組單元測試 (test_cantonese_modules.py)
import os
import pytest
from src.jyutping.piau import JyutpingPiau
from src.jyutping.validator import JyutpingValidator
from src.tts.generator import TaigiTTS


def test_jyutping_piau():
    piau = JyutpingPiau()
    res = piau.piau("今日天氣真係好，我哋一齊去街市買嘢。")
    assert res["jyutping"] is not None
    assert "gam1" in res["jyutping"]
    assert "ngo5" in res["jyutping"]
    assert res["source"] == "pycantonese"


def test_jyutping_validator():
    ok, errors = JyutpingValidator.validate_text("gam1 jat6 tin1 hei3")
    assert ok is True
    assert len(errors) == 0

    ok_invalid, errors_invalid = JyutpingValidator.validate_text("invalid123 xyz9")
    assert ok_invalid is False
    assert len(errors_invalid) > 0


def test_edge_tts_cantonese(tmp_path):
    tts = TaigiTTS()
    tts.provider = "edge_tts"
    out_file = str(tmp_path / "test_cantonese.mp3")
    ok = tts.synthesize_sentence("早晨，歡迎學習廣東話！", out_file)
    assert ok is True
    assert os.path.exists(out_file)
    assert os.path.getsize(out_file) > 0
