# 신앙 서적 리뷰 #16 — 디트리히 본회퍼 『신도의 공동생활』 (Gemeinsames Leben, 1939) · 번역본 저작권이 남아 있어 직접 인용 없이 내 말로 요약
EP = 16
BOOK = {"ko": "신도의 공동생활", "en": "Life Together", "author_ko": "디트리히 본회퍼", "author_en": "Dietrich Bonhoeffer", "year": "1939"}
PARTS = ["열며", "책과 저자", "함께 사는 법", "남긴 것", "묻다"]
MUSIC = {"hymn": "dennis", "seed": 16}
ORIG = {"file": "orig.jpg", "fallback": "crowd", "credit": "Typeset for this video  ·  Luther Bible 1912 (Public Domain)"}
CREDITS = {"crowd": "Enq 1998", "mirror": "Mario Purisic", "snow": "Emile Seguin", "circle": "Papaioannou Kostas", "joy": "Chang Duong", "chair": "Serge Le Strat",
           "desk": "Sylvester Sabo", "tunnel": "Sylvester Sabo", "fogpeople": "Rafael Garcin", "hill": "Joey Zhou", "beam": "Kseniia Zapiatkina", "chapel": "tommao wang",
           "window": "moniek van rosse", "candles": "Kevin Woblick", "arches": "Perquesunset", "stars": "Benjamin Voros", "book": "Sergiu Valenas",
           "cottage": "Johnny Briggs", "hands": "Fethi Benattallah", "bread": "Mike Kenneally", "shelf": "Anastasia Meraki", "road": "Alan Labisch"}
# 사진 원본(images.unsplash.com/<값>?cs=srgb&w=3840) — 작업 공간이 초기화되면 이 번호로 다시 받기. stars·book·cottage·hands·bread는 cards_14, shelf·road는 cards_15의 PHOTOS 참고
# 손질: 세로 사진은 높이 2160으로 자르기 window y1655 · candles y1100 · arches y1500 · chapel y2500 · snow y2405 · fogpeople y1003, chair는 맨 위부터. orig는 옛 독일 활자(UnifrakturMaguntia)로 만든 그림
PHOTOS = {"crowd": "photo-1771038507485-2cbc860b4496", "mirror": "photo-1450609283058-0ec52fa7eac4", "snow": "photo-1487260211189-670c54da558d",
          "circle": "photo-1502444330042-d1a1ddf9bb5b", "joy": "photo-1506869640319-fe1a24fd76dc", "chair": "photo-1567667867244-2eed283cb70a",
          "desk": "photo-1641146719315-321d1000d4df", "tunnel": "photo-1704135399144-0def03131a3a", "fogpeople": "photo-1773083405815-34ea5253db0b",
          "hill": "photo-1780024269547-074e54a2a91a", "beam": "photo-1791736533268-540bfb7a59b3", "chapel": "photo-1783685468354-76e3e1c5ea5b",
          "window": "photo-1768942454665-43daa18bd262", "candles": "photo-1765146567664-cf0c0d987da9", "arches": "photo-1759259391134-fac6ac0e47a4"}
