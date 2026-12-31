# 신앙 서적 리뷰 #14 — 헨리 나우웬 『탕자의 귀향』 (1992, 저작권 있음: 표지·직접 인용 없음, 모두 풀어 씀)
# ORIG = 렘브란트 자화상(1660, 메트로폴리탄 미술관 오픈액세스, 퍼블릭 도메인). 〈탕자의 귀향〉 그림 자체는 파일을 구하지 못해 쓰지 않음.
EP = 14
BOOK = {"ko": "탕자의 귀향", "en": "The Return of the Prodigal Son", "author_ko": "헨리 나우웬", "author_en": "Henri J. M. Nouwen", "year": "1992"}
PARTS = ["열며", "책과 그림", "세 사람", "남긴 것", "묻다"]
MUSIC = {"hymn": "coming_home", "seed": 14}
ORIG = {"file": "orig.jpg", "fallback": "stars", "credit": "The Metropolitan Museum of Art  ·  Public Domain"}
CREDITS = {"road": "Bhargav Panchal", "boots": "Alex", "door": "Aman Upadhyay", "cottage": "Johnny Briggs", "bible": "Tim Wildsmith",
           "hands": "Fethi Benattallah", "field": "Rafael Garcin", "city": "Juan Felipe", "candle": "Sixteen Miles Out", "library": "Dana Ward",
           "book": "Sergiu Valenas", "stars": "Benjamin Voros", "bread": "Mike Kenneally", "openhands": "Andrew Moca", "lantern": "Vladimir Fedotov", "dunes": "Tim de Groot"}
# 사진 원본(images.unsplash.com/<값>?w=3840) — 작업 공간이 초기화되면 이 번호로 다시 받기
# 받은 뒤 손질: boots=밝게(감마 0.62·×1.18), city=(0,2620)-(3840,4780) 자르기, bible=가우시안 블러 9, orig=rembrandt 그대로
PHOTOS = {"road": "photo-1766785286546-404b0ebca7a6", "boots": "photo-1783167582407-a61c49d04e3e", "door": "photo-1623601718119-1e2db201fa41",
          "cottage": "photo-1767710924314-def0e691dbba", "bible": "photo-1624899697438-ee82c3c4637e", "hands": "photo-1767855699657-cd27700fd201",
          "rembrandt": "photo-1782233941364-f79a0700b3ad", "field": "photo-1764520236404-217bf3300ee4", "city": "photo-1580895456895-cfdf02e4c23f",
          "candle": "photo-1601922046210-41e129a3e64a", "library": "photo-1600181982553-ce7d36051c01", "book": "photo-1519884705082-b505c3001e63",
          "stars": "photo-1519681393784-d120267933ba", "bread": "photo-1536534028025-68598ea8af44", "openhands": "photo-1599659593072-10de2e109486",
          "lantern": "photo-1555488205-d5e67846cf40", "dunes": "20/dusty-sky.JPG"}
