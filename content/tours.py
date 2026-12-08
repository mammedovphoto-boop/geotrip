# Туры. Программы по дням — в списке "programs" у каждого тура.

TOURS_PAGE = {
    "ru": {"title": "Маршруты по Грузии — туры GeoTrip", "desc": "Туры по Грузии от 5 до 14 дней: классика «С Востока на Запад» и приключения «Полное погружение» с вертолётом, багги и джипами.",
           "h1": "Маршруты по Грузии", "sub": "Присоединяйтесь к группе или выберите индивидуальное путешествие — по любому из маршрутов.",
           "formats_h": "Как можно поехать",
           "formats": [("В группе", "старт при наборе 6–8 человек, фиксированные даты, компания единомышленников"),
                       ("Индивидуально", "ваши даты и темп, только ваша компания, любые изменения маршрута"),
                       ("Корпоративно", "тимбилдинг, поощрительные поездки и выездные мероприятия под ключ")]},
    "en": {"title": "Georgia tours — GeoTrip", "desc": "Georgia tours from 5 to 14 days: the classic East to West collection and Full Immersion adventures with helicopter flights, buggy rides and jeep safaris.",
           "h1": "Georgia tours", "sub": "Join a small group or travel privately on any of our routes.",
           "formats_h": "How you can travel",
           "formats": [("Small group", "set departure dates, 6–16 like-minded travellers, minimum 6–8 to run"),
                       ("Private", "your dates, your pace and your own company, with any changes you like"),
                       ("Corporate", "team building, incentive trips and off-site events, organised from start to finish")]},
}

INCLUDED = {
    "ru": {"yes": ["Отели с завтраками", "Трансферы и весь транспорт по маршруту", "Гид", "Активности по программе", "Входные билеты в музеи", "Страховка", "Вода и дождевики в дороге", "Wi-Fi в машине"],
           "no": ["Авиабилеты", "Обеды и ужины", "Сувениры и личные расходы"]},
    "en": {"yes": ["Hotels with breakfast", "Airport transfers and all transport", "Professional guide", "All activities in the itinerary", "Museum entrance fees", "Travel insurance", "Drinking water and rain ponchos", "Wi-Fi on board"],
           "no": ["International flights", "Lunches and dinners", "Souvenirs and personal expenses"]},
}

# ЦЕНЫ И ДАТЫ. Заполните — калькулятор на сайте начнёт показывать цену.
# group:   цена за 1 человека в групповом туре, по категории отелей {звёзды: цена в $}
# private: цена за 1 человека в индивидуальном туре {звёзды: {человек: цена в $}}
#          можно указать не все варианты — для остальных сайт предложит узнать цену у менеджера
# dates:   даты групповых заездов, формат "ГГГГ-ММ-ДД"
# Пример:  "group": {3: 690, 4: 820}, "private": {3: {2: 1150, 4: 890}}, "dates": ["2027-05-01", "2027-06-12"]

