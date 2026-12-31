# 신앙 서적 리뷰 — 매주 자동 제작·업로드 가이드 (새 양식, 2026-11-24~)

사용자(Young)의 개인 유튜브 채널(UClahHFE6-r49em2pCfSrniQ) '신앙 서적 리뷰'. 사용자는 영어를 읽지 못하므로 사용자에게 보내는 모든 메시지는 한국어로 쓴다.

## 일정·번호
- 매주 **화요일 오후 9시(KST)** 한 편 전체 공개. 사용자가 명시적으로 요청한 상시 업로드이므로 매주 다시 묻지 않고 예약한다.
- 번호 N = ((그 주 화요일(KST) − 2026-12-01)의 일수 // 7) + 1. (12/1 → #1, 12/8 → #2, 12/15 → #3, 12/22 → #4 …) 60 다음은 1로.
#1~#25는 이미 만들어 예약됨(v2/cards_01~25.py, 마지막 #25 『팡세』는 2027-05-18 21:00, 영상 번호 q4scT-Fj2-0 / #24는 530LSfamUok). #24와 #25 썸네일은 유튜브 하루 한도에 걸려 아직 못 넣음 → 다음에 이어서 할 때 v2/thumb_24.jpg, v2/thumb_25.jpg를 먼저 넣을 것. 다음 편은 #26 체스터턴 『정통』(2027-05-25). 자는 동안 자동으로 만들라는 지시는 2026-12-31 11:08에 끝났으므로, 한 편마다 영상을 보내고 물은 뒤에 올릴 것. (사용자에게 보낸 파일에는 Claude가 제공했다는 출처 기록이 덧붙어 만든 파일과 크기가 다를 수 있음. 영상과 소리는 같으므로 보낸 파일 그대로 올릴 것.) 올릴 때는 vidIQ·Buffer를 거치지 않고 크롬 유튜브 스튜디오에 직접 예약한다(사용자 지시 2026-12-25, 2026-12-27). (vidIQ에 남은 #15·#16 초안은 게시하지 말 것.)

## 책 목록
1 천로역정 The Pilgrim's Progress — 존 번연 / 2 고백록 Confessions — 아우구스티누스 / 3 그리스도를 본받아 The Imitation of Christ — 토마스 아 켐피스 / 4 순전한 기독교 Mere Christianity — C.S. 루이스 / 5 나를 따르라 The Cost of Discipleship — 디트리히 본회퍼 / 6 하나님의 임재 연습 The Practice of the Presence of God — 로렌스 형제 / 7 기독교강요 Institutes of the Christian Religion — 장 칼뱅 / 8 그리스도인의 자유 On the Freedom of a Christian — 마르틴 루터 / 9 그리스도인의 완전 A Plain Account of Christian Perfection — 존 웨슬리 / 10 하나님을 아는 지식 Knowing God — J.I. 패커 / 11 그리스도의 십자가 The Cross of Christ — 존 스토트 / 12 하나님을 추구함 The Pursuit of God — A.W. 토저 / 13 영적 훈련과 성장 Celebration of Discipline — 리처드 포스터 / 14 탕자의 귀향 The Return of the Prodigal Son — 헨리 나우웬 / 15 스크루테이프의 편지 The Screwtape Letters — C.S. 루이스 / 16 신도의 공동생활 Life Together — 본회퍼 / 17 겸손 Humility — 앤드류 머레이 / 18 주님은 나의 최고봉 My Utmost for His Highest — 오스왈드 챔버스 / 19 탕부 하나님 The Prodigal God — 팀 켈러 / 20 놀라운 하나님의 은혜 What's So Amazing About Grace? — 필립 얀시 / 21 기도의 능력 Power Through Prayer — E.M. 바운즈 / 22 죄 죽이기 The Mortification of Sin — 존 오웬 / 23 참 목자상 The Reformed Pastor — 리처드 백스터 / 24 신앙감정론 Religious Affections — 조나단 에드워즈 / 25 팡세 Pensées — 블레즈 파스칼 / 26 정통 Orthodoxy — G.K. 체스터턴 / 27 상처 입은 치유자 The Wounded Healer — 헨리 나우웬 / 28 하나님의 모략 The Divine Conspiracy — 달라스 윌라드 / 29 한 길 가는 순례자 A Long Obedience in the Same Direction — 유진 피터슨 / 30 고통의 문제 The Problem of Pain — C.S. 루이스 / 31 거룩 Holiness — J.C. 라일 / 32 목회자 후보생들에게 Lectures to My Students — 찰스 스펄전 / 33 설교와 설교자 Preaching and Preachers — 마틴 로이드 존스 / 34 하나님을 기뻐하라 Desiring God — 존 파이퍼 / 35 주는 나의 피난처 The Hiding Place — 코리 텐 붐 / 36 영광의 문 Through Gates of Splendor — 엘리자베스 엘리엇 / 37 허드슨 테일러의 영적 비밀 Hudson Taylor's Spiritual Secret — 하워드 테일러 부부 / 38 거기 계시는 하나님 The God Who Is There — 프랜시스 쉐퍼 / 39 희망의 신학 Theology of Hope — 위르겐 몰트만 / 40 로마서 강해 The Epistle to the Romans — 칼 바르트 / 41 하나님의 나그네 된 백성 Resident Aliens — 하우어워스·윌리몬 / 42 예수의 정치학 The Politics of Jesus — 존 하워드 요더 / 43 다원주의 사회에서의 복음 The Gospel in a Pluralist Society — 레슬리 뉴비긴 / 44 부랑아 복음 The Ragamuffin Gospel — 브레넌 매닝 / 45 상한 갈대 The Bruised Reed — 리처드 십스 / 46 회개 The Doctrine of Repentance — 토마스 왓슨 / 47 죄인 괴수에게 넘치는 은혜 Grace Abounding to the Chief of Sinners — 존 번연 / 48 헤아려 본 슬픔 A Grief Observed — C.S. 루이스 / 49 사랑의 원자탄 — 안용준(손양원 목사 이야기) / 50 옥중서신 Letters and Papers from Prison — 본회퍼 / 51 영혼의 어두운 밤 Dark Night of the Soul — 십자가의 요한 / 52 영혼의 성 The Interior Castle — 아빌라의 테레사 / 53 성육신에 관하여 On the Incarnation — 아타나시우스 / 54 제자도 The Radical Disciple — 존 스토트 / 55 기도 Prayer — 팀 켈러 / 56 침묵 Silence — 엔도 슈사쿠 / 57 그리스도인의 삶 Golden Booklet of the True Christian Life — 장 칼뱅 / 58 하나님의 도성 The City of God — 아우구스티누스 / 59 사막 교부들의 금언 Sayings of the Desert Fathers / 60 천국과 지옥의 이혼 The Great Divorce — C.S. 루이스
(한국어 번역서 제목은 WebSearch로 가장 널리 쓰이는 제목을 확인.)

## 형식 (기독교 사상사·딜레마 시리즈와 같은 양식 — 사용자 결정)
- 2K 2560×1440, 4~5분(카드 합계 260~290초), 음성 없이 자막 + 낮은 오르골 찬송가.
- 전체 화면 사진(어둡고 차분한 시네마 톤, 천천히 확대/축소) + 카드 1장 = 1문장(한국어 위, 영어 아래, 가운데).
- 왼쪽 위 "신앙 서적 리뷰 #N", 오른쪽 위 책 제목, 아래 읽기 진행 바(열며 · 책과 저자 · (내용) · 남긴 것 · 묻다). 포인트색 하늘빛.
- **3번째 카드 = 원어 원본 책**(kind "book", bg "ORIG"): 초판 표지/속표지, 옛 원어 필사본·인쇄본 등 퍼블릭 도메인 이미지를 위키미디어(upload.wikimedia.org 썸네일 URL, User-Agent 지정)에서 받아 img/NN/orig.jpg 로. 저작권이 남은 현대 책(1929년 이후)은 원본 표지를 쓰지 않고 fallback 사진을 쓴다.
- 구성(약 38~42장): 열며 질문 2장 → 원본 책 → 제목 → 책 소개·읽는 법 → 저자·배경 → 내용(라벨 카드 3~4개로 구간 나눔) → 책 속 한 문장(퍼블릭 도메인 번역만, 현대 책은 내 말로 요약) → 이 책이 남긴 것 → 공정한 비판 2장 → 마무리 질문(final) 1~2장 → 다음 편 라벨.
- 예시: v2/cards_01.py ~ cards_03.py 를 그대로 본떠 cards_NN.py 를 쓴다.

## 1. 조사
WebSearch로 저자·집필 배경·연도·핵심 내용을 2~4개 출처로 확인. 확인 안 된 사실은 쓰지 않음. 교단별 해석 차이는 공정하게.

## 2. 사진
- mcp__Unsplash__search_photos(orientation "landscape", per_page 3) → 장면을 그대로 보여 주는 사진만, 12~15장. 실제 인물 얼굴·브랜드·로고 금지. 고른 사진마다 download_asset → url에 &w=3840 붙여 curl로 img/NN/이름.jpg. CREDITS에 작가명. Unsplash 도구가 연결되지 않으면 (채팅에서는) 내장 브라우저로 unsplash.com/s/photos/<주제>?license=free&orientation=landscape 를 열어 사진 번호·작가명을 읽고 images.unsplash.com 주소로 받는다. 그것도 안 되면 WebSearch로 unsplash.com/s/photos/<주제> 페이지를 찾아 WebFetch로 무료 사진의 작가명과 images.unsplash.com 주소를 얻는다(Unsplash+ 제외). 받은 사진 번호는 cards_NN.py 의 PHOTOS에 적어 둘 것. 편지·봉투 사진은 이름과 주소를 흐리게.

## 3. 음악
- make_review.py(저장소 루트)의 music()을 그대로 사용(코드 수정 금지). /home/claude/make_review.py 로 복사해 둘 것(make_book.py가 거기서 불러옴).
- 편마다 다른 찬송가: #1 amazing_grace, #2 doxology, #3 jesus_loves_me, #4 joyful, #5 silent_night, #6 adeste, #7 antioch, #8 feste_burg, #9 azmon, #10 nicaea, #11 hamburg, #12 bethany, #13 nettleton, #14 coming_home, #15 yield_not, #16 dennis, #17 adelaide, #18 surrender, #19 thompson, #20 el_nathan, #21 sweet_hour, #22 soldier, #23 bradbury, #24 showers, #25 creation. 미리 옮겨 둔 곡: terra_beata(#26), 나머지 후보 가락은 v2/hymn_notes.txt. 이후 HYMNS에 안 쓴 곡이 없으면 가장 오래전 곡을 "transpose": -2 로 쓰고 "새 찬송가 곡 추가가 필요해요"라고 알림. seed = N. 같은 음이 이어지는 곡은 소리가 서로 지워질 수 있으니 `python3 v2/check_music.py <곡> <영상길이초>` 로 찾은 씨앗값을 쓰고, 영상 소리를 wav로 뽑아 `--wav` 로 확인(0.4 아래 0개).

## 4. 영상 만들기
- 작업 폴더 /home/claude/bookv2/ 에 v2/make_book.py, cards_NN.py, img/NN/ 를 둔다.
- `python3 make_book.py cards_NN.py --frames` → work NN/prev*.jpg 중 원본 책·제목·라벨·가장 긴 문장 카드를 Read로 확인(글자 넘침·겹침).
- `python3 make_book.py cards_NN.py /home/claude/review_v2_NN.mp4` (run_in_background; 2코어에서 6~10분. 장면마다 바로 최종 화질로 저장하고, 고친 카드의 장면만 다시 만듦). 99,000,000바이트 이하로 자동으로 맞춰짐.
- 썸네일: `python3 v2/make_thumb.py N "제목" "훅 1줄\n훅 2줄" "저자  ·  연도" img/NN/사진.jpg /home/claude/thumb_NN.jpg 0.5` → Read로 확인.
- SendUserFile로 영상을 사용자에게도 보냄(한국어 캡션 한 줄).

## 5. 업로드 (GitHub → vidIQ → YouTube)
1) 저장소에 current.mp4, thumb.jpg 교체 후 orphan 커밋 강제 push(저장소를 작게 유지), raw URL 확인.
2) vidiq_video_upload(url raw current.mp4) → uploadId, vidiq_upload_image(image raw thumb.jpg) → imageId.
3) vidiq_social_post_draft_create: YouTube, title "『제목』 저자 | English Title Review | 신앙 서적 리뷰 #N", privacyStatus public, categoryId 27, thumbnailImageId, tags 8~12개, publishAt "그 주 화요일T21:00:00+09:00". 설명: 한 줄 소개(한/영) + 📚 줄 + 다루는 내용 4~5줄 + "매주 화요일 오후 9시, 신앙의 고전 한 권. A Christian classic every Tuesday at 9 PM (KST)." + 다음 책 + 🎵 배경음악 + 원본 이미지 출처 + Photos: Unsplash(작가들) + 해시태그.
4) vidiq_social_post_publish → 45초 뒤 vidiq_social_post_status.
5) 실패: 하루 3개 업로드 한도 오류면 같은 영상을 다시 만들지 말고 다음 날 17:05 KST에 같은 postId를 다시 게시하도록 send_later(그때 draft_update로 publishAt을 다시 넣은 뒤 게시 — 실패하면 예약 시각이 지워짐). 두 번 올리지 않는다.
6) 성공하면 한국어로 "신앙 서적 리뷰 #N 『제목』이 화요일 오후 9시 공개로 예약됐어요 / 링크" 알림.