LONG = {}
CARDS = [
 (1, 'cottage', 0, '돌아갈 집이 있는데도\n우리는 왜 자꾸 집을 떠날까?', 'If there is a home to go back to, why do we keep leaving it?', 'q'),
 (2, 'road', 0, '한 사제가 그림 한 장 앞에서\n집 떠난 자기 모습을 보았다.', 'Before a single painting, a priest saw himself as one far from home.', 'q'),
 (3, 'ORIG', 0, '렘브란트 자화상, 1660년 — 책은 그의 그림 〈탕자의 귀향〉에서 시작된다', 'Rembrandt, Self-Portrait, 1660 — the book begins with his Return of the Prodigal Son', 'book'),
 (4, 'stars', 0, '탕자의 귀향', 'The Return of the Prodigal Son  ·  Henri J. M. Nouwen', 'title'),
 (5, 'library', 1, '헨리 나우웬은 1932년 네덜란드에서 태어난\n가톨릭 사제이자 심리학자다.', 'Born in the Netherlands in 1932, Nouwen was a Catholic priest and psychologist.', 'q'),
 (6, 'library', 1, '노트르담과 예일, 하버드에서 가르쳤지만\n마음은 외롭고 불안했다고 털어놓는다.', 'He taught at Notre Dame, Yale and Harvard, yet admits he was lonely and restless.', 'q'),
 (7, 'door', 1, '1983년 프랑스의 라르슈 공동체에서\n문에 붙은 포스터 한 장이 그를 붙들었다.', "In 1983, at a L'Arche community in France, a poster on a door held him.", 'q'),
 (8, 'hands', 1, '늙은 아버지가 돌아온 아들의 어깨에\n두 손을 얹은 그림이었다.', 'An old father rests both hands on the shoulders of a son come home.', 'q'),
 (9, 'candle', 1, '1986년, 그는 소련의 에르미타주 미술관을 찾아\n원본 앞에 몇 시간을 앉아 있었다.', 'In 1986 he travelled to the Hermitage, then in the Soviet Union, and sat for hours before the original.', 'q'),
 (10, 'bread', 1, '같은 해, 지적 장애인들과 함께 사는\n캐나다 데이브레이크 공동체로 들어갔다.', 'That same year he joined Daybreak in Canada, a community shared with people with intellectual disabilities.', 'q'),
 (11, 'book', 1, '1992년에 나온 이 책은\n비유와 그림과 자기 삶을 겹쳐 읽는다.', 'Published in 1992, the book reads the parable, the painting and his own life together.', 'q'),
 (12, 'bible', 2, '세 사람', 'Three Figures', 'label'),
 (13, 'bible', 2, '예수님은 죄인을 맞아들인다고 수군대던 이들에게\n이 비유를 들려주셨다.', 'Jesus told this parable to those who grumbled that he welcomed sinners.', 'q'),
 (14, 'road', 2, '작은아들은 제 몫을 챙겨\n먼 나라로 떠난다.', 'The younger son takes his share and leaves for a distant country.', 'q'),
 (15, 'city', 2, '나우웬에게 집을 떠난다는 것은\n이미 사랑받고 있다는 사실을 부정하는 일이다.', 'To leave home, for Nouwen, is to deny that we are already loved.', 'q'),
 (16, 'city', 2, '그래서 인정과 성공을 찾아다니며\n사랑을 따로 얻어 내려 한다.', 'So we chase approval and success, trying to earn love somewhere else.', 'q'),
 (17, 'boots', 2, '그림 속 작은아들은 누더기 차림에\n신발이 다 해졌다.', 'In the painting the younger son is in rags, his shoes worn through.', 'q'),
 (18, 'boots', 2, '모든 것을 잃었어도\n아버지의 아들이라는 사실은 남아 있었다.', "He had lost everything except being his father's son.", 'q'),
 (19, 'field', 2, '큰아들은 집을 떠난 적이 없다.\n그런데 나우웬은 그도 길을 잃었다고 말한다.', 'The elder son never left home, yet Nouwen says he too is lost.', 'q'),
 (20, 'field', 2, '성실함에 섞인 원망은\n알아차리기 어려워서 더 위험하다.', 'Resentment mixed with virtue is harder to notice, and so more dangerous.', 'q'),
 (21, 'field', 2, '나우웬은 자기 안에서\n그 큰아들을 발견했다고 고백한다.', 'Nouwen confesses that he found that elder son in himself.', 'q'),
 (22, 'candle', 2, '거기서 돌아오는 길로\n그는 신뢰와 감사를 꼽는다.', 'The way back, he says, is trust and gratitude.', 'q'),
 (23, 'hands', 2, '그리고 아버지가 있다.\n그림 속 아버지의 두 손은 서로 다르다.', 'And there is the father. In the painting, his two hands are not alike.', 'q'),
 (24, 'hands', 2, '한 손은 힘 있게 붙들고, 한 손은 부드럽게 감싼다.\n그는 거기서 아버지 같고 어머니 같은 사랑을 본다.', 'One holds firmly, one caresses: he sees there a love both fatherly and motherly.', 'q'),
 (25, 'cottage', 2, '아버지는 두 아들을 견주지 않는다.\n둘 다 집 안으로 부른다.', 'The father does not compare his two sons; he calls them both inside.', 'q'),
 (26, 'bread', 2, '아버지는 잔치를 연다.\n나우웬은 하나님이 기뻐하신다는 사실에 눈길을 둔다.', "The father opens a feast, and Nouwen's eye rests on the fact that God rejoices.", 'q'),
 (27, 'lantern', 2, '공동체의 한 벗이 나우웬에게 말했다.\n이제 아버지가 되라는 부름을 받았다고.', 'A friend in the community told him he was now called to become the father.', 'q'),
 (28, 'door', 2, '돌아온 아들에서, 맞아 주는 아버지로.\n이 책이 가리키는 마지막 걸음이다.', "From returning son to welcoming father: here is the book's last step.", 'q'),
 (29, 'book', 3, '이 책이 남긴 것', 'What the Book Leaves Us', 'label'),
 (30, 'book', 3, '여러 언어로 옮겨져\n100만 부 넘게 팔렸다.', 'Translated into many languages, it has sold over a million copies.', 'q'),
 (31, 'library', 3, '가톨릭 사제가 쓴 책이지만\n개신교 독자들에게도 널리 읽혔다.', 'Though written by a Catholic priest, it has been widely read among Protestants.', 'q'),
 (32, 'dunes', 3, '비판도 있다. 교리의 엄밀함보다\n주관적인 체험에 기운다는 지적이다.', 'Critics say he leans toward subjective experience over doctrinal precision.', 'q'),
 (33, 'dunes', 3, '만년의 글을 두고는\n구원의 문을 지나치게 넓혔다는 우려도 나온다.', 'Of his later writings, some worry that he opened the door of salvation too wide.', 'q'),
 (34, 'bible', 3, '그러니 본문 주석이 아니라\n비유 앞에 선 한 사람의 묵상으로 읽으면 좋다.', "It is best read not as a commentary but as one person's meditation on the parable.", 'q'),
 (35, 'field', 3, '그럼에도 집 밖의 작은아들뿐 아니라\n집 안의 큰아들까지 부르는 목소리는 귀하다.', 'Still, its call is precious: not only to the son far away, but to the one who never left.', 'q'),
 (36, 'road', 4, '나는 지금 집을 떠난 작은아들인가,\n원망을 품은 큰아들인가?', 'Am I the younger son who left, or the elder son who resents?', 'final'),
 (37, 'openhands', 4, '나는 누구를\n두 팔 벌려 맞아 주고 있는가?', 'Whom am I welcoming with open arms?', 'final'),
 (38, 'cottage', 4, '집에는 아직\n불이 켜져 있다.', 'The light at home is still on.', 'final'),
 (39, 'book', None, '다음 편  ·  C. S. 루이스\n『스크루테이프의 편지』', 'Next  ·  C. S. Lewis, The Screwtape Letters', 'label'),
]