# plan_ru / plan_en: программа по дням — список словарей {"title": "...", "text": ["абзац", ...], "tags": ["Вертолёт", ...]}
# ПРЕЖНИЕ цены «Полное погружение» (до 08.12.2026) — сайт их больше не берёт, по ним посчитана себестоимость в costs.json.
# Были взяты из таблицы калькуляции (колонка «stoimost»: себестоимость + 50%),
# в долларах США за 1 человека: {звёзды отеля: {число участников: цена}}. Для 13–16 человек берётся цена для 12.
PRICES = {
    "flash": {4: {1: 7110, 2: 3910, 3: 3110, 4: 2550, 5: 2500, 6: 2210, 7: 2140, 8: 1940, 9: 2010, 10: 1900, 11: 1890, 12: 1800}, 5: {1: 7430, 2: 4100, 3: 3340, 4: 2740, 5: 2720, 6: 2400, 7: 2340, 8: 2130, 9: 2220, 10: 2090, 11: 2090, 12: 1990}},
    "wild-west": {4: {1: 11430, 2: 6450, 3: 5330, 4: 4360, 5: 4110, 6: 3670, 7: 3630, 8: 3360, 9: 3330, 10: 3140, 11: 3140, 12: 3000}, 5: {1: 12070, 2: 6820, 3: 5790, 4: 4740, 5: 4540, 6: 4040, 7: 4040, 8: 3730, 9: 3730, 10: 3520, 11: 3540, 12: 3370}},
    "lost-world": {4: {1: 17780, 2: 10120, 3: 8060, 4: 6630, 5: 6470, 6: 6200, 7: 5950, 8: 5460, 9: 5550, 10: 5220, 11: 5390, 12: 5140}, 5: {1: 18200, 2: 10370, 3: 8370, 4: 6880, 5: 6750, 6: 6450, 7: 6230, 8: 5710, 9: 5820, 10: 5470, 11: 5650, 12: 5390}},
    "on-the-edge": {4: {1: 22900, 2: 12620, 3: 9750, 4: 7930, 5: 7510, 6: 7820, 7: 7320, 8: 6680, 9: 6610, 10: 6200, 11: 6660, 12: 6310}, 5: {1: 23220, 2: 12810, 3: 9980, 4: 8120, 5: 7730, 6: 8010, 7: 7530, 8: 6870, 9: 6820, 10: 6390, 11: 6860, 12: 6500}},
    "reboot": {4: {1: 39840, 2: 21420, 3: 16040, 4: 12810, 5: 11680, 6: 13200, 7: 12100, 8: 10950, 9: 10550, 10: 9820, 11: 11040, 12: 10380}, 5: {1: 40420, 2: 21760, 3: 16460, 4: 13150, 5: 12070, 6: 13540, 7: 12480, 8: 11290, 9: 10920, 10: 10160, 11: 11400, 12: 10720}},
}

# stops: города маршрута по порядку (названия из content/towns.py) — по ним рисуется карта
STOPS = {'legend': ['Тбилиси', 'Мцхета', 'Ананури', 'Гудаури', 'Казбеги', 'Ананури', 'Тбилиси', 'Сигнахи', 'Телави', 'Тбилиси'],
    'mountains-to-sea': ['Кутаиси', 'Пещера Прометея', 'Мартвили', 'Зугдиди', 'Местиа', 'Ушгули', 'Местиа', 'Зугдиди', 'Батуми'],
    'six-stories': ['Тбилиси', 'Сигнахи', 'Телави', 'Тбилиси', 'Мцхета', 'Ананури', 'Казбеги', 'Ананури', 'Мцхета', 'Гори', 'Боржоми', 'Ахалцихе', 'Кутаиси', 'Пещера Прометея'],
    'colors-of-the-west': ['Тбилиси', 'Боржоми', 'Ахалцихе', 'Кутаиси', 'Пещера Прометея', 'Амбролаури', 'Цхалтубо', 'Мартвили', 'Зугдиди', 'Местиа', 'Зугдиди', 'Батуми'],
    'all-georgia': ['Тбилиси', 'Сигнахи', 'Телави', 'Тбилиси', 'Мцхета', 'Ананури', 'Казбеги', 'Ананури', 'Мцхета', 'Боржоми', 'Вардзия', 'Ахалцихе', 'Кутаиси', 'Пещера Прометея', 'Мартвили', 'Зугдиди', 'Местиа', 'Зугдиди', 'Батуми'],
    'flash': ['Тбилиси', 'Давид-Гареджи', 'Сигнахи', 'Кварели', 'Телави', 'Тбилиси'],
    'wild-west': ['Тбилиси', 'Мцхета', 'Уплисцихе', 'Гори', 'Бакуриани', 'Боржоми', 'Ахалцихе', 'Вардзия', 'Ахалцихе', 'Кутаиси', 'Пещера Прометея', 'Мартвили', 'Батуми'],
    'lost-world': ['Тбилиси', 'Ананури', 'Казбеги', 'Ананури', 'Шатили', 'Ананури', 'Телави', 'Кварели', 'Сигнахи', 'Давид-Гареджи', 'Тбилиси'],
    'on-the-edge': ['Тбилиси', 'Мцхета', 'Ананури', 'Казбеги', 'Ананури', 'Телави', 'Омало', 'Кварели', 'Сигнахи', 'Давид-Гареджи', 'Тбилиси'],
    'reboot': ['Тбилиси', 'Сигнахи', 'Телави', 'Омало', 'Телави', 'Ананури', 'Казбеги', 'Ананури', 'Мцхета', 'Боржоми', 'Вардзия', 'Ахалцихе', 'Кутаиси', 'Пещера Прометея', 'Мартвили', 'Батуми']}

