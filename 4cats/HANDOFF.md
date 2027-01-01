# عائلة حبيبة — 작업 인계서

새 세션(다른 채널)에서 영상 제작을 이어 가기 위한 자료입니다.
**새 세션을 시작하면 이 파일 전체를 첫 메시지로 붙여 넣거나 첨부하세요.**

- 저장 위치: GitHub `Sung-Antenna/History` 저장소, 브랜치 `claude/claude-capabilities-identity-3z56qd`, 폴더 `4cats/`
- 공유 페이지(완성 영상 3편 재생 가능, 비공개): https://claude.ai/artifact/41kJg8qoG4DK7jtVjfVzKu

---

## 1. 새 세션에 줄 첫 메시지 (복사해서 사용)

```
나는 «عائلة حبيبة»라는 15초짜리 세로 숏폼 애니메이션 시리즈를 만들고 있어.
카사블랑카의 모로코 가정에 한국인 사위 Kim이 들어오면서 벌어지는 고양이 가족 코미디야.
아래 인계서에 캐릭터 설정, 프롬프트 공통 블록, 에피소드 대본, 제작 규칙이 다 있어.
이 규칙을 지키면서 다음 에피소드 제작을 도와줘. 영상 생성은 연동된 플러그인으로 직접 시도해 줘.
```

---

## 2. 시리즈 개요

- **제목:** عائلة حبيبة (부제: دار الضحك والمشاكل العجيبة)
- **형식:** 세로 9:16, 15초, 픽사풍 3D 가족 코미디, 매회 장면 4개
- **구조:** Chakilita가 시청자에게 말하며 시작하고 끝냄 (내레이터)
- **웃음 포인트:** 엄마 Habiba는 다리자, 사위 Kim은 한국어만 써서 서로 하나도 못 알아들음. 발명가 Kim의 발명품이 매회 사고를 침.
- **배경:** 카사블랑카의 모로코 전통 가정집 거실 (빨간 소파, 샹들리에, 아치형 창문, 랜턴, 민트티가 놓인 테이블)

---

## 3. 캐릭터 (공식)

공식 이미지: `4cats/official_characters.jpg`, 공식 포스터: `4cats/poster_v1.png`

| 이름 | 역할 | 외모 | 언어 |
|---|---|---|---|
| **Habiba** حبيبة | 엄마, 집안의 대장. 다혈질이지만 다정함 | 통통한 주황 고양이, 검은 웨이브 긴 머리, 검은 둥근 안경, **갈색 눈**, 금색 이마 장식(초록 보석), 빨간 벨벳 카프탄 + 금 자수 + 금 벨트 | 다리자만 |
| **Chakilita** شكيليطة | 큰딸, 내레이터. 느긋하고 시니컬, 늘 민트티 | 밝은 갈색 긴 머리, 둥근 안경, **녹색 눈**, 분홍 시스루 탁시타 + 금 스팽글 | 다리자만 |
| **Zouitina** زويتينة | 막내딸, Kim의 아내. 에너지 넘침, Kim의 1호 팬 | 풍성한 적갈색 곱슬머리, **갈색 눈**, 금 귀걸이, 초록 벨벳 카프탄 + 금 벨트, 금색 바부슈 | 다리자만 |
| **Kim** كيم | 한국인 사위, 발명가. 친절하고 엉뚱한 천재 | **어른** 주황 줄무늬 고양이, 이마 줄무늬, **호박색 눈**, 검은 갓 + 공작 깃털 + 긴 색동 구슬 갓끈, 파란 저고리 + 빨간 고름, 베이지 바지, 흰 버선, 검은 신발 | **한국어만** (다리자 못 알아들음) |
| **로봇** | Kim의 발명품 (이름 미정) | 무릎 높이의 둥근 가사 로봇, 흰 몸체 + 청록 테두리, 검은 얼굴 화면에 빛나는 눈(**파랑=기분 좋음, 빨강=폭주**), 가슴에 젤리주 별, 바퀴 | 말 없음, 삐빅 소리만 |

기타 설정: 자동차 **Krikiba** كريكيبة (웃는 얼굴의 하늘색 컨버터블, 젤리주 문양, 실내 티 테이블, 낙타 혹 모양 이중 아치 앞유리).

---

## 4. 영상 프롬프트 공통 블록 (매회 그대로 사용)

참조 이미지: `4cats/reference/board_living_room_cast.jpg` (왼쪽 거실 + 오른쪽 네 가족이 같은 키로 나란히). 한 장만 올릴 수 있을 때 이것을 쓴다.

```
Generate exactly ONE video from the prompt below. Do not write a script, do not research, do not review, do not create extra files.

The attached image is a REFERENCE BOARD. It is NOT a scene and must NEVER appear in the video:
- LEFT half = the setting: this exact Moroccan living room at night (red sofas, chandelier, arched window, lanterns, coffee table with mint tea).
- RIGHT half = the four characters standing side by side, showing their correct SIZES. From left to right: CHAKILITA (pink takchita), HABIBA (red kaftan), ZOUITINA (green kaftan), KIM (Korean gat hat and blue hanbok). Match faces, outfits and sizes exactly.
- IGNORE the small robot and the outdoor background in the right half unless the robot is in this episode.
- The ENTIRE video, including the last shot, takes place INDOORS in the living room. No sunset, no river, no outdoor scenes, no jumping group shot.

ALL FOUR CHARACTERS ARE ADULTS of about the SAME HEIGHT. Zouitina is an adult married woman, NOT a child. Kim is an adult man, slightly taller than the women, NOT a child or a kitten.

Vertical 9:16, exactly 15 seconds. Pixar-style 3D animated family comedy, fast comedic timing, expressive faces, accurate lip-sync. No subtitles, captions, titles, logos, watermarks or on-screen text.

CHARACTERS (identical in every shot, no one else):
- CHAKILITA (narrator, eldest daughter): long light-brown hair, GREEN eyes, round glasses, pink sequined takchita. Wise and sarcastic.
- HABIBA (the mother, head of the house): long wavy black hair, BROWN eyes, black round glasses, gold forehead jewelry, deep-red velvet kaftan with gold embroidery. Dramatic, short-tempered, loving.
- ZOUITINA (youngest daughter, Kim's wife, adult): big curly auburn hair, BROWN eyes, gold earrings, emerald-green kaftan with gold belt. Energetic, tries to keep the peace.
- KIM (Zouitina's Korean husband, inventor, adult): male orange tabby cat with a mature face, tabby stripes on forehead, AMBER-GOLD eyes, black Korean gat hat with a peacock feather and a long colorful bead gat strap, bright blue hanbok jacket with a red ribbon, beige baggy trousers, white socks, black shoes. NO pearl necklace. Friendly, polite, eccentric genius.
- THE ROBOT (only if in this episode): small, round, cute household robot on wheels, about knee-high, glossy white body with teal trim, black face screen with two glowing eyes (BLUE = happy, RED = out of control), a Moroccan zellige star on its chest, two short arms.

LANGUAGE RULES: Chakilita, Habiba and Zouitina speak Moroccan Darija only. Kim speaks Korean only and does not understand Darija. Never make Kim speak Darija, Arabic or English. Do not translate Kim's lines. The robot only beeps. No extra dialogue.
```

공통 블록 뒤에 `SCENE 1 (0-4s)` ~ `SCENE 4 (12-15s)`를 붙인다.

---

## 5. 에피소드 현황

### ✅ 1화 "The Day Kim Arrived" (완성, 16초)
차 마시던 Habiba와 Chakilita 앞에 Zouitina가 Kim을 데려옴 → Kim이 갓을 벗고 «안녕하세요, 어머님! 만나서 반갑습니다!» → Habiba 찻잔이 넘침 → Chakilita «ومن تما… بدات الحكاية!» → Habiba 충격 정지.
편집: 원본 0~4.75초 + 새 Kim으로 다시 만든 10초 + 원본 마지막 Habiba 정지 1초.
대사 (자막용): Chakilita «واحد النهار، كنا جالسين أنا وماما حبيبة هانيين، كنشربو أتاي…» → Zouitina «ماما، شوفي شكون جبت ليك!» → Kim «안녕하세요, 어머님! 만나서 반갑습니다!» → Chakilita (보이스오버) «ومن تما… بدات الحكاية!»

