# 신앙 서적 리뷰 #12 — A. W. 토저 『하나님을 추구함』 (1948)
# 원문은 미국에서 퍼블릭 도메인(Project Gutenberg)이지만 표지 사진이 없어 '기차에서 쓴 책'을 뜻하는 기차 사진을 씀. 내용은 풀어서 씀.
EP = 12
BOOK = {"ko": "하나님을 추구함", "en": "The Pursuit of God", "author_ko": "A. W. 토저", "author_en": "A. W. Tozer", "year": "1948"}
PARTS = ["열며", "책과 저자", "열 개의 장", "남긴 것", "묻다"]
MUSIC = {"hymn": "bethany", "seed": 12}
ORIG = {"file": "orig.jpg", "fallback": "train", "credit": "Photo: Ian Talmacs / Unsplash"}
CREDITS = {"train": "Ian Talmacs", "deer": "Luke Zhang", "curtain": "Louis Tsai", "openhands": "Andrew Moca", "dunes": "Tim de Groot",
           "candle": "Kabir Tamang", "library": "Peter Herrmann", "crosshill": "Christian Lue", "meadow": "John Cameron",
           "lantern": "Vladimir Fedotov", "stars": "Benjamin Voros", "book": "Sergiu Valenas"}
LONG = {}
CARDS = [
 (1, 'deer', 0, '우리는 하나님을 정말\n목말라하고 있을까?', 'Do we truly thirst for God?', 'q'),
 (2, 'dunes', 0, '그 목마름을 잃어버린 교회를 보며\n한 목사가 작은 책 한 권을 썼다.', 'Seeing a church that had lost that thirst, one pastor wrote a small book.', 'q'),
 (3, 'candle', 0, '하나님에 대해 아는 것과\n하나님을 아는 것은 같은 일일까?', 'Is knowing about God the same as knowing God?', 'q'),
 (4, 'ORIG', 0, '1948년, 시카고에서 텍사스로 가는 밤기차에서 쓴 책', 'Written overnight on a train from Chicago to Texas, 1948', 'book'),
 (5, 'stars', 0, '하나님을 추구함', 'The Pursuit of God  ·  A. W. Tozer', 'title'),
 (6, 'train', 1, 'A. W. 토저는 시카고 남부의 한 교회에서\n30년 넘게 목회했다.', "A. W. Tozer pastored a church on Chicago's South Side for more than thirty years.", 'q'),
 (7, 'library', 1, '신학교에 다닌 적이 없는 독학자였지만\n고전과 신비가들의 글을 깊이 읽었다.', 'Self-taught, he never attended seminary, yet he read the classics and the mystics deeply.', 'q'),
 (8, 'train', 1, '그는 밤새 기차 안에서 글을 썼고\n열차가 텍사스 매캘런에 닿았을 때 초고가 끝나 있었다.', 'He wrote through the night; when the train reached McAllen, Texas, the draft was done.', 'q'),
 (9, 'book', 1, '열 개의 짧은 장이 있고\n장마다 끝에 기도문이 붙어 있다.', 'It has ten short chapters, each ending with a prayer.', 'q'),
 (10, 'lantern', 1, '서문을 쓴 이는 이 책을 머리가 아니라\n마음의 신학이라고 불렀다.', 'Its introducer called it a theology not of the head but of the heart.', 'q'),
 (11, 'lantern', 1, '그는 하나님을 더 깊이 알고 싶어\n목마른 이들을 위해 이 책을 썼다.', 'He wrote it for those who thirst to know God more deeply.', 'q'),
 (12, 'deer', 2, '열 개의 장', 'Ten Chapters', 'label'),
 (13, 'deer', 2, '첫 장은 하나님을 끝까지 따라가는 영혼을 그린다.\n하나님이 먼저 찾으시기에 우리도 그분을 찾는다.', 'The first chapter pictures a soul following hard after God — we seek him because he first sought us.', 'q'),
 (14, 'dunes', 2, '토저는 당시 교회가 교리는 바르게 알면서도\n하나님을 향한 갈망은 잃었다고 진단한다.', 'Tozer saw a church that held right doctrine yet had lost its longing for God.', 'q'),
 (15, 'openhands', 2, "둘째 장은 '아무것도 소유하지 않는 복'.\n우리 마음에는 무엇이든 움켜쥐려는 깊은 뿌리가 있다.", "Chapter two, 'The Blessedness of Possessing Nothing': our hearts are rooted in a habit of grasping.", 'q'),
 (16, 'openhands', 2, '아브라함이 이삭을 내려놓았듯\n모든 것을 하나님께 맡길 때 도리어 모든 것을 얻는다.', 'As Abraham laid down Isaac, we gain everything when we yield everything to God.', 'q'),
 (17, 'meadow', 2, '하나님 한 분을 보물로 가진 사람은\n그분 안에서 모든 것을 가진 사람이다.', 'Whoever has God as treasure has all things in the One.', 'q'),
 (18, 'curtain', 2, "셋째 장은 '휘장을 걷어 냄'.\n성소의 휘장은 찢어졌지만 우리 안의 휘장은 남아 있다.", "Chapter three, 'Removing the Veil': the temple veil was torn, yet a veil remains within us.", 'q'),
 (19, 'curtain', 2, "그 휘장은 '자기'로 짜여 있다.\n자기 사랑, 자기 의, 자기 연민.", 'That veil is woven of self: self-love, self-righteousness, self-pity.', 'q'),
 (20, 'stars', 2, '이어서 하나님을 마음으로 붙잡는 일과\n어디에나 계신 하나님의 임재를 말한다.', 'Then he speaks of apprehending God with the heart, and of his presence everywhere.', 'q'),
 (21, 'meadow', 2, '하나님은 지금도 말씀하시는 분이고\n성경은 그 살아 있는 음성이라고 한다.', 'God is a speaking God, and Scripture is his living voice.', 'q'),
 (22, 'lantern', 2, "믿음은 '영혼의 응시',\n곧 마음의 눈을 하나님께 고정하는 것이다.", "Faith is the gaze of the soul — fixing the heart's eye upon God.", 'q'),
 (23, 'crosshill', 2, '피조물이 창조주를 높이는 제자리로 돌아갈 때\n모든 관계가 바로 선다.', 'When the creature returns to exalting the Creator, every relationship is set right.', 'q'),
 (24, 'meadow', 2, '온유한 사람은 자기를 지키느라 애쓰지 않기에\n참된 쉼을 누린다.', 'The meek, no longer straining to defend themselves, find true rest.', 'q'),
 (25, 'candle', 2, "마지막 장은 '삶의 성례'.\n거룩한 일과 세상 일의 구분이 사라진다.", "The last chapter, 'The Sacrament of Living': the line between sacred and secular disappears.", 'q'),
 (26, 'candle', 2, '설거지도, 일도, 식사도\n하나님 앞에서 하면 모두 예배가 된다.', 'Washing dishes, working, eating — done before God, all become worship.', 'q'),
 (27, 'meadow', 2, '토저에게 신앙은 특별한 순간이 아니라\n하루 전체를 하나님 앞에서 사는 것이다.', 'For Tozer, faith is not a special moment but a whole day lived before God.', 'q'),
 (28, 'train', 3, '이 책이 남긴 것', 'What the Book Leaves Us', 'label'),
 (29, 'book', 3, '지금까지 15개 언어로\n170만 부 가까이 찍혀 나왔다.', 'About 1.7 million copies are in print in fifteen languages.', 'q'),
 (30, 'library', 3, '20세기 복음주의 영성에 깊은 흔적을 남긴\n작은 고전으로 꼽힌다.', 'It is counted a small classic that left a deep mark on 20th-century evangelical spirituality.', 'q'),
 (31, 'dunes', 3, '비판도 있다. 신비주의 전통에 기댄 표현이\n지나치게 주관적이라는 지적이다.', 'Critics say its reliance on mystical language can be too subjective.', 'q'),
 (32, 'curtain', 3, '교회와 공동체보다 개인의 경건에\n무게가 쏠려 있다는 평도 있다.', 'Others note that it weighs personal devotion more than church and community.', 'q'),
 (33, 'crosshill', 3, '그럼에도 이 책은 하나님을 아는 데서 멈추지 말고\n하나님을 갈망하라고 오늘도 부른다.', 'Yet it still calls us not only to know about God, but to long for him.', 'q'),
 (34, 'lantern', 3, '장마다 붙은 짧은 기도문은\n독자를 읽기에서 기도로 이끈다.', 'The short prayer closing each chapter leads the reader from reading into prayer.', 'q'),
 (35, 'deer', 4, '나는 하나님 자신을 원하는가,\n하나님이 주시는 것을 원하는가?', 'Do I want God himself — or what God gives?', 'final'),
 (36, 'openhands', 4, '내가 아직도 움켜쥐고 있는 것은\n무엇일까?', 'What am I still clutching?', 'final'),
 (37, 'stars', 4, '오늘, 하나님을 향한 그 목마름이\n다시 깨어나기를.', 'May that thirst for God awaken in us again today.', 'final'),
 (38, 'book', None, '다음 편  ·  리처드 포스터\n『영적 훈련과 성장』', 'Next  ·  Richard Foster, Celebration of Discipline', 'label'),
]