### 크롬으로 바로 올리기 (채팅에서 사용자가 승인했을 때. vidIQ 하루 3편 한도와 상관없음)
1) 저장소에 current.mp4, thumb.jpg, v2/desc_NN.txt 를 올리고 커밋 번호를 적어 둔다.
2) 크롬에서 studio.youtube.com 채널의 동영상 목록을 제목 '신앙 서적'으로 걸러(주소에 filter=[{"name":"TITLE","value":{"name":"CONTAINS","value":"신앙 서적"}}] 를 붙이거나 필터 칸 → 제목) 같은 편이 없는지 확인한 뒤, 주소 끝에 ?d=ud 를 붙여 업로드 창을 연다.
3) 페이지 안에서 raw.githubusercontent.com/<저장소>/<커밋>/current.mp4 를 fetch로 받아(약 30초) SHA-256이 원본과 같은지 확인하고, 업로드 창의 파일 칸(ytcp-uploads-file-picker input[type=file])에 File로 넣고 change 이벤트를 보낸다(파일 올리기 도구는 3.8MB까지만 됨).
4) 제목·설명은 #title-textarea / #description-textarea 의 #textbox 에 넣고, 썸네일은 input#file-loader 에 같은 방법으로 넣는다. '자세히 보기'는 화면을 직접 눌러야 펼쳐지고, 태그는 쉼표로 이어서 입력. 아동용 아님·교육은 기본값으로 이미 되어 있음. '변경되거나 합성된 콘텐츠'는 비워 둔다.
5) 공개 상태 → 예약 → 날짜와 '오후 9:00'(GMT+0900) → 예약. 목록에서 '예약됨'을 확인한다. 중간에 끊기면 목록의 '초안'을 눌러 이어서 한다(다시 올리지 말 것).
6) 같은 편의 vidIQ 게시 알림을 걸어 둔 것이 있으면 바로 취소한다.

(2026-12-27 덧붙임)
- 저장소에 넣는 current.mp4·thumb.jpg 는 사용자에게 보낸 바로 그 파일(/mnt/user-data/outputs 의 것)을 쓴다. 보낼 때 "Claude가 제공한 파일"이라는 제작 정보가 붙어 작업용 원본과 지문(SHA-256)이 다르다. 화면과 소리는 같다.
- '일일 맞춤 썸네일 한도에 도달함' 창이 뜨면 닫고 예약을 먼저 마친 뒤, 24시간쯤 지나 https://studio.youtube.com/video/<영상 번호>/edit 에서 썸네일만 넣고 저장한다.
- 예약 시간 칸은 한 번 눌러 목록이 열린 상태에서 글자를 모두 선택한 뒤 '오후 9:00' 을 입력하고 Enter. 예약 버튼을 누르기 전에 날짜와 시간을 다시 읽어 확인한다.
