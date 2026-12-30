# Dew English 문제팩 저장소 (Dew-English-Packs)

**Dew English** 앱에서 바로 가져와 사용할 수 있는 **문제팩(`.json`) 제작 지침, 자동 검증 스크립트, 창작 문제은행 모음**입니다.  
앱 소스 코드와는 완전히 분리된 공개 저장소로, 누구나 AI 에이전트(Gemini, Claude, Codex 등)와 함께 새로운 문제팩을 만들고 검증해 공유할 수 있습니다.

## 주요 구성
- [QUESTION_PACK_GUIDE.md](QUESTION_PACK_GUIDE.md): 문제팩 JSON 스키마, 출제 기준, 저작권 안전 수칙
- [AGENTS.md](AGENTS.md) / [GEMINI.md](GEMINI.md): AI 에이전트가 작업 전 읽어야 할 공통 규칙
- [tools/validate_pack.py](tools/validate_pack.py): 형식, 크기, 중복 ID, 4지선다 유효성, 어휘(`words`) 누락 검증 스크립트
- [examples/sample-pack.json](examples/sample-pack.json): 최소 스키마 예시 (2문항)
- [packs/dew-20261230-exam-news-50.json](packs/dew-20261230-exam-news-50.json): 최신 시사·과학 뉴스 기반 20문항 + 9급 공무원 독해 유형 창작 30문항 (총 50문항)
- [SOURCES.md](SOURCES.md): 뉴스 기반 문항의 사실 확인 출처 URL 및 저작권 안내

## 저작권 원칙 (필수)
이 저장소는 **저작권 분쟁을 방지하기 위해** 아래 원칙을 엄격히 지킵니다.
1. **원문 복제 금지**: 기출문제 원문, 상업 문제집, 교과서, 언론사 기사 전문/문단을 그대로 복사하거나 붙여넣지 않습니다.
2. **사실 기반 재작성**: 최신 뉴스나 국제기구 보고서를 다룰 때는 **공개된 사실(수치·정책·연구 결과 등)**만 신뢰할 수 있는 출처에서 확인한 뒤, 완전히 새로운 영어 문장과 구성으로 독자 작성합니다.
3. **기출 유형 창작**: 공무원 영어 등 시험 대비 문항은 출제 **유형(주제, 일치, 추론, 빈칸, 어휘)**과 난이도만 참고해 새로 창작합니다.
4. **출처 기록**: 뉴스·보고서 사실을 참고한 팩은 [SOURCES.md](SOURCES.md) 또는 PR 본문에 출처 URL과 확인 날짜를 남깁니다.
5. **허위 기사 금지**: 창작 지문을 실제 언론사 기사나 특정 연도 실제 기출문제로 가장하지 않습니다.

> 이 저장소에 이미 포함된 문제나 저작권이 불분명한 외부 자료를 올리지 말아 주세요. 저작권 우려가 있는 파일은 즉시 이슈로 알려 주시면 검토 후 조치합니다.

## AI 에이전트와 함께 문제팩 만들기
이 저장소를 열거나 지침 파일을 첨부한 뒤, 아래와 같이 요청해 보세요.

> 이 저장소의 `AGENTS.md`와 `QUESTION_PACK_GUIDE.md`를 읽고, 공무원 영어 독해 수준의 새로운 창작 문제 20개를 만들어 줘. 기출 원문이나 뉴스 기사 전문을 복사하지 말고, 뉴스 기반 문항은 공개된 사실만 확인해 독자적으로 영작해 줘. 지문·발문·선지의 모든 단어에 문맥상 한국어 뜻을 `words`에 넣고, 정답 위치(1~4)를 고르게 배치한 뒤 `packs/dew-YYYYMMDD-topic.json`으로 저장해 줘. 마지막으로 `python3 tools/validate_pack.py packs/dew-YYYYMMDD-topic.json`을 실행해 오류가 없고 어휘 누락 경고가 0개인지 확인해 줘.

## 검증 방법
저장소 루트에서 아래 명령을 실행합니다.

```bash
python3 tools/validate_pack.py packs/dew-20261230-exam-news-50.json
```

통과 기준:
- `PASS` 출력 (JSON 문법, 중복 키/ID, 4지선다 중복, `answer` 1~4 정수, 파일 크기 ≤ 2,000,000바이트)
- 가능한 한 `0 vocabulary coverage warnings` (앱에서 단어를 길게 눌러 뜻을 볼 수 있도록 모든 등장 토큰 수록 권장)

## Dew English 앱에 가져오기
1. 원하는 `.json` 파일을 휴대폰에 저장합니다.
2. **Dew English → 문제팩 → 문제 불러오기 → 해당 `.json` 파일 선택**
3. 기존 문제와 단어장은 그대로 유지되며 새 문제만 추가됩니다.

## 기여하기 (PR)
- 기존 팩 파일을 덮어쓰지 말고 `packs/dew-YYYYMMDD-topic.json` 형태로 새 파일을 추가하세요.
- `python3 tools/validate_pack.py` 통과 결과를 PR 설명에 첨부하세요.
- 외부 사실/통계를 참고한 경우 출처 URL과 확인 날짜를 함께 적어 주세요.
