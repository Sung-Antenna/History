# عائلة حبيبة — Manus 프롬프트 작성법 (검증된 템플릿)

19화에서 언어(다리자 발음)와 화자 구분이 가장 잘 나온 방식이다. 새 에피소드는 이 틀을 그대로 쓴다.
예시 전체: `prompts/ep19_spicy.txt` (언어 최우수), `prompts/ep17_kimchi.txt`, `prompts/ep18_spa.txt`.

## 1. 맨 위 두 줄 (항상)
```
NEW TASK: create a brand-new VIDEO from scratch (moving pictures AND sound together, with lip-synced voices), as one single MP4 file. This is NOT an audio-only task and NOT an edit of a previous video.

Generate exactly ONE video from the prompt below. Do not write a script, do not research, do not review, do not create extra files. Follow the shot list EXACTLY, second by second.
```
- Manus는 항상 **새 작업**에서. 이전 대화(특히 음성 수정 요청한 대화)에서 보내면 오디오만 만든다.

## 2. 참조 이미지
- 한 장만 첨부 가능 → 필요한 인물만 담긴 그림/보드를 쓴다. 쓰지 않을 인물·로봇·배경은 "IGNORE"로 명시.
- 이전 화에서 이어지면 이전 화 마지막 장면을 보드에 함께 넣는다.
- 가로로 긴 스토리보드는 영상을 눕혀 만들 수 있다 → 세로 배치 또는 "do not rotate".

## 3. 인물 = 옷 색깔
```
HOW TO TELL THE CHARACTERS APART (use the clothes color to identify who speaks):
- RED = HABIBA ...  - PINK = CHAKILITA ...  - GREEN = ZOUITINA ...  - BLUE = KIM ...
```
- 눈 색 필수(킴 AMBER-GOLD, NOT green / 샤킬리타 GREEN). 모두 ADULTS, 같은 키, 아이 아님.
- 말하지 않는 인물은 "NEVER speaks"라고 적는다.
- 엑스트라는 회색/흰색/검은 털, 안경 없음, 말 없음 → 주인공과 헷갈리지 않게.

## 4. 핵심 규칙: 한 장면 한 화자
```
THE MOST IMPORTANT RULE — ONE SPEAKER PER SHOT: every line is spoken in its own CLOSE-UP that shows ONLY the speaker. The wide shots have NO dialogue at all.

SPEAKING ORDER (exactly N lines, nobody else speaks):
1) 0.2-2.9s — CHAKILITA (pink), close-up
...
```
- 대사가 있는 장면 = 말하는 사람 혼자 클로즈업. 여러 명 나오는 넓은 화면 = 대사 없음(반응만).
- 샤킬리타 마지막 대사도 혼자 클로즈업(화면 왼쪽 끝 등으로 다른 인물 가리지 않게).

## 5. 다리자 발음 (19화에서 가장 효과적)
```
HOW TO SPEAK (Moroccan Darija, Casablanca accent): each line is written in Latin letters exactly as it must be pronounced; capital letters show the stressed syllable; ' is the throat sound "ain". Say every line from the FIRST word to the LAST word in this exact order; never reverse the word order. Natural, clear, slightly slow Moroccan family speech; NOT Modern Standard Arabic, NOT Egyptian or other dialects. The English in brackets is only the meaning and must NOT be spoken. No English, no voice-over translation. Keep the music low under the dialogue.
```
- **아랍 문자는 프롬프트에 넣지 않는다**(거꾸로 읽음). 로마자 + [영어 뜻]만.
- **숫자 3/7/9 표기 금지**(숫자로 읽을 위험) → ع 는 ', 강세는 대문자: "'TEE-ni", "'A-fya".
- 헷갈리는 단어는 발음 줄 추가(예: كسكسو = "kus-KU-su", 5화 "카삭스" 사고).
- 한국어 대사는 한글 + [pronounced: ...].

## 6. 장소와 글자
- 장소는 한 곳(많아야 두 곳). 간판·메뉴·현판·깃발·라벨: "NO signs, NO letters, NO numbers, NO logos anywhere".
- 실제 인물/연예인/유명 캐릭터는 그리지 않는다.

## 7. 표정·톤
- 하비바·샤킬리타·주이티나: 따뜻하고 부드러운 표정, 찡그림/분노 금지(사용자 요청). 과장된 반응은 킴 위주.
- 피·폭력·종교의식 장면 금지(6화 이드 편 폐기 사례).

## 8. 편집(이쪽 작업)
- 자막: 표준 아랍어 + 한국어 (다리자 자막 X). 화자 이름표 색은 `remotion/src/theme.ts`.
- 오프닝/엔딩: `remotion/episodes/epN.json` 만들고 `npm run render:ep -- episodes/epN.json`.
- 외전: `labelAr: "حلقة خاصة"`, `labelKo: "외전"`.
- 인물이 바뀌는 구간·엉뚱한 입 움직임은 해당 구간을 정지 화면/클로즈업 크롭으로 교체(9·10·16화).

## 9. 표준 아랍어(푸스하) 회차 (20화부터 선택)
- 다리자 대신 표준 아랍어로 할 때 HOW TO SPEAK 문단을 "Speak clear, natural MODERN STANDARD ARABIC (Fusha) — NOT Moroccan Darija, NOT Egyptian, Levantine or Gulf"로 바꾼다. 나머지 규칙(로마자만, ' = ain, 대문자 강세, 순서 뒤집지 말 것)은 동일. 예시 `prompts/ep20_robot_strike.txt`.
- 로마자에 ḥ ḍ ʿ 같은 특수 부호 대신 ASCII(h, dh, ')를 쓴다.

## 10. 시선 방향 (외전 6에서 배움)
- 인물 위치(화면 왼쪽/오른쪽)와 반응할 때 바라보는 방향을 함께 적는다. 예: "ZOUITINA stands on the RIGHT of the frame. In the reaction close-up, Kim's face and eyes turn to the RIGHT, looking straight at her (not at the camera, not to the left)."
