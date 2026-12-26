# 신앙 서적 리뷰 #15 — C. S. 루이스 『스크루테이프의 편지』 (1942) · 저작권이 남은 책이라 직접 인용 없이 내 말로 요약
EP = 15
BOOK = {"ko": "스크루테이프의 편지", "en": "The Screwtape Letters", "author_ko": "C. S. 루이스", "author_en": "C. S. Lewis", "year": "1942"}
PARTS = ["열며", "책과 저자", "유혹의 기술", "남긴 것", "묻다"]
MUSIC = {"hymn": "yield_not", "seed": 15}
ORIG = {"file": "orig.jpg", "fallback": "letters", "credit": "Photo: Simon Ray / Unsplash"}
CREDITS = {"letters": "Joanna Kosinska", "letterstack": "Anita Jankovic", "ledger": "camera obscura", "shelf": "Anastasia Meraki", "clouds": "Leonardo Yip",
           "church": "Adrien Olichon", "angels": "Adrien Olichon", "desk": "Jez Timms", "valley": "Karsten Würth", "lake": "Karina Nizametdinova", "chess": "Javier Grixo", "bridge": "Ryan Lum",
           "path": "Sergey", "dry": "Kristaps Ungurs", "road": "Alan Labisch", "foghouse": "m wrona", "pine": "Sasha Matic", "moon": "Laura Cleffmann",
           "dawn": "Kelly Sikkema", "darklib": "Jez Timms", "stars": "Benjamin Voros", "book": "Sergiu Valenas", "candle": "Sixteen Miles Out",
           "meadow": "Amandine Bataille", "cottage": "Johnny Briggs", "lantern": "Vladimir Fedotov"}
# 사진 원본(images.unsplash.com/<값>?cs=srgb&w=3840) — 작업 공간이 초기화되면 이 번호로 다시 받기
# 손질: orig=본문·왼쪽 종이 블러 후 (900,430)-(3630,2250) 자르기(서명만 또렷), letterstack=주소 블러, 세로 사진 자르기 moon y2380 · pine y60 · road y1480,
#       church=(y300)·angels=(y3380) 같은 사진에서 2160 높이로, 밝기(감마) church .62 angels .68 dry .68 road .78 lake .8 darklib .72 pine .85 valley .85
PHOTOS = {"orig": "photo-1779729739456-be9369745290", "letters": "photo-1447069387593-a5de0862481e", "letterstack": "photo-1592911511747-23c9164fa17d",
          "ledger": "photo-1760307837453-ce60cb209e52", "shelf": "photo-1728506972831-193841eb2961", "clouds": "photo-1510987836583-e3fb9586c7b3",
          "church": "photo-1578426187376-19bd5aeaeaa0", "angels": "photo-1578426187376-19bd5aeaeaa0", "desk": "photo-1419640303358-44f0d27f48e7",
          "valley": "photo-1475070929565-c985b496cb9f", "chess": "photo-1503332132010-d1b77a049ddd", "bridge": "photo-1415356838286-df6fd593e8b3",
          "path": "photo-1764066976151-dd715637dcff", "dry": "photo-1762710884857-c4701e0f6e5a", "road": "photo-1546889400-0befc996c89d",
          "foghouse": "photo-1494376877685-d3d2559d4f82", "pine": "photo-1621840090029-08b00c831808", "moon": "photo-1762496991966-584520e6ff1a",
          "dawn": "photo-1542216172-2557c10faa8e", "darklib": "photo-1502485019198-a625bd53ceb7", "lake": "photo-1665245360851-fc7545c3aff0",
          "stars": "photo-1519681393784-d120267933ba", "book": "photo-1519884705082-b505c3001e63", "candle": "photo-1601922046210-41e129a3e64a",
          "meadow": "photo-1634023233766-0c16b151bfb0", "cottage": "photo-1767710924314-def0e691dbba", "lantern": "photo-1555488205-d5e67846cf40"}