### 🟡 2화 «العريس الكوري فدار حبيبة» (프롬프트 준비 완료, 미제작)
```
SCENE 1 (0-4s): Close-up of Chakilita on the sofa, tea glass in paw, looking straight at the camera.
CHAKILITA (Moroccan Darija): «أنا شكيليطة… واليوم ماما حبيبة غادي تعرف شنو معنى العريس الكوري!»

SCENE 2 (4-8s): Zouitina proudly hugs Kim's arm in front of Habiba.
ZOUITINA (Moroccan Darija): «ماما، هادا راجلي كيم!»
Kim takes off his gat and bows deeply.
KIM (Korean only): «장모님, 잘 부탁드립니다!»
Habiba's glasses slowly slide down her nose; the tea glass trembles in her paw.

SCENE 3 (8-12s): Kim proudly presses a remote. The little robot rolls in carrying a tray with a Moroccan teapot, a gift for Habiba. Its eyes suddenly turn RED. It spins wildly around the room: cushions fly, mint tea splashes everywhere.
HABIBA (Moroccan Darija, jumping up): «واش جبتي ليا صهر ولا مصيبة؟!»

SCENE 4 (12-15s): Chakilita sits with a cushion on her head, deadpan, looking at the camera.
CHAKILITA (Moroccan Darija, sarcastic): «وباقي غير البداية… الله يستر!»
Final second: the robot stops right in front of Habiba, its eyes turn BLUE, and it politely offers her one single glass of tea. Close-up of Habiba's speechless, shocked face. Freeze-frame.
```
대사가 넘치면 SCENE 1을 «أنا شكيليطة… واليوم ماما غادي تعرف العريس الكوري!»로 줄인다.

### ✅ 3화 "The House Rules" (완성, 16초)
```
SCENE 1 (0-4s, no longer than 4 seconds): Chakilita stands in the living room, looking straight at the camera with a knowing, sarcastic smile.
CHAKILITA (Moroccan Darija): «من نهار دخل كيم لدارنا، ماما بغات تعلّمو القوانين… والمشكل؟ ما فاهم والو!»
Quick comedic whip-pan transition.

SCENE 2 (4-9s): Habiba stands face to face with Kim, at eye level, pointing her finger dramatically.
HABIBA (Moroccan Darija): «القانون الأول: ممنوع الاختراعات فالدار!»
Kim, who understands nothing, nods enthusiastically with a big confident smile.
KIM (Korean only): «네! 알겠습니다!»

SCENE 3 (9-12s): Behind Kim's back, a small brass Moroccan teapot with tiny spinning propellers on top suddenly switches on: it beeps, flashes colorful lights and flies around wildly, splashing mint tea everywhere. Habiba slowly turns toward it, shocked.
HABIBA (Moroccan Darija, shouting): «آش قلت ليك أنا دابا؟!»
KIM (Korean only, completely confused): «무슨 일이에요?»

SCENE 4 (12-15s): In the same living room, Chakilita looks at the camera while chaos continues behind her: Habiba chases the flying teapot, adult Zouitina waves her arms trying to calm everyone, Kim watches proudly.
CHAKILITA (Moroccan Darija, sarcastic): «ماما بالدارجة، كيم بالكورية… وأنا خاصني مترجم ولا طبيب!»
LAST SHOT (inside the living room): freeze-frame of Habiba diving through the air to catch the flying teapot, with a playful comedic music sting.
```
편집: 마지막 장면 1초 정지 + 살짝 확대 + 효과음.

### ⏸ 보류
- 90초 트레일러 (`4cats_trailer_script.md`, Kim이 영어로 말하는 구버전 → 한국어로 고쳐야 함)

---

## 6. 제작 규칙 (실패하면서 알게 된 것)

**표기·내용**
- Zouitina의 아랍어 표기는 «زويتينة»(ت)로 통일한다 («زويطينة» 아님).
- **6화 첫 생성에서 아랍어 대사를 단어 순서를 거꾸로 읽음** → 다리자 대사는 아랍 문자 대신 발음대로 쓴 라틴 문자(+영어 뜻은 괄호, 읽지 말 것)로 적는다. `prompts/ep6_travel_korea_v2.txt` 참고.
- 모로코 시청자에게 민감할 수 있는 표현(이민·대탈출 «هجرة» 등)은 피한다. 6화 첫 대사는 한때 «رحيل»(이사)로 바꿨으나, 최종적으로 사용자가 «هجرة جماعية»를 그대로 쓰기로 결정함.

**참조 이미지**
- 공식 점프 사진(`official_characters.jpg`)을 영상 참조로 쓰면 **Kim과 Zouitina가 어린이 크기**로 나오고, **마지막 장면에 그 사진이 그대로** 나왔음 → 영상에는 `reference/board_living_room_cast.jpg`를 쓴다.
- 참조 이미지 첨부가 한 장뿐이면, 장면 사진과 캐릭터 사진을 **한 장으로 합쳐** 올리고 프롬프트에 "LEFT = setting, RIGHT = characters"로 설명한다. 합친 이미지에 글자 라벨은 넣지 않는다 (영상에 글자가 그려짐).
- 이어 붙일 영상은 이전 영상의 마지막 프레임(예: `reference/front_door.jpg`)을 첫 장면으로 쓰게 하면 이음새가 자연스럽다.

**프롬프트**
- 맨 앞에 "Generate exactly ONE video… do not write a script…"를 넣어 크레딧을 아낀다. Manus는 Lite 모델로 먼저 시도.
- 대사는 15초에 5줄 안팎. 장면마다 초를 못 박는다 (안 그러면 첫 장면이 8초까지 늘어남).
- 엔딩은 막연하게 "funny freeze-frame"이라고 하지 말고 **구체적인 장면**으로 적는다.
- 눈 색을 캐릭터마다 명시한다 (안 그러면 장면마다 바뀜).
- Kim에게 "NO pearl necklace"를 적는다 (갓끈 구슬이 진주 목걸이로 변했던 적 있음).

**글자**
- 아랍어 제목·자막은 AI가 철자를 틀린다 (실제로 «عائلة حبيبة»가 «عالة حبيدة»로 나왔음). **영상에 글자를 그리게 하지 말고 편집할 때 얹는다.**
- 다리자 문법 주의: 여자에게 말할 때 동사 끝에 ي (예: جبت → **جبتي**).
- 다리자 대사는 모로코 가족에게 최종 확인을 받는다.

**목소리**
- AI가 다리자 발음을 부자연스럽게 낼 때가 많다. 가장 좋은 방법은 목소리 없이 만들고 가족이 직접 녹음하는 것.

---

## 7. 편집 레시피 (ffmpeg)

영상 생성 결과물을 다듬을 때 쓴 명령이다. 새 세션의 도구가 ffmpeg를 쓸 수 있으면 그대로 활용.

**두 영상 이어 붙이기** (A의 0~4.75초 + B 전체, 이음새 소리 페이드)
```
ffmpeg -i A.mp4 -i B.mp4 -filter_complex "[0:v]trim=0:4.75,setpts=PTS-STARTPTS,setsar=1[v0];[0:a]atrim=0:4.75,asetpts=PTS-STARTPTS,afade=t=out:st=4.70:d=0.05[a0];[1:v]setsar=1[v1];[1:a]afade=t=in:d=0.05[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 17 -c:a aac -ar 44100 out.mp4
```

**엔딩 1초 늘리기** (마지막 프레임 정지 + 살짝 확대, 효과음 sting.wav)
```
ffmpeg -sseof -0.3 -i in.mp4 -update 1 last.png
ffmpeg -loop 1 -i last.png -i sting.wav -filter_complex "[0:v]scale=3072:5376,zoompan=z='1+0.12*on/23':x='1536-(1536/zoom)':y='2360-(2360/zoom)':d=24:s=768x1344:fps=24,format=yuv420p[v]" -map "[v]" -map 1:a -t 1 -c:v libx264 -c:a aac -ar 44100 freeze.mp4
(이후 in.mp4 + freeze.mp4를 concat)
```

