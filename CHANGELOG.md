# 變更紀錄 (CHANGELOG.md)

本專案版本紀錄。日期為香港時間 (HKT)。

## 2.0.0 (2026-07-28)

- 重構為純廣東話/粵語 AI Agent (cantonese-teaching-agent)。
- 標音系統：整合 `pycantonese` 粵拼 (Jyutping) 標音轉換與驗證模組 (`src/jyutping/`)。
- 語音合成：整合 Edge-TTS 廣東話神經網路語音 (`zh-HK-HiuMaanNeural` / `zh-HK-WanLungNeural`)。
- 詞庫資料：更新為正體粵語詞彙庫 `knowledge/dictionaries/vocabulary_db.json`。
- CLI 指令：提供 `python -m yue` (doctor, piau, tts, generate, games) 廣東話入口。
- 教學規範：完全適配 **香港教育局 (EDB) / 香港語言學學會粵語拼音方案 (Jyutping)** 規範。