LONG = {}
CARDS = [
 (1, "letters", 0, "악마가 조카에게 편지를 쓴다면\n무엇을 가르칠까?", "If a devil wrote letters to his nephew, what would he teach him?", "q"),
 (2, "letters", 0, "이 책의 답은 뜻밖이다.\n큰 죄가 아니라 사소한 습관이다.", "The book's answer is surprising: not great sins, but small habits.", "q"),
 (3, "ORIG", 0, "C. S. 루이스의 서명이 있는 손 편지 — 이 책도 편지로 쓰였다", "A handwritten letter signed C. S. Lewis — this book, too, is told in letters", "book"),
 (4, "stars", 0, "스크루테이프의 편지", "The Screwtape Letters  ·  C. S. Lewis", "title"),
 (5, "shelf", 1, "이 시리즈 4편에서 만난\n『순전한 기독교』의 C. S. 루이스가 썼다.", "It is by C. S. Lewis, whose Mere Christianity we met in episode 4.", "q"),
 (6, "clouds", 1, "1940년 7월, 라디오로 히틀러의 연설을 들은 그는\n잠시 마음이 흔들렸다고 털어놓았다.", "In July 1940, hearing Hitler on the radio, he admitted wavering for a moment.", "q"),
 (7, "church", 1, "같은 무렵, 주일 예배를 드리던 그에게\n이 책의 착상이 떠올랐다.", "Around the same time, during a Sunday service, the idea for this book came to him.", "q"),
 (8, "letterstack", 1, "노련한 악마가 조카 악마에게\n사람을 유혹하는 법을 가르치는 편지 서른한 통.", "Thirty-one letters in which a veteran devil teaches his nephew to tempt a human.", "q"),
 (9, "book", 1, "1941년 영국 성공회 주간지에 매주 실렸고\n이듬해 한 권의 책이 되었다.", "They ran weekly in an Anglican paper in 1941 and became a book the next year.", "q"),
 (10, "desk", 1, "그는 원고료를 받지 않고\n홀로 남은 성직자의 아내들을 돕게 했다.", "He took no fee, asking that it go to help the widows of clergymen.", "q"),
 (11, "valley", 1, "훗날 『반지의 제왕』을 쓴 벗\n톨킨에게 바친 책이기도 하다.", "He dedicated it to his friend J. R. R. Tolkien, later author of The Lord of the Rings.", "q"),
 (12, "lake", 1, "읽는 법은 하나다. 모든 말을 뒤집어 읽을 것.\n악마가 말하는 '원수'는 하나님이다.", "One rule for reading: turn everything upside down. The devil's 'Enemy' is God.", "q"),
 (13, "chess", 2, "유혹의 기술", "The Art of Temptation", "label"),
 (14, "bridge", 2, "표적은 이름 없는 한 영국 청년이다.\n악마들은 그를 '환자'라고 부른다.", "The target is an unnamed young Englishman the devils call 'the patient'.", "q"),
 (15, "bridge", 2, "그가 그리스도인이 되어도\n스크루테이프는 아직 늦지 않았다고 말한다.", "Even when he becomes a Christian, Screwtape says it is not too late.", "q"),
 (16, "church", 2, "교회에서는 옆 사람의 흠을 보게 한다.\n실망이 쌓이도록.", "At church, let him notice his neighbours' faults, until disappointment sets in.", "q"),
 (17, "candle", 2, "기도할 때는 하나님이 아니라\n자기 감정을 들여다보게 한다.", "In prayer, turn his gaze from God to his own feelings.", "q"),
 (18, "path", 2, "큰 죄로 놀라게 하지 않는다.\n작은 타협을 쌓아 조금씩 멀어지게 한다.", "No shocking sins; small compromises, piled up, carry him slowly away.", "q"),
 (19, "dry", 2, "믿음에는 오르막과 내리막이 있다.\n메마른 때가 오면, 이제 끝이라고 속삭인다.", "Faith has its highs and lows. In the dry season, whisper that it is over.", "q"),
 (20, "dry", 2, "그러나 그 메마름 속에서도 순종하는 사람을\n지옥은 가장 두려워한다.", "Yet hell fears most the one who still obeys in that dryness.", "q"),
 (21, "meadow", 2, "악마는 즐거움을 만들어 내지 못한다.\n하나님이 주신 것을 비틀 뿐이다.", "Devils cannot invent pleasure; they can only twist what God has given.", "q"),
 (22, "road", 2, "내일 걱정에 붙들어 두어\n오늘 할 일을 놓치게 한다.", "Keep him anxious about tomorrow, and he will miss what today asks of him.", "q"),
 (23, "foghouse", 2, "먼 곳의 인류는 사랑하게 하고\n함께 사는 가족에게는 짜증 내게 한다.", "Let him love humanity from afar, and be short with those he lives with.", "q"),
 (24, "pine", 2, "겸손해지면\n겸손해진 자신을 자랑스러워하게 만든다.", "If he grows humble, make him proud of his humility.", "q"),
 (25, "chess", 2, "기술은 많아도 목적은 하나다.\n하나님에게서 눈을 떼게 하는 것.", "Many techniques, one aim: to take his eyes off God.", "q"),
 (26, "cottage", 2, "하지만 청년은 믿음의 여인을 사랑하게 되고\n그 가족 곁에서 믿음이 자란다.", "But he falls in love with a Christian woman and grows in the company of her family.", "q"),
 (27, "moon", 2, "그리고 공습의 밤, 그는 숨을 거둔다.\n스크루테이프는 그를 영영 놓친다.", "Then, in an air raid, he dies, and Screwtape loses him for good.", "q"),
 (28, "dawn", 2, "마지막 순간 그가 본 것은\n그리스도였다.", "What he saw at the last was Christ.", "q"),
 (29, "book", 3, "이 책이 남긴 것", "What the Book Leaves Us", "label"),
 (30, "ledger", 3, "연재 때 한 성직자는 조언이 악마 같다며\n구독을 끊었다고 한다.", "During its run, one clergyman reportedly cancelled, shocked by the advice.", "q"),
 (31, "shelf", 3, "이 책으로 이름을 알린 루이스는\n1947년 〈타임〉의 표지 인물이 되었다.", "The book made his name, and in 1947 Lewis was on the cover of Time.", "q"),
 (32, "desk", 3, "정작 그는 쓰기는 쉬웠지만\n즐겁지 않은 작업이었다고 돌아보았다.", "Lewis himself recalled it as easy to write, but no pleasure.", "q"),
 (33, "darklib", 3, "비판도 있다.\n여성을 치우치게 그렸다는 지적이다.", "There are criticisms too: that its portrait of women is slanted.", "q"),
 (34, "angels", 3, "악마의 말만 있고 천사의 조언은 없다는 점은\n루이스 자신도 아쉬워했다.", "We hear the devil but never an angel's counsel, a gap Lewis himself regretted.", "q"),
 (35, "lake", 3, "그래서 이 책은 거울로 읽으면 좋다.\n남이 아니라 나를 비추는 거울로.", "So it is best read as a mirror, held up not to others but to me.", "q"),
 (36, "path", 4, "요즘 나를 조금씩\n하나님에게서 떼어 놓는 것은 무엇인가?", "What is slowly drawing me away from God these days?", "final"),
 (37, "cottage", 4, "가장 가까운 사람에게\n나는 어떤 말투로 말하는가?", "In what tone do I speak to those closest to me?", "final"),
 (38, "lantern", 4, "메마른 날의 작은 순종을\n어둠은 이기지 못한다.", "The darkness cannot overcome one small obedience on a dry day.", "final"),
 (39, "book", None, "다음 편  ·  디트리히 본회퍼\n『신도의 공동생활』", "Next  ·  Dietrich Bonhoeffer, Life Together", "label"),
]