**장면 전환 지점 찾기**
```
ffmpeg -i in.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
```

---

## 8. 파일 목록 (`4cats/`)

| 파일 | 내용 |
|---|---|
| `official_characters.jpg` | 공식 캐릭터 (네 명 점프, 이미지 생성용 참조) |
| `poster_v1.png` | 공식 포스터 v1 |
| `reference/board_living_room_cast.jpg` | **영상 생성용 참조 이미지** (거실 + 같은 키로 선 네 가족) |
| `reference/board_living_room_official.jpg` | 거실 + 공식 점프 사진 (영상용으로는 비추천) |
| `reference/living_room.jpg` | 거실 장면 |
| `reference/front_door.jpg` | 현관문 장면 (1화 4.8초 지점) |
| `reference/cast_lineup.png` | 포스터 속 네 가족 + 로봇 나란히 |
| `../4cats_series_notes.md` | 시리즈 메모 |
| `../4cats_trailer_script.md` | 90초 트레일러 대본 (보류) |

---

## 9. 오프닝·자막·엔딩 템플릿 (Remotion)

`4cats/remotion/` — Manus 영상에 2초 오프닝 카드, 화자별 이중 자막(다리자↔한국어), 3초 엔딩 카드를 입혀 1080×1920 MP4로 내보낸다.
사용법은 `4cats/remotion/README.md`. 3화 적용 예시 데이터는 `4cats/remotion/episodes/ep3.json`.

### ✅ 4화 «الحمّام» / "함맘" (완성, 16.6초)
Chakilita «كيم قرر يجرب الحمّام المغربي… وما كانش عارف شنو كيتسناه!» → 때밀이 «وجد راسك آ خويا!» → Kim «아이고! 너무 아파요! 살살 해주세요!» → Kim (젤라바) «다시는 목욕탕에 안 올 거예요!» → Chakilita «بغا يتعرف على الثقافة المغربية… تعرّف على الكيس الأول!»
새 캐릭터: 함맘 때밀이(الكسّال, 짙은 갈색 덩치 큰 고양이, 케사 장갑). 자막 데이터 `4cats/remotion/episodes/ep4.json`.

### ✅ 5화 «كيم والكسكس المغربي» / "킴과 모로코 쿠스쿠스" (완성, 15.1초)
프롬프트 `4cats/prompts/ep5_couscous.txt`, 참조 보드 `reference/board_couscous_cast.jpg`, 자막 `remotion/episodes/ep5.json`.
수정: 첫 영상에서 Chakilita가 «الكسكس»를 "카삭스"(찜통 كسكاس처럼)로 읽음 → 대사를 «الكسكسو»로 바꾸고 발음 "kus-KU-su"를 적은 7초 재촬영(`prompts/ep5_fix_shots.txt`)으로 0~3.08초와 11.21초~끝을 교체. 재촬영본의 첫 대사 마지막 단어가 장면 전환(3.08초) 뒤 3.65초까지 이어져서, 첫 장면 마지막 프레임을 0.6초 정지(살짝 확대)해 대사를 끝까지 넣고 엔딩 장면은 재촬영본 3.70초부터 사용. 최종 본편 15.4초.
**교훈: 이어 붙이기 전에 장면 전환 지점이 아니라 대사가 끝나는 지점을 소리로 확인한다.**
**교훈: 다리자 단어는 프롬프트에 발음을 영어로 함께 적는다.**
결과: 프롬프트에서 "로봇 무시"라고 했는데도 로봇이 나와 쿠스쿠스를 뿜는 기계 역할을 함 (참조 보드에 로봇이 있으면 등장할 수 있음).

### 🟡 6화 «كيم وامتحان الدارجة» / Habiba Tests Kim in Darija (프롬프트 준비, 미제작)
이드(희생제) 6화는 피 관련 내용이라 폐기하고 교체함. 프롬프트 `4cats/prompts/ep6_darija_exam.txt`.
- **표정 지침 (사용자 요청):** Habiba와 Chakilita가 너무 자주 얼굴을 찡그림 → 6화부터 더 평화롭고 부드러운 표정으로. 프롬프트에 예: "Habiba and Chakilita keep warm, gentle, relaxed faces; no scowling, no gritted teeth, no furrowed brows. Their comedy comes from calm, amused or politely surprised reactions." 
- 5화 엔딩에는 6화 예고를 넣지 않았다 (사용자 요청).

---

## 10. 한국 가족 (새 캐릭터, Kim의 가족)

ChatGPT로 실제 가족 사진을 바탕으로 만든 캐릭터. 이름은 일단 호칭으로 부른다. 실제 사진은 개인 사진이라 저장소에 올리지 않음.
이미지: `4cats/characters/korean_family/` (eomeoni.png, nuna.png, keunhyeong_hyeongsu.jpg), 한 장 보드: `4cats/reference/korean_family_lineup.jpg`
(보드는 이미지 높이만 맞춘 것이라 실제 키 비율과 다를 수 있음 → 프롬프트에 키를 글로 적을 것)

| 호칭 | 관계 | 외모 | 한복 |
|---|---|---|---|
| 어머니 | Kim의 어머니 | 나이 든 주황 줄무늬 고양이, 입가·볼에 은빛 털, 짙은 갈색 눈, 은빛 섞인 머리를 쪽머리로, 파란 꽃 장식 은비녀, 진주 장식 하늘색 꽃무늬 스카프. 다른 여성보다 약간 작고 통통함 | 청보라 저고리 + 남색 치마(밑단 기하학 무늬), 남색 꽃신 |
| 누나 | Kim의 누나 | 주황 줄무늬 고양이, 짙은 갈색 눈, 옆으로 넘긴 앞머리의 검은 웨이브 반묶음 머리, 금·보라 꽃 머리핀, 보라 아이섀도·마젠타 입술, 보라 꽃 크리스탈 귀걸이 | 자홍 시스루 저고리(연꽃·하늘색 꽃 자수) + 보라 고름 + 짙은 보라 치마, 분홍 꽃신 |
| 큰형 | Kim의 큰형 | 주황 줄무늬 고양이, 짙은 갈색 눈, 관자놀이가 흰 짧은 머리, 둥근 금속테 안경, 차분한 미소. 모자 없음 | 자줏빛 꽃무늬 저고리 + 남색 조끼 + 발목 묶은 회색 바지, 검은 신 |
| 큰 형수님 | 큰형의 아내 | 주황 고양이, 갈색 눈, 옆으로 넘긴 앞머리의 갈색 생머리 단발, 밝은 미소 | 겨자색 꽃무늬 저고리 + 갈색 고름 + 초콜릿색 꽃무늬 치마, 갈색 꽃신 |

