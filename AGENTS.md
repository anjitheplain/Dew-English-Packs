# AGENTS.md — AI 에이전트 작업 규칙

이 저장소에서 작업하는 모든 AI 에이전트(Gemini, Claude, Codex 등)는 아래 규칙을 따릅니다.

1. 작업을 시작하기 전에 [README.md](README.md)와 [QUESTION_PACK_GUIDE.md](QUESTION_PACK_GUIDE.md)를 먼저 읽습니다.
2. **저작권 안전**: 기출문제 원문, 상업 교재, 뉴스 기사 전문을 복사하지 않습니다. 공개된 사실만 참고해 완전히 새로운 영어 지문·질문·선지·해설을 작성하고, 뉴스 기반 문항은 출처 URL과 확인 날짜를 [SOURCES.md](SOURCES.md) 또는 결과 보고에 남깁니다.
3. **비파괴 원칙**: 사용자가 명시적으로 수정을 요청하지 않은 한 기존 `packs/` 파일과 [tools/validate_pack.py](tools/validate_pack.py)를 덮어쓰거나 삭제하지 않습니다. 새 문제팩은 `packs/dew-YYYYMMDD-topic.json`으로 추가합니다.
4. **검증 필수**: 새 문제팩을 작성하거나 수정한 뒤 반드시 저장소 루트에서 아래 명령을 실행하고 결과를 보고합니다.
   ```bash
   python3 tools/validate_pack.py packs/<파일명>.json
   ```
5. **민감 정보 금지**: API 키, 토큰, 개인 정보, 유료 콘텐츠 원문을 커밋하거나 출력하지 않습니다.
6. **정답·해설·어휘 정합성**: 정답 번호(1~4) 분포가 편중되지 않게 하고, 해설에 적힌 정답 번호가 `answer` 필드와 정확히 일치하는지 확인합니다.