# Цены по умолчанию — из content/prices.json (себестоимость content/costs.json + наценка; пересчёт: node tools/prices.mjs).
# На сайте поверх них работают цены из админки office/prices.html (через /api/prices).
import json as _json, os as _os
_PJ = _json.load(open(_os.path.join(_os.path.dirname(__file__), "prices.json"), encoding="utf-8"))
_ik = lambda d: {int(k): (_ik(v) if isinstance(v, dict) else v) for k, v in d.items()}

def program(slug, days, ru, en, img, acts_ru=(), acts_en=(), group=None, private=None, dates=None, layer=None, plan_ru=None, plan_en=None):
    return {"slug": slug, "days": days, "img": img, "layer": layer, "stops": STOPS.get(slug, []),
            "ru": {"name": ru, "acts": list(acts_ru), "plan": plan_ru or []}, "en": {"name": en, "acts": list(acts_en), "plan": plan_en or []},
            "group": group or _ik(_PJ["group"].get(slug, {})), "private": private or _ik(_PJ["private"].get(slug, {})), "dates": dates or []}

B_RU, B_EN = "Багги", "Buggy rides"
H_RU, H_EN = "Вертолёт", "Helicopter flight"
J_RU, J_EN = "Джипы", "Jeep safari"
A_RU, A_EN = "Воздушный шар", "Hot-air balloon"