Manus 프롬프트용 영어 묘사:
- MOTHER (Kim's mother, Korean grandmother): elderly female orange tabby cat, silver-white fur on muzzle and cheeks, DARK-BROWN eyes, dark hair with silver strands in a low chignon bun with a silver binyeo hairpin (blue flower end), pale-blue floral silk scarf with pearl edge, periwinkle-blue jeogori, navy chima with a light-blue geometric hem. Slightly shorter and rounder than the other women.
- NUNA (Kim's older sister): adult female orange tabby cat, DARK-BROWN eyes, glossy black half-up curly hair with side-swept bangs and a gold-and-purple flower hairpin, lilac eyeshadow, magenta lips, purple crystal flower drop earrings, sheer fuchsia jeogori with floral embroidery, deep-purple goreum, deep-violet chima, pink kkotsin.
- ELDEST BROTHER (Kim's eldest brother): adult male orange tabby cat, DARK-BROWN eyes, short dark hair gray at the temples, thin round metal-framed glasses, wine-red floral jeogori, dark navy jokki vest, charcoal-gray baji tied at the ankles, black shoes. No hat.
- SISTER-IN-LAW (eldest brother's wife): adult female orange cat, BROWN eyes, straight chin-length brown bob with side-swept bangs, mustard-gold floral jeogori, chocolate-brown goreum, chocolate-brown floral chima, brown kkotsin.

만든 방법: 실제 사진(왼쪽) + 기존 캐릭터 보드(오른쪽)를 한 장으로 합쳐 ChatGPT에 첨부. 수정이 필요하면 "Keep the character exactly the same… Only change …"로 부분 수정 요청.

### ✅ 6화 «عائلة حبيبة تستعد للسفر» / 하비바 가족, 한국 갈 준비 (완성, 15.1초)
최종 영상은 새 Manus 작업에서 `prompts/ep6_travel_korea_v3_new_task.txt`로 생성. 자막 `remotion/episodes/ep6.json`. 엔딩 예고 없음.
교훈: 음성 수정 요청을 하던 Manus 대화에서 영상 프롬프트를 보내면 오디오만 만든다 → 영상은 항상 새 작업에서 생성.
프롬프트 `4cats/prompts/ep6_travel_korea.txt`. 다음 화에서 한국 가족(10장)과 만나는 이야기로 이어짐. (이전 6화 후보: 이드 편은 폐기, 다리자 시험 편은 보류)

6화 최종 대사 (Manus 음성만 재생성해 교체 예정):
1) 샤킬리타 0.1~2.9초: «كيم قال رحلة عائلية… ماما حبيبة فهماتها هجرة جماعية!»
2) 킴 약 3.8~5.4초: «어머님! 이걸 다 가져가실 거예요?» (기존 유지)
3) 하비바 5.5~7.4초: «واش نمشي لكوريا ونبقى بلا أتاي؟»
4) 하비바 8.3~10.5초: «آش هاد السفر اللي بدا لينا بالمصايب؟!»
5) 샤킬리타 11.2~15.0초: «باقي ما وصلنا لكوريا… وماما حبيبة خاصها طيارة بوحدها لحوايجنا!»

### ✅ 7화 «مرحبا بكم في كوريا الجنوبية» / 한국에 오신 걸 환영해요 (완성, 15.1초)
프롬프트 `prompts/ep7_welcome_korea.txt`, 참조 보드 `reference/board_two_families.jpg`(하비바 가족 + 한국 가족), 자막 `remotion/episodes/ep7.json`.
자막 화자 추가: `kimMother`(أم كيم / 어머니), `koreanFamily`(عائلة كيم / 킴의 가족). WhatsApp 화질(576×1008)로 작업함.

### ✅ 8화 «زويتينة نجمة الكيبوب» / 주이티나, K팝 스타가 되다 (완성)
프롬프트 `prompts/ep8_kpop_star.txt`, 참조 보드 `reference/board_family_nuna.jpg`.
두 버전: `remotion/episodes/ep8.json`(원본 15.1초, 샤킬리타 마지막 대사 포함) / `ep8_short.json`(10.2초에서 끊고 주이티나 포즈 1초 정지, 샤킬리타 마지막 대사 없음. 샤킬리타 대사가 장면 전환 전 10.3초부터 시작해서 11.6초 컷으로는 일부가 남았음). 짧은 버전 영상은 public/episodes/ep8_short.mp4 (ffmpeg로 생성).

### ✅ 9화 «حبيبة ولات مشهورة فكوريا!» / 하비바, 한국에서 스타가 되다 (완성)
프롬프트 `prompts/ep9_habiba_famous.txt`, 참조 `reference/cast_lineup.png`, 자막 `remotion/episodes/ep9.json` (화자 `photographer` 추가).
수정: 원본 1.7~2.9초에 카메라가 다가가며 하비바가 샤킬리타로 변신(얼굴·옷이 바뀜) → 1.6초 화면을 멈추고 샤킬리타 쪽으로 천천히 다가가는 화면(1.33초)으로 교체, 소리는 원본 유지. 원본은 public/episodes/ep9_original.mp4.
교훈: AI는 카메라가 한 인물에게 다가가는 장면에서 인물이 바뀌기 쉽다 → 프롬프트에 "같은 인물이 끝까지 그대로"를 적고, 클로즈업 대상의 위치를 분명히 정한다.

### ✅ 10화 «كيم اختفى فالسوق الكوري!» / 킴이 한국 시장에서 사라졌다! (완성, 다음 화로 이어지는 결말)
자막 `remotion/episodes/ep10.json`, 원본 `public/episodes/ep10_original.mp4` (WhatsApp 화질 576×1008).
수정 두 곳 (소리는 원본 유지):
- 11.65~11.9초 주이티나가 샤킬리타로 변신 → 11.625초 화면 0.29초 정지 후 11.917초(샤킬리타)로 바로 넘어감.
- 12.5~13.4초 골목의 수수께끼 고양이 얼굴(=킴)이 정면으로 보임 → 대본의 "얼굴을 보여주지 말 것"에 맞게 이 구간을 빼고, 뒷모습 구간(13.42~14.42초)을 0.5배 슬로모션으로 채움.
엔딩 예고: «الحلقة الجاية: فين مشى كيم؟» / "다음 화: 킴은 어디로 갔을까?"

### ✅ 11화 «فين مشاو بكيم؟!» / 킴을 어디로 데려간 걸까?! (완성, 다음 화로 이어지는 결말)
자막 `remotion/episodes/ep11.json`. 시장 깃발에 엉터리 한글이 나왔지만 사용자 요청으로 흐림 처리 없이 원본 그대로 사용.
다음부터 시장·거리 장면 프롬프트에는 "blank flags and banners, no letters"를 넣을 것.

### ✅ 12화 «العصابة الغامضة» / 수수께끼의 조직 (완성, 다음 화로 이어지는 결말)
자막 `remotion/episodes/ep12.json`. 대본에 제목이 없어 임시 제목. 영상은 수정 없이 사용(WhatsApp 화질).

### ✅ 13화 «كيم هو الزعيم!» / 킴이 보스였다! (완성)
원본 9.17~10.75초에 Kim의 대사 «네! 제가 보스예요!»를 Habiba가 말함 → 임시: 이 구간 화면을 Kim 클로즈업(원본 4.9~6.48초)으로 바꾸고 목소리를 낮춰 남자 목소리처럼 처리(입 모양은 안 맞음). 정식 수정은 Manus에 Kim 클로즈업 2초 클립을 요청해 교체 예정. 자막 화자 `gang` 추가.
최종: Manus가 만든 Kim 2초 클립(`public/episodes/ep13_kimclip.mp4`)은 목소리가 이상해서 화면만 사용(1.26배속으로 1.58초에 맞춤), 소리는 임시본의 낮춘 목소리 그대로 유지. 임시본은 `ep13_provisional.mp4`.
최종 결정(사용자): 영상 수정 없이 원본(`ep13_original.mp4`) 그대로 연재. «네! 제가 보스예요!»는 화면대로 하비바 이름표로 자막 처리.

### ✅ 14화 «كيم والمخرج الكوري!» / 킴과 한국 영화감독! (완성)
첫 생성은 캐릭터가 엉망(하비바 왕관·새 옷, 샤킬리타·주이티나 없음, 사람 스태프) → `prompts/ep14_director.txt` + `reference/board_ep14.jpg`(13화 마지막 장면 + 공식 캐릭터)로 재생성해 해결. 자막 화자 `director` 추가. 남은 흠: 5~9초 카메라 스태프가 사람처럼 보임.
교훈: "이전 화에서 이어짐"은 AI가 모름 → 이전 화 마지막 장면을 참조 보드에 함께 넣는다.