LONG = {}
CARDS = [
 (1, "crowd", 0, "사람들 곁에 있는데도\n왜 외로울까?", "Why do we feel lonely even among people?", "q"),
 (2, "crowd", 0, "함께 사는 일은 당연한 것이 아니라\n선물이라고 말한 목사가 있었다.", "One pastor said that living together is not a given but a gift.", "q"),
 (3, "ORIG", 0, "이 책의 첫 문장, 시편 133편 1절 — 독일어 루터 성경(1912) 본문", "The book's opening words, Psalm 133:1 — in Luther's German Bible (1912 text)", "book"),
 (4, "stars", 0, "신도의 공동생활", "Life Together  ·  Dietrich Bonhoeffer", "title"),
 (5, "shelf", 1, "이 시리즈 5편 『나를 따르라』에서 만난\n디트리히 본회퍼의 책이다.", "It is by Dietrich Bonhoeffer, whom we met in episode 5, The Cost of Discipleship.", "q"),
 (6, "chapel", 1, "1935년, 나치에 맞선 고백교회는\n그에게 작은 신학교를 맡겼다.", "In 1935 the Confessing Church, resisting the Nazis, gave him a small seminary.", "q"),
 (7, "circle", 1, "핑켄발데에서 그는 젊은 목사 후보생들과\n함께 기도하고, 공부하고, 먹고, 노래했다.", "At Finkenwalde he and the young ordinands prayed, studied, ate and sang together.", "q"),
 (8, "tunnel", 1, "1937년, 게슈타포가 신학교의 문을 닫았다.\n그해 11월까지 졸업생 27명이 체포되었다.", "In 1937 the Gestapo shut it down; by November 27 graduates had been arrested.", "q"),
 (9, "desk", 1, "이듬해 가을, 그는 괴팅겐에 있는\n쌍둥이 누이의 빈집에 머물렀다.", "The next autumn he stayed in his twin sister's empty house in Göttingen.", "q"),
 (10, "road", 1, "누이의 남편이 유대계여서\n가족은 막 독일을 빠져나간 뒤였다.", "Her husband was of Jewish descent, and the family had just escaped from Germany.", "q"),
 (11, "desk", 1, "거기서 단 4주 만에\n이 작은 책을 써 냈다.", "There, in just four weeks, he wrote this small book.", "q"),
 (12, "book", 1, "책은 1939년에 나와\n한 해 만에 4쇄를 찍었다.", "Published in 1939, it reached a fourth printing within a year.", "q"),
 (13, "hill", 2, "함께 사는 법", "How to Live Together", "label"),
 (14, "hill", 2, "그에게 공동체는 우리가 만드는 작품이 아니다.\n그리스도가 이미 이어 놓으신 사이다.", "For him, community is not our own making; Christ has already joined us together.", "q"),
 (15, "mirror", 2, "그래서 완벽한 공동체를 꿈꾸는 마음이\n도리어 공동체를 무너뜨린다고 경고한다.", "So he warns that dreaming of the perfect community can break the real one.", "q"),
 (16, "mirror", 2, "그 꿈이 깨지는 실망은\n은혜의 시작일 수 있다.", "The disappointment that ends the dream may be where grace begins.", "q"),
 (17, "candles", 2, "바라기 전에 먼저 감사할 것.\n작고 보잘것없는 모임이라도.", "Give thanks before making demands, however small and poor the fellowship.", "q"),
 (18, "beam", 2, "함께하는 하루는 말씀으로 연다.\n시편으로 기도하고, 한목소리로 노래한다.", "The day together opens with the Word: praying the Psalms, singing as one voice.", "q"),
 (19, "bread", 2, "한 식탁에서 먹고, 저마다 일하러 흩어졌다가\n저녁에 다시 모인다.", "They eat at one table, part for the day's work, and gather again at evening.", "q"),
 (20, "cottage", 2, "하루를 닫기 전에 서로 용서를 구한다.\n미움을 내일로 넘기지 않으려는 것이다.", "Before the day closes they ask forgiveness, so that no grudge lasts until tomorrow.", "q"),
 (21, "snow", 2, "그런데 혼자 있는 시간도 똑같이 필요하다.\n외로움이 무서워 모이면 공동체가 다친다.", "Time alone matters just as much: gathering only from fear of loneliness does harm.", "q"),
 (22, "window", 2, "그래서 날마다 홀로 침묵한다.\n말씀을 묵상하고, 다른 이를 위해 기도한다.", "So each day has its silence, for meditating on the Word and praying for others.", "q"),
 (23, "hands", 2, "누군가를 위해 기도하는 동안에는\n그를 계속 미워하기가 어렵다.", "It is hard to go on hating someone while you are praying for him.", "q"),
 (24, "circle", 2, "첫째가는 섬김은 듣는 일이다.\n사람의 말을 못 듣는 이는 하나님의 말씀도 놓친다.", "The first service is listening: if we cannot hear people, we soon miss God too.", "q"),
 (25, "fogpeople", 2, "그다음은 작은 일을 거드는 것,\n그리고 서로의 짐을 지는 것이다.", "Then come helping in small things and bearing one another's burdens.", "q"),
 (26, "chair", 2, "죄를 혼자 감춘 사람이 가장 외롭다.\n경건해 보여야 하는 모임에서는 더 그렇다.", "No one is lonelier than one who hides his sin among people who must look pious.", "q"),
 (27, "beam", 2, "형제 앞에서 죄를 고백할 때\n숨어 있던 사람이 공동체로 돌아온다.", "In confessing to a brother, the one in hiding comes back to the fellowship.", "q"),
 (28, "joy", 2, "그렇게 화해한 이들이 함께 성찬을 받는다.\n공동체의 기쁨은 거기서 온전해진다.", "Reconciled, they share the Lord's Supper, and there the joy of the fellowship is full.", "q"),
 (29, "book", 3, "이 책이 남긴 것", "What the Book Leaves Us", "label"),
 (30, "arches", 3, "당시에도 비판이 따랐다.\n개신교답지 않은 수도원 흉내라는 비웃음이었다.", "There were critics even then, who mocked it as un-Protestant monasticism.", "q"),
 (31, "arches", 3, "아침 묵상과 개인 고백을\n버거워한 학생들도 있었다.", "Some of the students found morning meditation and private confession hard to bear.", "q"),
 (32, "chapel", 3, "실제로 함께 살며 겪은 갈등은\n책에 거의 나오지 않는다.", "Of the tensions they actually lived through, the book says little.", "q"),
 (33, "hill", 3, "한 가지 가능성을 보여 줄 뿐\n모든 교회의 정답은 아니라는 평가도 있다.", "Others note that it offers one possibility, not a model for every church.", "q"),
 (34, "candles", 3, "그래도 핑켄발데의 하루는 책으로 남아\n지금도 교파를 넘어 읽힌다.", "Yet the days of Finkenwalde live on in a book still read across denominations.", "q"),
 (35, "window", 3, "몇 해 뒤 그는 감옥에 홀로 갇힌다.\n함께 있음이 은혜라는 말은 빈말이 아니었다.", "A few years later he sat alone in prison. He had meant it: togetherness is grace.", "q"),
 (36, "mirror", 4, "나는 내 곁의 사람들을 사랑하는가,\n내가 꿈꾸는 공동체를 사랑하는가?", "Do I love the people beside me, or the community of my dreams?", "final"),
 (37, "circle", 4, "오늘 나는 누구의 말을\n끝까지 들어 주었는가?", "Whose words did I hear out to the end today?", "final"),
 (38, "crowd", 4, "함께 있는 지금이\n은혜다.", "This moment together is grace.", "final"),
 (39, "book", None, "다음 편  ·  앤드류 머레이\n『겸손』", "Next  ·  Andrew Murray, Humility", "label"),
]