TOURS = [
    {
        "slug": "east-to-west", "img": "t-katskhi", "stars": [3, 4, 5], "art": "main_art1", "iso": "art-1",
        "map": {"ru": "map-ru_standart", "en": "map-en_standart"},
        "ru": {"name": "С Востока на Запад", "short": "Маршруты по всей Грузии — от Тбилиси и Кахетии до Сванетии и моря. Присоединяйтесь к группе или путешествуйте индивидуально.",
               "chips": ["5–14 дней", "группа или индивидуально", "отели 3★–5★"],
               "intro": ["Пять маршрутов, чтобы познакомиться с Грузией: короткий на 5 дней и большие путешествия до 14 дней через всю страну.",
                         "В групповом туре вы едете на фиксированные даты в компании 6–16 человек. В индивидуальном вас сопровождают личный водитель и гид — или вы получаете автомобиль с картой маршрута и едете сами."],
               "facts": [("Длительность", "5, 8, 11 или 14 дней"), ("Формат", "группа или индивидуально"), ("Отели", "3★, 4★ или 5★"), ("Группа", "6–16 человек"), ("Бронирование", "предоплата 30%")]},
        "en": {"name": "East to West", "short": "Journeys across the whole country, from Tbilisi and the vineyards of Kakheti to the mountains of Svaneti and the Black Sea. Join a group or travel privately.",
               "chips": ["5–14 days", "group or private", "3–5★ hotels"],
               "intro": ["Five routes to get to know Georgia, from a 5-day taster to a 14-day journey across the whole country.",
                         "Group tours run on set dates for 6–16 travellers. On a private tour you have your own driver and guide, or you can take a car with a route map and drive yourself."],
               "facts": [("Duration", "5, 8, 11 or 14 days"), ("Format", "group or private"), ("Hotels", "3★, 4★ or 5★"), ("Group", "6–16 people"), ("Booking", "30% deposit")]},
        "programs": [
            program("legend", 5, "Легенда", "The Legend", "g-ushguli-2", layer="day-5"),
            program("mountains-to-sea", 8, "С гор к морю", "Mountains to the Sea", "h-sea", layer="day-8_1"),
            program("six-stories", 8, "Шесть историй Грузии", "Six Tales of Georgia", "h-vineyard", layer="day-8_2"),
            program("colors-of-the-west", 11, "Краски Запада", "Colours of the West", "h-bridge", layer="day-11"),
            program("all-georgia", 14, "Вся Грузия", "Grand Tour of Georgia", "h-kazbegi", layer="day-14"),
        ],
    },
    {
        "slug": "full-immersion", "img": "g-buggy-1", "stars": [4, 5], "art": "main_art2", "iso": "art-2",
        "map": {"ru": "map-ru_vip", "en": "map-en_vip"},
        "ru": {"name": "Полное погружение", "short": "Для тех, кто хочет взять от жизни всё: вертолёт, багги и джипы. Присоединяйся к банде или выбери своё приключение.",
               "chips": ["5–14 дней", "группа или индивидуально", "отели 4★–5★"],
               "intro": ["Пять приключенческих маршрутов: перевалы на багги, полёты на вертолёте между вершинами, джипы по пустыне и виноградные долины Кахетии.",
                         "Едете с группой на фиксированные даты или собираете индивидуальное приключение для своей компании."],
               "facts": [("Длительность", "5, 10 или 14 дней"), ("Формат", "группа или индивидуально"), ("Отели", "4★ или 5★"), ("Группа", "6–16 человек"), ("Бронирование", "предоплата 30%")]},
        "en": {"name": "Full Immersion", "short": "For travellers who want it all: helicopter flights, buggy rides and jeep safaris. Join the crew or create your own adventure.",
               "chips": ["5–14 days", "group or private", "4–5★ hotels"],
               "intro": ["Five adventure routes: buggy rides over mountain passes, helicopter flights between the peaks, jeep safaris across the semi-desert and the vineyards of the Alazani Valley.",
                         "Travel with a group on set dates, or plan a private adventure for your own crew."],
               "facts": [("Duration", "5, 10 or 14 days"), ("Format", "group or private"), ("Hotels", "4★ or 5★"), ("Group", "6–16 people"), ("Booking", "30% deposit")]},
        "programs": [
            program("flash", 5, "Вспышка", "Spark", "h-vineyard", (B_RU,), (B_EN,), layer="day-5"),
            program("wild-west", 10, "Дикий Запад", "Wild West", "g-pass-1", layer="day-10_1"),
            program("lost-world", 10, "Затерянный мир", "Lost World", "g-mutso-2", (B_RU, H_RU, J_RU), (B_EN, H_EN, J_EN), layer="day-10_2"),
            program("on-the-edge", 10, "На грани", "On the Edge", "n-heli", (B_RU, H_RU, J_RU), (B_EN, H_EN, J_EN), layer="day-10_3"),
            program("reboot", 14, "Перезагрузка", "Reboot", "g-ushba-1", (B_RU, H_RU, J_RU), (B_EN, H_EN, J_EN), layer="day-14"),
        ],
    },
]

# МЕСТА ДЛЯ СВОЕГО МАРШРУТА (индивидуальный тур): регионы и города из content/towns.py
PLACES = [
    (("Тбилиси и окрестности", "Tbilisi and around", "تبليسي وضواحيها"), ["Тбилиси", "Мцхета", "Давид-Гареджи", "Гори", "Уплисцихе"]),
    (("Кахетия — вино", "Kakheti wine region", "كاخيتي، أرض الكروم"), ["Сигнахи", "Телави", "Цинандали", "Кварели", "Лагодехи"]),
    (("Горы Востока", "Eastern mountains", "جبال الشرق"), ["Ананури", "Гудаури", "Казбеги", "Шатили", "Омало"]),
    (("Юг и курорты", "The south and spas", "الجنوب والمنتجعات"), ["Боржоми", "Бакуриани", "Ахалцихе", "Вардзия"]),
    (("Имерети и Рача", "Imereti and Racha", "إيميريتي وراتشا"), ["Кутаиси", "Пещера Прометея", "Мартвили", "Кацхи", "Амбролаури", "Шови"]),
    (("Сванетия", "Svaneti", "سفانيتي"), ["Местиа", "Ушгули", "Зугдиди"]),
    (("Море", "Black Sea coast", "ساحل البحر الأسود"), ["Батуми", "Кобулети", "Анаклия"]),
]
AIRPORTS = ["Тбилиси", "Кутаиси", "Батуми"]