### ✅ 15화 «العائلة دخلات فوتوبوث كوري!» / 가족, 한국 네컷 사진관에 가다! (완성)
첫 생성 실패(킴 가려짐, 사진 띠 엉망, 마지막 장면 없음) → `prompts/ep15_photobooth_v2.txt`(초 단위 촬영표, 한 줄 좌석 배치, 고정 카메라)로 재생성해 해결. 자막 `remotion/episodes/ep15.json`.
남은 흠: 부스 안 벽에 엉터리 글자("KII IGS"), 마지막 장면 쇼핑몰 간판 글자.
교훈: 여러 명이 좁은 공간에 나오면 좌석 순서와 "아무도 가리지 말 것"을 명시하고, 초 단위 촬영표로 쓰면 결과가 크게 좋아진다.
15화 추가: 플래시 직후 화면 4장(5.6/6.25/6.85/8.3초)으로 네 컷 사진 띠(`reference/ep15_photo_strip.png`)를 만들어 11.05초에 2초짜리 "사진 띠 등장" 장면으로 끼워 넣음(인쇄 효과음+차임). 영상 `public/episodes/ep15_strip.mp4`, 이후 자막 +2초.

### ✅ 16화 «حبيبة مشات تقرا الطالع فكوريا!» / 하비바, 한국에서 점을 보다! (완성)
프롬프트 `prompts/ep16_fortune_v2.txt`(색깔로 화자 구분 + 말하는 순서표 + 입 모양 규칙). 자막 `remotion/episodes/ep16.json`, 화자 `fortuneTeller` 추가.
수정: 점쟁이 대사 때 킴도 입을 움직임(8.3~11.4초) → 8.25~11.5초를 점쟁이 클로즈업(crop 330x587 @246,421)으로 바꿔 킴 입이 안 보이게 함. 원본 `ep16_original.mp4`.
엔딩 예고: «الحلقة الجاية: الاختراع الجديد ديال كيم!» / "다음 화: 킴의 새 발명품!"
16화 재생성(v3 프롬프트, 대사마다 혼자 나오는 클로즈업)으로 화자 문제 해결. 원본 `ep16_v3_original.mp4`. 남은 문제: 점쟁이 두 번째 대사(9.58~11.84초)가 남자 목소리 → 음높이 1.34배로 올려 할머니 목소리처럼 변조.
16화 최종: 점쟁이 두 대사를 사용자가 직접 녹음한 목소리로 교체(`ep16_voice_line1.mp4`, `ep16_voice_line2.mp4`, 휴대폰 동영상으로 녹음해 소리만 사용). 원래 소리는 2.7~7.1초, 9.5~12.9초 구간을 10%로 줄이고 녹음을 얹음(1.07배/1.05배 속도, 잡음 제거, 음량 맞춤). 녹음이 원래 대사보다 길어 바로 뒤 반응 장면까지 이어짐.
팁: 녹음 파일 전송이 안 되면 휴대폰 카메라로 동영상을 찍으며 말해서 보내면 됨.
16화 최종 결정(사용자): 목소리 수정 없이 `ep16_v3_original.mp4` 원본 그대로 사용.

### ✅ 외전 1 «قبل الزواج وبعده» / 결혼 전, 결혼 후 (완성, 5.2초 판토마임)
프롬프트 `prompts/gaijeon1_pantomime.txt`, 참조 `reference/kim_zouitina_amber.png`(눈을 호박색으로 보정). 자막 `remotion/episodes/gaijeon1.json`.
이번부터 자막은 표준 아랍어 + 한국어(모로코 다리자 제외, 사용자 결정). 오프닝 배지는 `labelAr`/`labelKo`로 «حلقة خاصة» / "외전" 표시.

### ✅ 17화 «حبيبة والكيمتشي الكوري!» / 하비바와 한국 김치! (완성)
프롬프트 `prompts/ep17_kimchi.txt`, 보드 `reference/board_ep17.jpg`, 자막 `remotion/episodes/ep17.json`(표준 아랍어+한국어). 마지막 샤킬리타 장면은 입이 거의 움직이지 않지만 사용자 결정으로 그대로 사용.

### ✅ 외전 2 «الإصبع؟» / 손가락질? (완성, 10초)
프롬프트 `prompts/gaijeon2_finger_part1.txt`(+part2). Manus가 1편 프롬프트로 10초 전체를 한 번에 만들어 줘서 2편 생성은 생략. 자막 `remotion/episodes/gaijeon2.json`(표준 아랍어+한국어, 대사가 아닌 상황 자막 포함).

### ✅ 18화 «حبيبة والسبا الكوري!» / 하비바와 한국 찜질방! (완성)
프롬프트 `prompts/ep18_spa.txt`, 참조 `reference/ep18_trio.png`, 자막 `remotion/episodes/ep18.json`(표준 아랍어+한국어), 화자 `brother`(أخو كيم / 큰형) 추가. 남은 흠: 0~2초 안내 데스크 위 현판에 엉터리 한자.

### ✅ 외전 3 «صورة لطيفة واحدة فقط!» / 귀여운 사진 딱 한 장만! (완성, 10초)
프롬프트 `prompts/gaijeon3_selfie.txt`, 스토리보드 `reference/gaijeon3_selfie_storyboard.png`(5컷, 4번째 컷은 1번째 컷의 웃는 주이티나를 합성). Manus가 가로 스토리보드를 보고 영상을 90도 눕혀서 만듦 → 바로 세우고(transpose=2) 세로 화면 가운데에 놓고 위아래는 흐린 배경으로 채움(`public/episodes/gaijeon3.mp4`, 원본 `gaijeon3_original.mp4`). 밈 자막은 위쪽 여백에.
교훈: 가로로 긴 스토리보드를 첨부하면 Manus가 영상을 눕혀 만들 수 있음 → 프롬프트에 "the video must be upright, do not rotate"를 넣거나 스토리보드를 세로로 배치.

### ✅ 19화 «حبيبة تحدّات الفلفلة الكورية!» / 하비바, 한국 매운맛에 도전하다! (완성)
프롬프트 `prompts/ep19_spicy.txt` — **다리자 발음이 가장 잘 나온 회차**. 이 방식을 `4cats/PROMPT_GUIDE.md`에 템플릿으로 정리함(앞으로 모든 프롬프트는 이 가이드를 따른다).
남은 흠: 6~11초 시장 간판에 엉터리 한글.

### ✅ 외전 4 «صوت السكّين» / 칼질 소리 (완성, 12.3초)
프롬프트 `prompts/gaijeon4_kitchen.txt`, 참조 `reference/gaijeon4_kitchen.png`, 편집 `remotion/episodes/gaijeon4.json`(위쪽 밈 자막만).

### ✅ 외전 6 «إلهة أحلامي» / 꿈속의 여신 (완성, 10초)
프롬프트 `prompts/gaijeon6_goddess_v2.txt`(한 번에 이어지는 촬영 + 더블테이크), 참조 `reference/gaijeon6_namsan_storyboard.png`, 편집 `remotion/episodes/gaijeon6.json`. 첫 버전(컷 나눔)은 `gaijeon6_v1.mp4`.
남은 흠: 대박 반응 클로즈업에서 킴이 주이티나 반대쪽을 봄.
교훈(사용자): 반응 장면은 시선 방향까지 정한다. 예: "Kim looks to the RIGHT side of the frame, straight at Zouitina, who stands on the right".

### ✅ 20화 «حبيبة دخلات مسابقة الطبخ الكوري!» / 하비바, 한국 요리 대회에 나가다! (완성)
프롬프트 `prompts/ep20_cooking_contest.txt`(로봇 파업 편 `ep20_robot_strike.txt`는 보류), 자막 `remotion/episodes/ep20.json`. 영상에서 킴이 심사위원 자리에 앉아 시식함(프롬프트와 다르지만 웃겨서 그대로). 샤킬리타 마지막 대사는 11초부터 심사 장면 위로 이어짐.

### ✅ 외전 8 «رامين نهر هان» / 한강 라면 (완성, 12.3초)
프롬프트 `prompts/gaijeon8_hangang_ramyeon.txt`(상공 뷰 시작, 로봇 배달, 대사 2마디), 편집 `remotion/episodes/gaijeon8.json`.

### ✅ 21화 «حبيبة جربات الكاريوكي الكوري!» / 하비바, 한국 노래방에 가다! (완성)
프롬프트 `prompts/ep21_karaoke.txt`, 자막 `remotion/episodes/ep21.json`. 샤킬리타 첫 대사는 클로즈업(0~2초) 뒤 넓은 화면 위로 4초까지 이어짐.

### 외전 9 — 어설픈 왕 (الملك المبتدئ) ✅
- 프롬프트: `prompts/gaijeon9_king.txt`, 레퍼런스 `reference/board_gaijeon9_king.jpg` (근정전 + 킴·주이티나)
- Manus 원본 10.1s 그대로 사용 (편집 없음): 0–3s 왕 포즈 → 3–5s 익선관이 눈 가림(클로즈업) → 5–7s 주이티나가 모자 바로잡아 줌 → 7.5s~ 다시 근엄한 포즈, 로봇 인사
- 자막: 밈 캡션 1줄 «عندما يحاول زوجي أن يكون ملكًا…» / "남편이 왕 흉내를 낼 때…". 클로즈업에서 모자가 화면 상단을 채워서 상단(1500) 대신 하단(bottom 250)에 배치
- 설정 `remotion/episodes/gaijeon9.json`, 결과 `remotion/out/gaijeon9_final.mp4`

### 외전 10 — 감천마을 셀카 (سيلفي في قرية الألوان) ✅
- 프롬프트 `prompts/gaijeon10_gamcheon_selfie.txt`, 레퍼런스 `reference/board_gaijeon10_gamcheon.jpg` (감천마을 사진 + 킴·주이티나·로봇)
- Manus 원본 12.25s 그대로 사용: 드론샷 → 끊김 없이 골목 벽화 앞으로 하강 → 각자 셀카 → 주이티나 뿌루퉁 → 로봇이 킴 소매 끌기 → 볼 부비 커플 셀카
- 밈 캡션 «عندما ينسى زوجي أنّني معه في الصورة…» / "남편이 셀카에서 나를 까먹었을 때…" 하단(bottom 250), 0.1–10.2s만 표시 (마지막 클로즈업의 로봇 얼굴을 가리지 않게)
- 설정 `remotion/episodes/gaijeon10.json`, 결과 `remotion/out/gaijeon10_final.mp4`
- (수정) 0–7.6s 원본 효과음(띠띠띠)을 잔잔한 피아노+패드 배경음악으로 교체 → 음악은 6s부터 1.8s 페이드아웃, 7.6–8.0s 원본 소리로 페이드인(로봇 등장 삐빅부터 원본). 음악은 `tools_calm_music.py`로 합성 (F장조 Fmaj7–Am7–Dm7–B♭maj7–C, 72bpm, 9초): `python3 tools_calm_music.py out.wav`

### ✅ 22화 «آخر عشاء مع عائلة كيم» / 킴 가족과의 마지막 만찬 (완성, 15.1초)
프롬프트 `prompts/ep22_farewell_dinner.txt`(레퍼런스 `reference/board_two_families.jpg`), 자막 `remotion/episodes/ep22.json`. Manus 원본 그대로 사용.
개그 구조 수정: 하비바가 "주전자 선물로 받아요!"(복선 제거) → 건네줌 → 3초 만에 도로 가져감 → 샤킬리타 «ماما عطات البرّاد هدية… وردّاتو فثلاث ثواني!».
자막(푸스하): 샤킬리타 «اليوم آخر عشاء مع عائلة كيم… وغدًا نعود إلى المغرب!» → 하비바 «سأشتاق إليكم كثيرًا… خذي هذا الإبريق، تذكارًا منّي!» → 샤킬리타 «أمّي أهدت الإبريق… واستعادته في ثلاث ثوانٍ!» (각 대사를 숨 쉬는 지점에서 두 줄로 나눔)
- (변경) 자막 3개 국어 = 1. 아랍어(푸스하, 흰색 크게) 2. 영어(하늘색) 3. 한국어(금색). 큐에 `english` 필드(선택)를 넣으면 아랍어와 한국어 사이에 나옴 (`src/components/Subtitles.tsx`). 다리자 줄은 사용자 요청으로 뺌. 22화부터 적용.

### ✅ 외전 11 — 달을 선물한 킴 / Oh my broken gift - Moon! (완성, 12.25초)
- 프롬프트 `prompts/gaijeon11_wolji_moon.txt`, 레퍼런스 `reference/board_gaijeon11_wolji.jpg` (동궁과 월지 야경 + 킴·주이티나·로봇). Manus 원본 그대로 사용.
- 흐름: 월지 드론샷 → 손잡은 커플 → 물에 비친 달 발견 → 떠 올리다 달이 부서짐(얼음) → 로봇 얼굴이 보름달 → 로봇을 달처럼 선물 → 볼 뽀뽀, 로봇 하트 눈
- 의도 전달을 위해 사용자가 요청: 제목·자막 "Oh my broken gift - Moon!". 제목 영어 줄(`titleEn`, 선택)을 오프닝 배지에 추가(아랍어 / 영어 / 한국어 순).
- 자막 6.8–8.5s (킴이 얼어붙는 순간), 화자 표시 없음: «يا هديتي المكسورة… القمر!» / Oh my broken gift - Moon! / 아이고, 깨져 버린 내 선물… 달!
- 설정 `remotion/episodes/gaijeon11.json`

### ✅ 외전 12 — 전주 비빔밥 쟁탈전 / The Bibimbap Battle! (완성, 12.25초)
- 프롬프트 `prompts/gaijeon12_jeonju_bibimbap.txt`, 레퍼런스 `reference/board_gaijeon12_jeonju.jpg` (전주 한옥마을 + 킴·주이티나·로봇). 로봇을 세 번째 주인공으로.
- Manus 결과는 아쉬운 점 있음(로봇 작은 갓 없음, 2컷에서 킴·주이티나 좌우 바뀜, 줄다리기·불룩한 배가 약함, 간판에 글자) → 편집 없이 쓰고 밈 캡션으로 의도 보완.
- 캡션 3개 국어, 전체 길이, 하단(bottom 150 — 식탁 장면에서 로봇·그릇을 가리지 않게): «روبوتي أجوع منّي!» / My robot is hungrier than me! / 우리 로봇이 나보다 더 배고파!
- 제목: «معركة البيبيمباب!» / The Bibimbap Battle! / 전주 비빔밥 쟁탈전!. 설정 `remotion/episodes/gaijeon12.json`

### ✅ 23화 «حبيبة في تفتيش المطار» / 하비바, 공항 검색대를 통과하다 (완성, 15.1초)
프롬프트 `prompts/ep23_airport_security.txt`(레퍼런스 `reference/cast_lineup.png`), 자막 `remotion/episodes/ep23.json`. Manus 원본 그대로 사용.
개그 추가: 검색원(회색 고양이)이 주전자만 X-ray에 올림 → 하비바가 주전자를 안고 벨트에 누워 함께 통과. 대사: 샤킬리타 «ماما وصلات للتفتيش… والبرّاد ديالها شدّوه!» → 하비바 «آ وليدي! هادا البرّاد ديالي… ما يدوزش بوحدو!» → 샤킬리타 «البرّاد دخل للسكانير… وماما دخلات معاه!»
자막 3개 국어(푸스하/영어/한국어), 제목도 3개 국어(`titleEn`).

### ✅ 외전 13 — 설악산 등산 대작전 / The Seoraksan Adventure (완성, 12.25초)
- 프롬프트 `prompts/gaijeon13_seorak_hiking.txt`, 레퍼런스 `reference/board_gaijeon13_seorak.jpg` (설악산 + 킴·주이티나·로봇). Manus 원본 그대로 사용.
- 흐름: 드론샷 → 허세 킴 점프 / 겁먹은 주이티나 / 숨은 로봇 → 바위에 붙은 주이티나에게 손 내밈 → 역전(녹초 킴, 끌어주는 주이티나, 엉덩이 미는 로봇) → 정상에서 갓이 날아가 로봇 머리에 착, 갓 눌린 머리 킴
- (사용자 요청) 영상 속 자막 없음 — 3개 국어 제목은 오프닝 카드에만. **외전은 앞으로 되도록 영상 자막(밈 캡션)을 쓰지 않는다.**
- 설정 `remotion/episodes/gaijeon13.json`