# ---------------- Арабская версия ----------------
TOURS_PAGE["ar"] = {"title": "رحلات في جورجيا | GeoTrip",
    "desc": "رحلات في جورجيا مدتها من 5 إلى 14 يومًا: مجموعة «من الشرق إلى الغرب» الكلاسيكية ومغامرات «الانغماس الكامل» مع رحلات بالمروحية وجولات بعربات البقي ورحلات سفاري بسيارات الجيب.",
    "h1": "رحلات في جورجيا", "sub": "انضم إلى مجموعة صغيرة أو سافر في رحلة خاصة على أي من مساراتنا.",
    "formats_h": "كيف يمكنك السفر",
    "formats": [("ضمن مجموعة صغيرة", "مواعيد انطلاق محددة، ومن 6 إلى 16 مسافرًا يشاركونك الاهتمامات، وتنطلق الرحلة عند اكتمال 6 إلى 8 مسافرين"),
                ("رحلة خاصة", "تواريخك وإيقاعك ورفاقك فقط، مع إمكانية إجراء أي تعديلات تريدها"),
                ("رحلات الشركات", "أنشطة بناء الفريق ورحلات التحفيز والفعاليات خارج المكتب، ننظِّمها من البداية إلى النهاية")]}

INCLUDED["ar"] = {"yes": ["الفنادق مع وجبة الإفطار", "التنقل من المطار وإليه وجميع المواصلات", "مرشد محترف", "جميع الأنشطة المدرجة في البرنامج", "رسوم دخول المتاحف", "تأمين السفر", "مياه الشرب ومعاطف المطر", "شبكة Wi-Fi في السيارة"],
                  "no": ["تذاكر الطيران الدولية", "وجبتا الغداء والعشاء", "الهدايا التذكارية والنفقات الشخصية"]}

_AR_ACTS = {B_RU: "جولات بعربات البقي", H_RU: "رحلة بالمروحية", J_RU: "سفاري بسيارات الجيب", A_RU: "منطاد الهواء الساخن"}
_AR_NAMES = {"legend": "الأسطورة", "mountains-to-sea": "من الجبال إلى البحر", "six-stories": "ست حكايات من جورجيا",
             "colors-of-the-west": "ألوان الغرب", "all-georgia": "جولة جورجيا الكبرى", "flash": "الشرارة",
             "wild-west": "الغرب البري", "lost-world": "العالم المفقود", "on-the-edge": "على الحافة", "reboot": "انطلاقة جديدة"}

TOURS[0]["map"]["ar"] = TOURS[0]["map"]["en"]
TOURS[1]["map"]["ar"] = TOURS[1]["map"]["en"]
TOURS[0]["ar"] = {"name": "من الشرق إلى الغرب",
    "short": "رحلات تجوب البلاد كلها، من تبليسي وكروم كاخيتي إلى جبال سفانيتي والبحر الأسود. انضم إلى مجموعة أو سافر في رحلة خاصة.",
    "chips": ["من 5 إلى 14 يومًا", "رحلة جماعية أو خاصة", "فنادق من 3 إلى 5 نجوم"],
    "intro": ["خمسة مسارات للتعرُّف إلى جورجيا، من رحلة تمهيدية مدتها 5 أيام إلى رحلة مدتها 14 يومًا تجوب البلاد كلها.",
              "تنطلق الرحلات الجماعية في مواعيد محددة لمجموعات تضم من 6 إلى 16 مسافرًا. أما في الرحلة الخاصة فيرافقك سائق ومرشد خاصّان بك، أو يمكنك استلام سيارة مع خريطة المسار والقيادة بنفسك."],
    "facts": [("المدة", "5 أو 8 أو 11 أو 14 يومًا"), ("نوع الرحلة", "جماعية أو خاصة"), ("الفنادق", "3★ أو 4★ أو 5★"), ("المجموعة", "من 6 إلى 16 شخصًا"), ("الحجز", "دفعة مقدمة بنسبة 30%")]}