### ✅ 외전 14 — 해운대 갈매기 대소동 / Seagull Chaos at Haeundae (완성, 12.25초)
- 프롬프트 `prompts/gaijeon14_haeundae_seagulls.txt`, 레퍼런스 `reference/board_gaijeon14_haeundae.jpg` (해운대 노을, 세로 사진 일부만 잘라 씀 + 킴·주이티나·로봇). Manus 원본 그대로 사용.
- 흐름: 노을 드론샷 → 새우깡 내미는 킴 → 갈매기 떼가 공작 깃털을 노림, 킴과 로봇이 같이 팔짝팔짝 → 로봇이 과자로 유인 → 깃털 문 갈매기, 깃털 없는 갓의 킴, 빵 터진 주이티나
- 영상 속 자막 없음(외전 원칙), 3개 국어 제목만. 설정 `remotion/episodes/gaijeon14.json`

### ✅ 외전 15 — 불국사의 금관 / The Golden Crown of Bulguksa (완성, 12.25초)
- 프롬프트 `prompts/gaijeon15_bulguksa_crown.txt`, 레퍼런스 `reference/board_gaijeon15_bulguksa.jpg` (불국사 사진(관광공사 로고 잘라냄) + 캐릭터 + 신라 금관 사진). 늘 입던 의상. Manus 원본 그대로 사용.
- 흐름: 불국사 드론샷 → 킴이 금관을 바침 → 슬로모션으로 금관 쓰기 → 무거워 비틀비틀, 킴·로봇이 받침 → 금관을 로봇에게 씌움
- 영상 속 자막 없음, 3개 국어 제목만. 설정 `remotion/episodes/gaijeon15.json`

### ✅ 24화 «حبيبة تعود فتجد بيتها قد تغيّر!» / 돌아온 하비바, 집이 바뀌었다! (완성, 15.1초)
프롬프트 `prompts/ep24_home_makeover.txt`(레퍼런스 `reference/cast_lineup.png`), 자막 `remotion/episodes/ep24.json`. Manus 원본(WhatsApp 화질 576×1008) 그대로 사용.
수정한 흐름: 로봇이 하비바 주전자를 유리 진열대에 올림 → «حتى البرّاد ديالي ولّا ديكور؟!» → 1분 만에 모로코식 복구 → 페즈 쓴 로봇이 차를 따름. 마지막 대사 «الروبو بدّل الدار فسيمانة… وماما رجّعاتها فدقيقة!»
자막·제목 3개 국어(푸스하/영어/한국어).

### ✅ 외전 16 — 카사블랑카 샤아비 댄스 / Chaabi Dance in Casablanca (완성, 10.1초)
- 프롬프트 `prompts/gaijeon16_casablanca_chaabi.txt`, 레퍼런스 `reference/board_gaijeon16_casablanca.jpg` (하산 2세 모스크(사진 속 실제 인물은 잘라냄) + 킴·주이티나·로봇). 춤은 모스크가 아닌 해변 산책로에서.
- 문제: 피날레(7.75s~)에 킴이 두 명 나옴(왼쪽 깃털 갓, 오른쪽 깃털 없는 갓). 수정: 7.75s부터 화면을 crop=500:889:276:300 → 768×1344로 확대해 왼쪽 킴을 잘라냄 (주이티나·오른쪽 킴·로봇만 남음). 소리는 원본 그대로.
- 교훈: 백댄서로 캐릭터를 나중에 등장시키면 Manus가 복제할 수 있음 → "exactly ONE Kim" 명시 필요.
- 영상 속 자막 없음, 3개 국어 제목만. 설정 `remotion/episodes/gaijeon16.json`

### ✅ 25화 «حبيبة تمارس الرياضة!» / 하비바, 운동을 시작하다! (완성, 15.1초)
프롬프트 `prompts/ep25_workout.txt`(레퍼런스 `reference/cast_lineup.png`, 하비바 보라 트레이닝복·주이티나 초록 운동복으로 의상만 교체), 자막 `remotion/episodes/ep25.json`. Manus 원본 그대로 사용.
개그: 1cm 점프 → 쿵, 찻잔이 더 높이 튐 → 주전자를 아령처럼. 마지막 대사 «الرياضة الوحيدة اللي دارت ماما… هي رفع البرّاد!»
자막·제목 3개 국어(푸스하/영어/한국어).

### 외전 16 v2 — 카사블랑카 샤아비 × K-pop (2026-12-17)
- 13초 단일 프롬프트(`gaijeon16_casablanca_chaabi_v2.txt`)는 Manus가 5.2초로 압축해 K-pop/V자 누락 → 분할 제작.
- ① v2 1차 영상 0–3.0s(드론·샤아비·턴, 768x1366 → crop 768x1344) + ② `gaijeon16_v2_part23_kpop_finale.txt` 10초(K-pop 솔로 0–6.7s, 킴·로봇 슬라이드 인 ~6.7s, 훅턴, V자 8–10s).
- xfade/acrossfade 0.25s @2.75s 로 연결 → 12.766s. 제목 3개국어 「شعبي × كيبوب في الدار البيضاء / Chaabi × K-pop in Casablanca / 카사블랑카 샤아비 × K-pop」, 자막 없음.
- 아쉬움: 킴 팔끝이 화면 왼쪽에 살짝 잘림, 로봇 팔이 짧아 V자가 약함, 연결부에서 카메라 각도가 바뀜.

### 외전 17 — 엉망진창 모로칸 티 서비스 (마흐카마 두 파샤, 2026-12-18)
- 프롬프트 `prompts/gaijeon17_mahkama_pasha.txt`, 보드 `reference/board_gaijeon17_mahkama.jpg`. Manus 12.0s 원본.
- 사용자 요청으로 외전이지만 로봇 대사 자막 2개 (화면 상단 bottom 1400, 로봇이 하단에 있어 가리지 않게):
  1.5–3.7s 「أوه… لا أرى شيئًا! / Uh-oh… I can't see! / 어, 앞이 안 보여~」
  4.3–6.1s 「أين الكأس؟ لا أراه! / Where's the glass? I can't see it! / 찻잔이 안 보여~~」
- 제목 「الروبوت وخدمة الشاي الفوضوية! / The Robot's Messy Moroccan Tea Service / 외전 · 엉망진창 모로칸 티 서비스」 (아랍어는 '엉망'이 로봇 탓으로 읽히게, '모로코'와 '혼란'을 붙이지 않음)
- ⚠️ '파샤(Pasha)'라는 단어는 모로코 정서상 제목·자막에 쓰지 않기로 함 (사용자 결정).

### EPISODE 26 — 킴, 젤라바 입기에 도전하다! (2026-12-19)
- 프롬프트 `prompts/ep26_djellaba.txt`, 레퍼런스 cast_lineup.png. Manus 15.083s 원본 그대로 사용.
- 자막 6개 (Ar/En/Ko), 대사 3개를 쉼 지점에서 둘씩 나눔: 0.1–1.75 / 1.75–3.2 / 7.6–9.0 / 9.0–10.1 / 12.05–13.3 / 13.3–14.4.
- 아랍어 자막은 한 단어만 줄바꿈되지 않게 줄임 (예: 「أمّي تعلّم كيم الجلّابة…」).
- 아쉬움: Manus가 '소매를 바지처럼 입는' 개그를 그리지 않음 (킴이 한복 차림에 바부슈만 신음).
- 사용자 요청으로 젤라바 편을 26회로 확정. 다이어트 편은 생략하기로 함 (`prompts/skipped_diet.txt`로 보관만). 27회는 모로코 몰 편 (`prompts/ep27_morocco_mall.txt`).