TOURS[1]["ar"] = {"name": "الانغماس الكامل",
    "short": "للمسافرين الذين يريدون كل شيء: رحلات بالمروحية، وجولات بعربات البقي، ورحلات سفاري بسيارات الجيب. انضم إلى الفريق أو صمِّم مغامرتك الخاصة.",
    "chips": ["من 5 إلى 14 يومًا", "رحلة جماعية أو خاصة", "فنادق 4 أو 5 نجوم"],
    "intro": ["خمسة مسارات للمغامرة: جولات بعربات البقي عبر الممرات الجبلية، ورحلات بالمروحية بين القمم، ورحلات سفاري بسيارات الجيب عبر الأراضي شبه الصحراوية، وكروم وادي ألازاني.",
              "سافر مع مجموعة في مواعيد محددة، أو خطِّط لمغامرة خاصة لك ولرفاقك."],
    "facts": [("المدة", "5 أو 10 أو 14 يومًا"), ("نوع الرحلة", "جماعية أو خاصة"), ("الفنادق", "4★ أو 5★"), ("المجموعة", "من 6 إلى 16 شخصًا"), ("الحجز", "دفعة مقدمة بنسبة 30%")]}
for _t in TOURS:
    for _p in _t["programs"]:
        _p["ar"] = {"name": _AR_NAMES[_p["slug"]], "acts": [_AR_ACTS[a] for a in _p["ru"]["acts"]], "plan": []}

# ---------------- Редакция «Экспедиции»: Классик / Приключение / Свой маршрут ----------------
REGION = {"legend": "east", "flash": "east", "lost-world": "east", "on-the-edge": "east",
          "wild-west": "center",
          "mountains-to-sea": "west", "colors-of-the-west": "west",
          "six-stories": "center", "all-georgia": "all", "reboot": "all"}
REGIONS = {"ru": {"east": "Восток", "center": "Центр", "west": "Запад", "all": "Вся Грузия"},
           "en": {"east": "East", "center": "Centre", "west": "West", "all": "All Georgia"},
           "ar": {"east": "الشرق", "center": "الوسط", "west": "الغرب", "all": "جورجيا كلها"}}
REGION_TXT = {"ru": {"east": "Кахетия, Казбеги, Тушетия, Хевсурети", "center": "Боржоми, Вардзия, Имерети", "west": "Сванетия, Мегрелия, море", "all": "от Кахетии до моря"},
              "en": {"east": "Kakheti, Kazbegi, Tusheti, Khevsureti", "center": "Borjomi, Vardzia, Imereti", "west": "Svaneti, Samegrelo, the sea", "all": "from Kakheti to the sea"},
              "ar": {"east": "كاخيتي وكازبيغي وتوشيتي وخيفسوريتي", "center": "بورجومي وفاردزيا وإيميريتي", "west": "سفانيتي وساميغريلو والبحر", "all": "من كاخيتي إلى البحر"}}
for _t in TOURS:
    for _p in _t["programs"]:
        _p["region"] = REGION[_p["slug"]]

TOURS[0]["ru"].update({"name": "Классик",
    "short": "Вас везёт и всё показывает микроавтобус с ведущим экспедиции. Вы выбираете только, в каком отеле жить: 3★, 4★ или 5★ — и сколько номеров.",
    "chips": ["5–14 дней", "Восток · Центр · Запад", "отели 3★–5★"],
    "intro": ["Спокойное путешествие по Грузии: удобный микроавтобус, ведущий экспедиции рядом, лучшие места без спешки.",
              "Выберите направление — Восток, Центр, Запад или всю страну — и уровень отелей. Каждый вечер вы получаете короткий фильм о прожитом дне."],
    "facts": [("Длительность", "5, 8, 11 или 14 дней"), ("Транспорт", "микроавтобус"), ("Отели", "3★, 4★ или 5★ — на выбор"), ("Группа", "до 16 человек или только ваша компания"), ("Каждый вечер", "фильм дня в WhatsApp")]})
TOURS[0]["en"].update({"name": "Classic",
    "short": "A minibus and your expedition host take you everywhere and show you everything. You only choose the hotels — 3★, 4★ or 5★ — and how many rooms.",
    "chips": ["5–14 days", "East · Centre · West", "3–5★ hotels"],
    "intro": ["An unhurried journey through Georgia: a comfortable minibus, your expedition host beside you, the finest places without the rush.",
              "Choose a direction — East, Centre, West or the whole country — and your hotel level. Every evening you receive a short film of the day you lived."],
    "facts": [("Duration", "5, 8, 11 or 14 days"), ("Transport", "minibus"), ("Hotels", "3★, 4★ or 5★ — your choice"), ("Group", "up to 16, or just your company"), ("Every evening", "film of the day on WhatsApp")]})
TOURS[0]["ar"].update({"name": "الكلاسيكية",
    "short": "حافلة صغيرة ومضيف الرحلة يأخذانك إلى كل مكان ويُريانك كل شيء. أنت تختار الفندق فقط: 3★ أو 4★ أو 5★ — وعدد الغرف.",
    "chips": ["من 5 إلى 14 يومًا", "الشرق · الوسط · الغرب", "فنادق من 3 إلى 5 نجوم"],
    "intro": ["رحلة هادئة عبر جورجيا: حافلة صغيرة مريحة، ومضيف الرحلة إلى جانبك، وأجمل الأماكن دون عجلة.",
              "اختر الاتجاه — الشرق أو الوسط أو الغرب أو البلاد كلها — ومستوى الفنادق. وفي كل مساء يصلك فيلم قصير عن يومك."],
    "facts": [("المدة", "5 أو 8 أو 11 أو 14 يومًا"), ("المواصلات", "حافلة صغيرة"), ("الفنادق", "3★ أو 4★ أو 5★ حسب اختيارك"), ("المجموعة", "حتى 16 شخصًا أو رفاقك فقط"), ("كل مساء", "فيلم اليوم عبر واتساب")]})

TOURS[1]["ru"].update({"name": "Приключение",
    "short": "Джипы, багги, вертолёт, гидроциклы, яхты, а зимой снегоходы. Лагерь там, где нет отелей, полевая баня и фильм о каждом дне.",
    "chips": ["5–14 дней", "Восток · Центр · Запад", "лагерь и отели 4★–5★"],
    "intro": ["Грузия, до которой не доезжают автобусы: перевалы на багги и джипах, полёт между вершинами, море на яхте и гидроцикле.",
              "Там, где нет отелей, мы ставим лагерь для вашей компании — палатки, полевая баня, свой Starlink. Каждый вечер — смонтированный фильм дня, в конце — премьера фильма о всей экспедиции. Свои пожелания можно добавить к любому маршруту."],
    "facts": [("Длительность", "5, 10 или 14 дней"), ("Транспорт", "джипы, багги, вертолёт, вода"), ("Ночлег", "отели 4★–5★ и лагерь"), ("Группа", "до 16 человек; лагерь — до 20 для одной компании"), ("Связь", "свой Starlink везде")]})