### EPISODE 27 — 모로코 몰 쇼핑 마라톤 (완료, 2026-12-20)
- v1(`ep27_morocco_mall.txt`) 결과: 주인 없이 풀리는 쇼핑 목록이 카펫처럼 솟아오르고, 옷걸이 카프탄이 사람처럼 서서 걸어 다니고, 간판 글자가 보이고, 하비바가 빠짐.
- v2(`ep27_morocco_mall_v2.txt`): 몽타주와 쇼핑 목록 삭제. "물건은 저절로 안 움직임, 빈 옷이나 마네킹 금지, 다른 손님 없음, 간판 없음" 규칙 추가. 쇼핑백은 손으로만 건넴.
- v2 영상(IMG_7689, 15.083s)으로 완성. 원본 그대로 사용.
- 제목 「موروكو مول… وأقدام كيم! / Morocco Mall… and Kim's Poor Feet! / 모로코 몰 쇼핑 마라톤!」
- 자막 4개: 샤킬리타 0.1–1.65 / 1.7–3.5, 킴 10.25–11.8(한국어 대사 → 아랍어/영어 번역, 한국어 줄은 원문), 하비바 11.95–13.35 「بال-با-داك؟! / Bal-ba-dak?! / 발바닥?!」.

### 외전 18 — 쫑긋! 쌍둥이 탑 (사크레쾨르 성당, 2026-12-22)
- 프롬프트 `prompts/gaijeon18_sacrecoeur_ears.txt`, 보드 `reference/board_gaijeon18_sacrecoeur.jpg`. Manus 11.54s 원본 그대로 사용, 자막 없음.
- 제목 「أبراج فوق رؤوسنا! / Twin Tower Ears! / 외전 · 쫑긋! 쌍둥이 탑」
- 아랍어 제목에 '귀'의 복수형 آذان을 쓰지 않음: 기도 소리 أذان과 헷갈릴 수 있음 (성당 배경).

### EPISODE 28 — 킴, 시장을 통째로 사 오다! (2026-12-23)
- 프롬프트 `prompts/ep28_grocery.txt`. Manus 15.0s 원본.
- ⚠️ Manus가 대사를 장면보다 한 칸씩 앞당겨 넣음(하비바 2번 대사가 시장 장면, 킴 한국어가 하비바 클로즈업, 샤킬리타가 킴 클로즈업). ffmpeg로 오디오만 재배치: 4.66–6.91(1.15배속)→9.75, 10.02–11.69→11.75, 11.86–13.41→13.42, 빈자리는 7.0–9.33 배경음.
- 검증 방법: pip `sherpa-onnx` + GitHub 릴리스의 `sherpa-onnx-whisper-small` 모델로 구간별 음성 인식 (다리자는 대략적으로만 인식되지만 어느 대사인지는 구분 가능).
- 자막 5개 (Ar/En/Ko). 샤킬리타 컷은 입 모양이 거의 움직이지 않음.
- 제목 「كيم يعود بالسوق كلّه! / Kim Brings Home the Whole Market! / 킴, 시장을 통째로 사 오다!」
- **교체(같은 날):** 새 영상 IMG_7738(15.083s)은 대사가 장면과 맞아 오디오 수정 없이 사용. 자막 6개, 이전 재배치 작업은 폐기.

### 외전 19 — 새우깡 도둑 갈매기 (2026-12-26, 완료)
- 외전 19는 말 타기+갈매기 영상으로 확정. 프롬프트 `prompts/gaijeon20_horse_seagull.txt`(파일명은 20이지만 19회로 사용), 보드 `reference/board_gaijeon19_beach.jpg`. Manus 15.0s 원본 그대로.
- 마지막 장면에 예정에 없던 새끼 고양이가 등장 → 사용자: "또 하나의 웃음 포인트"라 그대로 둠.
- 빠른 템포 외전용으로 `opening: "pinned"` 추가: 오프닝 카드 없이 상단에 3개 국어 제목 고정.
- 물벼락 구조(`gaijeon19_splash_rescue.txt`, shake/open 수정 프롬프트)는 사용하지 않음.
- 제목 「النورس لصّ المقرمشات! / The Snack Thief! / 외전 · 새우깡 도둑 갈매기」
- 그 고양이는 **엑스트라 고양이 No.1**로 저장: `reference/extra_cat_no1.png` + 설명 `reference/extra_cat_no1.txt`.

### EPISODE 29 — 킴의 수도꼭지 수리 대참사! (2026-12-26)
- 프롬프트 `prompts/ep29_faucet.txt`(로봇도 마지막 V 사인). Manus 15.083s 원본 그대로, 대사 4개 모두 장면과 일치(음성 인식 확인).
- "목소리는 그 캐릭터의 클로즈업에서만" 규칙을 넣으니 대사 밀림이 없었음 → 이후 프롬프트에도 유지.
- 자막 6개 (Ar/En/Ko). 제목 「كيم يُصلح الصنبور! / Kim Fixes the Faucet!」

### 외전 20 — 낙타의 선택 (다클라 모래언덕, 2026-12-27)
- 프롬프트 `prompts/gaijeon20_desert_prince.txt`(단순화한 5장면판), 보드 `reference/board_gaijeon20_desert.jpg`. Manus 14.0s 원본, pinned 제목.
- 사용자 선호: 장면 수 적게, 킴은 한복·갓 유지(왕자 변장 X).
- 제목 「الجمل يختار! / The Camel's Choice! / 외전 · 낙타의 선택」

### 외전 21 — 오아시스를 찾아서 (2026-12-28)
- 프롬프트 `prompts/gaijeon21_oasis.txt`, 4칸 보드 `reference/board_gaijeon21_oasis.jpg`. 엑스트라 고양이 No.1이 꼬마 낙타 지킴이.
- 원본 끝에서 낙타 핥기가 킴과 뽀뽀처럼 보임(사용자: 심각한 오류) → 12.54s(프레임 301)에서 영상 정지, 음악은 14s까지. **낙타 핥기는 볼만, 입 근처 접촉 금지**를 프롬프트에 명시할 것.
- 원본 마지막 장면에 주이티나가 2명(낙타 뒤 왼쪽) — 그대로 둠.
- 제목 「الطريق إلى الواحة! / Race to the Oasis! / 외전 · 오아시스를 찾아서」

- **교체(최종):** 수정 프롬프트(어깨 뒤에서 볼·귀 핥기, 주이티나 1명, 슬랩스틱)로 새로 만든 14.375s 영상을 원본 그대로 사용. 뽀뽀 오류·중복 없음 — 정지 처리판은 폐기.

### EPISODE 30 — 킴의 빨래 대참사! (2026-12-29)
- 프롬프트 `prompts/ep30_laundry.txt`(찻주전자·안경 위 양말 개그 추가). Manus 15.083s 원본 그대로, 자막 7개.
- 장면·대사 순서 일치. 킴의 한국어 대사는 음성 인식이 불명확("네!…")—사용자 확인 필요.
- 제목 「كيم ينشر الغسيل! / Kim's Laundry Disaster!」

### 외전 22 — 2027 새해 은하수 (2027-01-01)
- 프롬프트 `prompts/gaijeon22_newyear.txt`, 보드 `reference/board_gaijeon22_newyear.jpg`. Manus 13.0s, 7.04s부터 고정 와이드샷.
- 후편집 `scripts/stars_2027.py`: 별 점 드론쇼 2027(위 중앙에 크게 → 로봇 "!" 자리를 위해 왼쪽으로 이동), 10.4s 이후 중복 주이티나를 8.0s 배경(등불)으로 덮음.
- AI에게 글자를 맡기지 않고 편집에서 넣는 방식이 잘 맞았음. 제목 「عام سعيد! / Happy New Year!」
- **교체(최종):** 오른쪽 "!" 프롬프트로 새로 만든 13.667s 영상. 여전히 "!"가 가운데라 `scripts/stars_2027_b.py`로 로봇·빛줄기를 215px 오른쪽 이동 + 중앙 2027. 불꽃이 하늘색을 바꿔 10.1s부터는 깨끗한 하늘(6.9s) + 색조 + 불꽃 + 선 + 로봇을 다시 합성.