TOURS[1]["en"].update({"name": "Adventure",
    "short": "Jeeps, buggies, a helicopter, jet skis, yachts — and snowmobiles in winter. A camp where there are no hotels, a field banya and a film of every day.",
    "chips": ["5–14 days", "East · Centre · West", "camp and 4–5★ hotels"],
    "intro": ["The Georgia no coach ever reaches: mountain passes by buggy and jeep, a flight between the peaks, the sea by yacht and jet ski.",
              "Where there are no hotels we pitch a camp just for your company — tents, a field banya, our own Starlink. Every evening an edited film of the day, and at the end a premiere of the whole expedition. Add your own wishes to any route."],
    "facts": [("Duration", "5, 10 or 14 days"), ("Transport", "jeeps, buggies, helicopter, water"), ("Stay", "4–5★ hotels and camp"), ("Group", "up to 16; camp up to 20 for one company"), ("Connection", "our own Starlink everywhere")]})
TOURS[1]["ar"].update({"name": "المغامرة",
    "short": "سيارات جيب وعربات بقي ومروحية ودراجات مائية ويخوت — وعربات ثلج في الشتاء. مخيّم حيث لا فنادق، وحمّام ميداني، وفيلم عن كل يوم.",
    "chips": ["من 5 إلى 14 يومًا", "الشرق · الوسط · الغرب", "مخيّم وفنادق 4–5★"],
    "intro": ["جورجيا التي لا تصلها الحافلات: ممرات جبلية بعربات البقي والجيب، وتحليق بين القمم، والبحر على متن يخت ودراجة مائية.",
              "حيث لا توجد فنادق ننصب مخيّمًا لرفاقك وحدهم — خيام وحمّام ميداني وStarlink خاص بنا. كل مساء فيلم اليوم بعد المونتاج، وفي النهاية عرض أول لفيلم الرحلة كلها. ويمكنك إضافة رغباتك إلى أي مسار."],
    "facts": [("المدة", "5 أو 10 أو 14 يومًا"), ("المواصلات", "جيب وبقي ومروحية ورحلات مائية"), ("الإقامة", "فنادق 4–5★ ومخيّم"), ("المجموعة", "حتى 16؛ المخيّم حتى 20 لرفقة واحدة"), ("الاتصال", "Starlink خاص بنا في كل مكان")]})

TOURS_PAGE["ru"].update({"title": "Маршруты по Грузии — Классик, Приключение, Свой маршрут | GeoTrip",
    "desc": "Частные экспедиции по Грузии: Классик на микроавтобусе, Приключение с джипами, багги и вертолётом, или свой маршрут. Фильм о каждом дне.",
    "sub": "Выберите, как увидеть Грузию. В любом формате — ведущий экспедиции рядом и фильм о каждом дне.",
    "formats": [("Группа", "до 16 человек на фиксированные даты"), ("Только ваша компания", "ваши даты и темп; лагерь до 20 человек"), ("Корпоративно", "выездные экспедиции для команды под ключ")]})
TOURS_PAGE["en"].update({"title": "Georgia routes — Classic, Adventure, Your own route | GeoTrip",
    "desc": "Private expeditions in Georgia: Classic by minibus, Adventure with jeeps, buggies and a helicopter, or your own route. A film of every day.",
    "sub": "Choose how you want to see Georgia. Whichever you pick, your expedition host is beside you and every day becomes a film.",
    "formats": [("Group", "up to 16 people on set dates"), ("Only your company", "your dates and pace; camp for up to 20"), ("Corporate", "team expeditions, organised end to end")]})
TOURS_PAGE["ar"].update({"title": "مسارات في جورجيا — الكلاسيكية والمغامرة ومسارك الخاص | GeoTrip",
    "desc": "رحلات استكشافية خاصة في جورجيا: الكلاسيكية بحافلة صغيرة، والمغامرة بالجيب والبقي والمروحية، أو مسارك الخاص. فيلم عن كل يوم.",
    "sub": "اختر الطريقة التي تريد أن ترى بها جورجيا. أيًّا كان اختيارك، فمضيف الرحلة إلى جانبك وكل يوم يصبح فيلمًا.",
    "formats": [("مجموعة", "حتى 16 شخصًا في مواعيد محددة"), ("رفاقك فقط", "تواريخك وإيقاعك؛ مخيّم حتى 20 شخصًا"), ("الشركات", "رحلات استكشافية للفرق من البداية إلى النهاية")]})
