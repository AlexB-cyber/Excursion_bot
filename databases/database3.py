from numbers import Real

from sqlalchemy.dialects.mysql import BIGINT
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, select, Float, DateTime, text
from sqlalchemy.orm import declarative_base
import asyncio
import psycopg2

password = 'AlXbko52'
DATABASE_URL = f"postgresql+asyncpg://postgres:{password}@localhost/database_bot_island"

async_engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    pool_size=10,
    max_overflow=20,
)

Base = declarative_base()

async_session = sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)

#TODO: ВЫНЕСТИ В ОТДЕЛЬНЫЙ ФАЙЛ КОРТЕЖИ!!!

image_names = [
    "3d_postcard.png", "aroma_candle.png", "bottle.png", "bottle_2.png", "bottle_3.png", "bottle_postcard.png", "commandants_house.png", "chair_postcard.png", "commandants_house_2.png",
    "commandants_house_3.png", "exhibit.png", "forge.png", "forge_2.png", "forge_3.png", "garden_alley.png", "garden_alley_2.png", "garden_alley_3.png", "grass_garden.png",
    "grass_garden_2.png", "grass_garden_3.png", "green_postcard.png", "green_vertical_postcard.png", "island_view.png", "island_view_fall.png", "island_view_night.png",
    "lake_postcard.png", "letter_postcard.png", "pavilion.png", "pavilion_2.png", "pavilion_3.png", "pencil_postcard.png", "petank.png", "petank_2.png",
    "petank_3.png", "pink_postcard.png", "playground.png", "playground_2.png", "playground_3.png", "red_postcard.png", "scene.png",
    "scene_2.png", "scene_3.png", "seagull.png", "ship.png", "ship_2.png", "ship_3.png", "constructor_toy.png", "streetball.png",
    "streetball_2.png", "streetball_3.png", "sweater.png", "sweater_black.png", "ticket.png", "tic_tac_toe.png", "tshirt.png", "tubes.png", "twelve_house.png", "twelve_house_2.png",
    "twelve_house_3.png"
]

buildings_list = [
    ("forge", "Старинное здание кузнечных мастерских. Сегодня это пространство для лекций, мастер-классов и арт-проектов. Дух прошлого здесь живет в каждом кирпиче"),
    ("commandants_house", "Бывшее административное здание, а теперь — площадка для образовательных центров и культурных событий. Обратите внимание на его строгий классический фасад"),
    ("bottle", "Здание бывшей тюрьмы — сердце гастрономии и моды. Здесь вы найдете рестораны, дизайн-маркеты и уютные лаунж-зоны"),
    ("twelve_house", "Бывшие склады, ставшие местом для цифровых выставок, завораживающих дух. А еще — здесь сохранились исторические интерьеры, которые стоит увидеть")
]

question_list = [
    ("Каким стилем вдохновлен интерьер Кузни?", 2, "forge", "forge_2"),
    ("Чем можно заняться в Кузне?", 4, "forge", "forge_3"),
    ("Что располагалось в Доме коменданта в советский период?", 2, "commandants_house", "commandants_house_2"),
    ("Дом коменданта долгое время не причислялся к ансамблю острова, почему?", 4, "commandants_house", "commandants_house_3"),
    ("Чему посвящен первый этаж Бутылки?", 2, "bottle", "bottle_2"),
    ("По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?", 1, "bottle", "bottle_3"),
    ("Какой выставки никогда не было в Цифергаузе в Доме 12?", 2, "twelve_house", "twelve_house_2"),
    ("К какой выставке относится этот экспонат?", 2, "twelve_house", "exhibit")
]
answer_list = [
    ["Квартиры раннего советского времени", "Каким стилем вдохновлен интерьер Кузни?"],
    ["Петербургские квартиры начала ХХ века", "Каким стилем вдохновлен интерьер Кузни?"],
    ["Европейские дома ХIX века", "Каким стилем вдохновлен интерьер Кузни?"],
    ["Средневековыми тавернами", "Каким стилем вдохновлен интерьер Кузни?"],

    ("Пообедать в ресторане", "Чем можно заняться в Кузне?"),
    ("Отлично провести время в клубе", "Чем можно заняться в Кузне?"),
    ("Работать и организовывать встречи", "Чем можно заняться в Кузне?"),
    ("Все сразу", "Чем можно заняться в Кузне?"),

    ("Ничего, дом пустовал", "Что располагалось в Доме коменданта в советский период?"),
    ("Радиостанция", "Что располагалось в Доме коменданта в советский период?"),
    ("Контора морских ведомств", "Что располагалось в Доме коменданта в советский период?"),
    ("Увеселительные заведения", "Что располагалось в Доме коменданта в советский период?"),

    ("Он долгое время не был достроен", "Дом коменданта долгое время не причислялся к ансамблю острова, почему?"),
    ("Он считался несчастливым зданием", "Дом коменданта долгое время не причислялся к ансамблю острова, почему?"),
    ("Слишком отличался по стилю от остальных", "Дом коменданта долгое время не причислялся к ансамблю острова, почему?"),
    ("Он был просто домом семьи коменданта", "Дом коменданта долгое время не причислялся к ансамблю острова, почему?"),

    ("Литературе и искусству", "Чему посвящен первый этаж Бутылки?"),
    ("Гастрономии", "Чему посвящен первый этаж Бутылки?"),
    ("Спорту и уходу за собой", "Чему посвящен первый этаж Бутылки?"),
    ("Музыке", "Чему посвящен первый этаж Бутылки?"),

    ("'Не лезь в бутылку'", "По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?"),
    ("'Истина в вине'", "По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?"),
    ("'Вино — это поэзия в бутылках'", "По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?"),
    ("'Смерть в бутылку не заткнешь'", "По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?"),

    ("'Был только снег'", "Какой выставки никогда не было в Цифергаузе в Доме 12?"),
    ("'Техника: от колеса до искусственного интеллекта'", "Какой выставки никогда не было в Цифергаузе в Доме 12?"),
    ("'Эволюция'", "Какой выставки никогда не было в Цифергаузе в Доме 12?"),
    ("'Сады'", "Какой выставки никогда не было в Цифергаузе в Доме 12?"),

    ("'Моей матерью был компьютер'", "К какой выставке относится этот экспонат?"),
    ("'Мой друг нейросеть: признание архитектора'", "К какой выставке относится этот экспонат?"),
    ("'Сады'", "К какой выставке относится этот экспонат?"),
    ("'Эволюция'", "К какой выставке относится этот экспонат?")

]

landmarks_list = [
    (
        "Площадка для петанка",
        "Пройдем немного вперед, а затем повернем направо. Обратив взор в сторону Адмиралтейского канала, увидим небольшие площадки с песком. \n "
        "Это площадки для петанка. Петанк — это популярная игра, в которую играют металлическими шарами, стараясь максимально приблизить их к маленькому деревянному шарику — кошонету. "
        "Правила просты: игроки по очереди бросают свои шары, а побеждает тот, чьи шары окажутся ближе всего к кошонету. \n"
        "К нам этот вид спорта пришел из Франции, где он является неотъемлемой частью культуры",
        "petank"
    ),
    (
        "Павильон",
        "Направимся вперед. Оказавшись около высокого здания, напоминающего Колизей, повернем налево на узенькую дорожку." 
        "Увидев небольшое здание (Кузню), вновь повернем налево \n"
        "Вскоре перед вашими глазами окажется одноэтажное деревянное здание. Мы на месте, Добро пожаловать в Павильон!" 
        "Это место для проведения выставок, лекций, образовательных программ. На данный момент там расположена выставка, организованная вместе с петербургскими галереями",
        "pavilion"
    ),
    (
        "Травяной сад",
        "Перед зданием «Кузни» обустроен большой травяной сад, который отделяет террасу для отдыха от шумной детской площадки."
        "В 2018 году сад обновили в стиле New Perennials («Новые многолетники») — это естественного вида цветники, состоящие из различных злаков и многолетников из разных частей света. Растения в них сажают большими группами с учётом сроков цветения и пиков декоративности. "
        "Важной для цветника является приспособленность растений к климатическим условиям территории. В основе травяного сада Новой Голландии — шалфей дубравный, прорезающий цветник яркими сиреневыми полосами."
        "Отдельные многолетники создают эффектные цветовые акценты, сменяющие друг друга в течение сезона. Благодаря этому облик сада постоянно меняется — вернувшись через месяц, вы можете его не узнать. В 2019 году в травяному саду появились луковичные — более десяти сортов тюльпанов, рябчиков, нарциссов и других цветов.",
        "grass_garden"
    ),
    (
        "Детская площадка 'Фрегат'",
        "Вернувшись к 'Кузне', пройдем по тропинке к расположенному неподалеку пруду. \n"
        "Уже отсюда нам будет виден величественное деревянное судно - 'Фрегат' "
        "Детская площадка состоит из множества разных препятствий, для преодоления которых потребуются навыки лазания, балансирования, ориентации в замкнутых пространствах. "
        "Площадка продумана и спроектирована так, чтобы на ней было комфортно сразу многим посетителям, а родители юных пиратов могли о них не волноваться",
        "ship"
    ),
    (
        "Детская площадка для малышей",
        "На 'Новой Голландии' должно быть комфортно всем, поэтому по соседству с 'Фрегатом' расположена еще одна детская площадка, предназначенная для самых маленьких посетителей. "
        "Здесь есть все, чтобы дети не заскучали ни на секунду. Родители могут следить за своими детьми со скамеечек, расположенных по периметру площадки, но и эта площадка максимальна безопасна",
        "playground"
    ),
    (
        "Садовая аллея",
        "Пройдя чуть вперед к 'Дому 12' увидим небольшую посадку деревьев. Это новая достопримечательность острова - Садовая аллея"
        "В новой части парка, открытой летом 2020 года, появилась Садовая аллея. Вдоль «Дома 12», бывшего корпуса лесных складов, высажено 119 ирг Ламарка, 26 яблонь, самые разные кустарники и многолетники: гортензия, магония, рябинник, спирея, дерен, ива, калина, астильба, шалфей и другие. "
        "Так же, как Липовая аллея и Травяной сад, Садовая аллея меняет цветовые акценты от сезона к сезону.",
        "garden_alley"
    ),
    (
        "Сцена",
        "Обойдем пруд кругом к 'Дому 12', увидим деревянное сооружение - 'Сцену'. Павильон сцены – самое высокое сооружение в ансамбле временных построек парка. \n "
        "Так же, как и все павильоны парка, сцена облицована лиственницей, обработанной по уникальной технолгии. Для этого деревянную доску сначала обжигают, а затем затирают маслом и тонируют в желаемый цвет. \n"
        "На сцене Новой Голландии проходят музыкальные выступления групп и оркестров, театральные постановки, перформансы и летние кинопоказы на большом экране. ",
        "scene"
    ),
    (
        "Площадка для стритбола",
        "Пройдя дальше ко входу в 'Дом 12', увидим еще одну достопримечательность острова - площадку для стритбола. Даже она выполенена в своем индивидуальном стиле. "
        "Покрытие стритбольной площадки в виде геометрических фигур и цветовых вариаций оформил Алексей Лука. "
        "При оформлении были использованы элементы, цвета и образы старого Петербурга - дворы-колодцы, гранитные набережные, кирпичные склады, поэтому площадка вписывается в общий стиль так органично",
        "streetball"
    )
]
type_list = ["clothes",  "souvenirs", "stickers", "postcards", "accessories"]

products_list = [
    ("Плед для пикника «Крестики-нолики»", f"Лёгкий и компактный плед для пикника из влагостойкой ткани, выпущенный совместно с брендом «Время Перемен». Складывается в карман, который можно подвесить за карабин. В центре пледа — нанесённое шелкографией поле для игры в крестики-нолики. Размер 135 х 100 см. Сделано в Санкт-Петербурге.", 1790, None, "souvenirs", "tic_tac_toe"),
    ("Плед для пикника «Чайка»", f"Лёгкий и компактный плед для пикника из влагостойкой ткани, выпущенный совместно с брендом «Время Перемен». Складывается в карман, который можно подвесить за карабин. В углу пледа — нанесённый шелкографией «сюрприз» от пролетавшей чайки. Размер 170 х 125 см. Сделано в Санкт-Петербурге.", 1990, None, "souvenirs", "seagull"),
    ("Сборная модель «Фрегат»", "Деревянная сборная модель детской площадки «Фрегат». Собирается без клея и инструментов. Можно красить акриловыми красками. Уровень сложности: низкий. Материал: берёзовая фанера. Сделано в России.", 800, None, "souvenirs", "constructor_toy"),
    ("Аромо-свеча №6", "Ароматическая свеча. \nВерх: сосновая хвоя, мята. Середина: кипарис, лимон. \nБаза: мох, мускус, сандаловое дерево, кедр. Время горения 50 часов. Сделано в России ограниченным тиражом.", 3500, None, "souvenirs", "aroma_candle"),
    ("Многоразовые трубочки", "2 прямых и 2 изогнутых многоразовых трубочки из ударо- и жаропрочного стекла с ёршиком для мытья. Подходят для холодных и горячих напитков. Не рекомендуется мыть в посудомоечной машине. Страна производства: Китай", 1200, "Синие", "souvenirs", "tubes"),
    ("Многоразовые трубочки", "2 прямых и 2 изогнутых многоразовых трубочки из ударо- и жаропрочного стекла с ёршиком для мытья. Подходят для холодных и горячих напитков. Не рекомендуется мыть в посудомоечной машине. Страна производства: Китай", 1200, "Разноцветные", "souvenirs", "tubes"),

    ("Открытка «Бутылка-1986»", "Открытка 10,5 х 14,8 см с фотографией «Бутылки», сделанной в 1986 году.", 100, None, "postcards", "bottle_postcard"),
    ("Открытка «Круги на полях»", "Открытка 10,5 х 14,8 см с видом газона с высоты птичьего полета.", 100, None, "postcards", "green_postcard"),
    ("Открытка «Капля»", "Открытка 10,5 х 14,8 см с каплей в виде аббревиатуры NHI — New Holland Island.", 100, None, "postcards", "pink_postcard"),
    ("Открытка «Привет из Новой Голландии»", "Открытка 10,5 х 14,8 см в ретро-стиле.", 100, None, "postcards", "red_postcard"),
    ("Открытка «Большой газон»", "Открытка 10,5 х 14,8 см с газоном и парковыми стульями.", 100, None, "postcards", "green_vertical_postcard"),
    ("3D-открытка «Жар-птица»", "Лентикулярная (стерео-варио) открытка с изображением инсталляции «Жар-птица» и трёхмерным эффектом. Открытку можно отправить по почте. Инсталляция «Жар-птица» группы Poetic Kinetics была установлена в Новой Голландии летом 2017 года.", 100, None, "postcards", "3d_postcard"),
    ("Открытка «Винтаж»", "Открытка 10,5 х 14,8 см с изображением паркового стула на «состаренной» бумаге", 100, None, "postcards", "chair_postcard"),
    ("Открытка «Карандашная чайка»", "Открытка 10,5 х 14,8 см с карандашным рисунком чайки — логотипа Новой Голландии", 100, None, "postcards", "pencil_postcard"),
    ("Открытка «Письмо»", "Открытка 10,5 х 14,8 см с дополнительными строчками для длинного послания", 100, None, "postcards", "letter_postcard"),
    ("Открытка «Озёрная чайка»", "Открытка 10,5 х 14,8 см с фотографией озёрной чайки и логотипом Новой Голландии, который вдохновлён этой птицей", 100, None, "postcards", "lake_postcard"),

    ("Детский свитер", f"Приятный на ощупь детский свитер зеленого цвета с запоминающимся принтом", 3000, "3-4 года", "clothes", "sweater"),
    ("Детский свитер", f"Приятный на ощупь детский свитер зеленого цвета с запоминающимся принтом", 3000, "5-7 лет", "clothes", "sweater"),
    ("Детский свитер", f"Приятный на ощупь детский свитер зеленого цвета с запоминающимся принтом", 3000, "8-10 лет", "clothes", "sweater"),
    ("Детский свитер", f"Приятный на ощупь детский свитер зеленого цвета с запоминающимся принтом", 3000, "10-12 лет", "clothes", "sweater"),
    ("Детская футболка", f"Фирменная футболка Новой Голландии с чайкой на груди для маленьких фанатов Новой Голландии. Сделано в Санкт-Петербурге.", 2200, "3-4 года", "clothes", "tshirt"),
    ("Детская футболка", f"Фирменная футболка Новой Голландии с чайкой на груди для маленьких фанатов Новой Голландии. Сделано в Санкт-Петербурге.", 2200, "5-7 лет", "clothes", "tshirt"),
    ("Детская футболка", f"Фирменная футболка Новой Голландии с чайкой на груди для маленьких фанатов Новой Голландии. Сделано в Санкт-Петербурге.", 2200, "8-10 лет", "clothes", "tshirt"),
    ("Детская футболка", f"Фирменная футболка Новой Голландии с чайкой на груди для маленьких фанатов Новой Голландии. Сделано в Санкт-Петербурге.", 2200, "10-12 лет", "clothes", "tshirt"),
    ("Детская толстовка", f"Приятный на ощупь детский свитер черного цвета с запоминающимся принтом", 3000, "3-4 года", "clothes", "sweater_black"),
    ("Детская толстовка", f"Приятный на ощупь детский свитер черного цвета с запоминающимся принтом", 3000, "5-7 лет", "clothes", "sweater_black"),
    ("Детская толстовка", f"Приятный на ощупь детский свитер черного цвета с запоминающимся принтом", 3000, "8-10 лет", "clothes", "sweater_black"),
    ("Детская толстовка", f"Приятный на ощупь детский свитер черного цвета с запоминающимся принтом", 3000, "10-12 лет", "clothes", "sweater_black")
]

eng_buildings_list = [
    ("forge", "Ancient building of blacksmiths. Today it's a space for lectures, workshops and art projects. The spirit of the past is in every brick"),
    ("commandants_house", "Historically an administrative building, now a place for educational centers and cultural events. Note its amazing classical facade"),
    ("bottle", "Building that previously was a prison became the heart of gastronomy and fashion. Here you'll see restaurants, design-markets and cozy lounge-zones"),
    ("twelve_house", "Formerly depots that became place for digital breathtaking exhibitions. Also historical interiors were saved for you to see them")
]

eng_question_list = [
    ("By what style was The Forge's interior inspired?", 2, "forge", "forge_2"),
    ("How can you spend your time in The Forge", 4, "forge", "forge_3"),
    ("What was situated in The Commandant's House during Soviet period?", 2, "commandants_house", "commandants_house_2"),
    ("For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?", 4, "commandants_house", "commandants_house_3"),
    ("What is the theme of The Bottle's first floor?", 2, "bottle", "bottle_2"),
    ("According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?", 1, "bottle", "bottle_3"),
    ("Which exhibition has never been show in Zifergauz in The House 12 ", 2, "twelve_house", "twelve_house_2"),
    ("What exhibition does this exhibit accord to?", 2, "twelve_house", "exhibit")
]
eng_answer_list = [
    ["A flats of an early Soviet period", "By what style was The Forge's interior inspired?"],
    ["A Saint-Petersburg's flats of the beginning of XX century", "By what style was The Forge's interior inspired?"],
    ["European's houses of XIX century", "By what style was The Forge's interior inspired?"],
    ["Medieval taverns", "By what style was The Forge's interior inspired?"],

    ("Have a dinner at the restaurant", "How can you spend your time in The Forge"),
    ("Have a great time in the club", "How can you spend your time in The Forge"),
    ("Work and hold meetings", "How can you spend your time in The Forge"),
    ("Everything at once", "How can you spend your time in The Forge"),

    ("Nothing, hose was empty", "What was situated in The Commandant's House during Soviet period?"),
    ("Radio-station", "What was situated in The Commandant's House during Soviet period?"),
    ("Office of the naval control", "What was situated in The Commandant's House during Soviet period?"),
    ("Entertainment places", "What was situated in The Commandant's House during Soviet period?"),

    ("It was unfinished for a long time", "For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?"),
    ("There was a legend that the building is cursed", "For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?"),
    ("It's style was too much different from other buildings' one", "For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?"),
    ("It was just a house of a commandant's family", "For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?"),

    ("Literature and art", "What is the theme of The Bottle's first floor?"),
    ("Gastronomy", "What is the theme of The Bottle's first floor?"),
    ("Sport and selfcare", "What is the theme of The Bottle's first floor?"),
    ("Music", "What is the theme of The Bottle's first floor?"),

    ("'Не лезь в бутылку'", "According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?"),
    ("'Истина в вине'", "According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?"),
    ("'Вино — это поэзия в бутылках'", "According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?"),
    ("'Смерть в бутылку не заткнешь'", "According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?"),

    ("'Был только снег' / 'There was only snow'", "Which exhibition has never been show in Zifergauz in The House 12?"),
    ("'Техника: от колеса до искусственного интеллекта' / 'Technique: from the wheel untill the AI'", "Which exhibition has never been show in Zifergauz in The House 12?"),
    ("'Эволюция' / 'Evolution'", "Which exhibition has never been show in Zifergauz in The House 12?"),
    ("'Сады' / 'Gardens'", "Which exhibition has never been show in Zifergauz in The House 12?"),

    ("'Моей матерью был компьютер' / 'I was born by computer'", "What exhibition does this exhibit accord to?"),
    ("'Мой друг нейросеть: признание архитектора' / 'My friend neural network. Architecture's acceptance'", "What exhibition does this exhibit accord to?"),
    ("'Сады' / 'Gardens'", "What exhibition does this exhibit accord to?"),
    ("'Эволюция' / 'Evolution'", "What exhibition does this exhibit accord to?")
]

eng_products_list = [
    ("The rug for the picnic «Tic-Tac-Toe»", f"The light and compact rug for picnic made of waterproof fabric released joinly with brand «Time to change» («Время перемен»). Can be put in the pocket that can be hanged on the carbine. In the middle of the rug there is the field for playing tic-tac-toe game. Size (100cm X 135cm). Made in Saint-Petersburg", 1790, None, "souvenirs", "tic_tac_toe"),
    ("The rug for the picnic «Seagull»", f"The light and compact rug for picnic made of waterproof fabric released joinly with brand 'Time to change' ('Время перемен'). Can be put in the pocket that can be hanged on the carbine. In the corner of the rug there is the «surprise» from a seagull. Size (100cm X 135cm). Made in Saint-Petersburg", 1990, None, "souvenirs", "seagull"),
    ("DIY model «Frigate» ", "Wooden model showing playground «Frigate». Does not need clue and instruments. Can be painted with acrylic paint. Hardness level: low. Material: birch plywood. Made in Russia", 800, None, "souvenirs", "constructor_toy"),
    ("Aroma-candle №6", "Aroma-candle. \nTop: pine, mint. Middle: cypress, lemon. nBasic: moss, musk, sandalwood, cedar. Burning time 50 hours. Made in Russia limited edition.", 3500, None, "souvenirs", "aroma_candle"),
    ("Reusable tubes", "2 straight and 2 curved refillable tubes made of impact- and heat-resistant glass with a wash screen. Suitable for cold and hot drinks. Do not wash in the dishwasher. Made in China", 1200, "Blue", "souvenirs", "tubes"),
    ("Reusable tubes", "2 straight and 2 curved refillable tubes made of impact- and heat-resistant glass with a wash screen. Suitable for cold and hot drinks. Do not wash in the dishwasher. Made in China", 1200, "Multicolored", "souvenirs", "tubes"),

    ("Postcard «The Bottle-1986»", "Postcards 10,5 х 14,8 см with the photo of The Bottle made in 1986", 100, None, "postcards", "bottle_postcard"),
    ("Postcard «Crop circles»", "Postcard 10,5 х 14,8 см with the view of the pitch from the high", 100, None, "postcards", "green_postcard"),
    ("Postcard «Drop»", "Postcard 10,5 х 14,8 см with the drop shaped as an abbreviate NHI — New Holland Island.", 100, None, "postcards", "pink_postcard"),
    ("Postcard «Hello from New Holland»", "Retro-styled postcard 10,5 х 14,8 см.", 100, None, "postcards", "red_postcard"),
    ("Postcard «Huge pitch»", "Postcard 10,5 х 14,8 см showing a pitch and park chairs.", 100, None, "postcards", "green_vertical_postcard"),
    ("3D-postcard «Firebird» («Жар-птица»)", "Lenticular postcard with the image of the installation «Firebird» and 3D-effect. Can be sent by mail. The Poetic Kinetics band's installation was placed on the Island in summer 2017", 100, None, "postcards", "3d_postcard"),
    ("Postcard «Vintage»", "Postcard 10,5 х 14,8 см with the image of a garden chair on the aged paper.", 100, None, "postcards", "chair_postcard"),
    ("Postcard «Pencil seagull»", "Postcard 10,5 х 14,8 см with the pencil drawing of the seagull — New Holland's logo", 100, None, "postcards", "pencil_postcard"),
    ("Postcard «Letter»", "Postcard 10,5 х 14,8 см with additional lines for a long message", 100, None, "postcards", "letter_postcard"),
    ("Postcard «Lake seagull»", "Postcard 10,5 х 14,8 см with a photo of a lake seagull and New Holland's logo inspired by this bird.", 100, None, "postcards", "lake_postcard"),

    ("Children's sweater", f"Pleasant for touching green sweater with the memorable print", 3000, "3-4 y.o.", "clothes", "sweater"),
    ("Children's sweater", f"Pleasant for touching green sweater with the memorable print", 3000, "5-7 y.o.", "clothes", "sweater"),
    ("Children's sweater", f"Pleasant for touching green sweater with the memorable print", 3000, "8-10 y.o.", "clothes", "sweater"),
    ("Children's sweater", f"Pleasant for touching green sweater with the memorable print", 3000, "10-12 y.o.", "clothes", "sweater"),
    ("Children's T-shirt", "Official New Holland T-shirt with a seagull on the chest for little fans of New Holland. Made in Saint Petersburg.", 2200, "3-4 y.o", "clothes", "tshirt"),
    ("Children's T-shirt", "Official New Holland T-shirt with a seagull on the chest for little fans of New Holland. Made in Saint Petersburg.", 2200, "5-7 y.o.", "clothes", "tshirt"),
    ("Children's T-shirt", "Official New Holland T-shirt with a seagull on the chest for little fans of New Holland. Made in Saint Petersburg.", 2200, "8-10 y.o.", "clothes", "tshirt"),
    ("Children's T-shirt", "Official New Holland T-shirt with a seagull on the chest for little fans of New Holland. Made in Saint Petersburg.", 2200, "10-12 y.o.", "clothes", "tshirt"),
    ("Children's Hoodie", "Pleasant to the touch children's hoodie in black color with a memorable print", 3000, "3-4 y.o.", "clothes", "sweater_black"),
    ("Children's Hoodie", "Pleasant to the touch children's hoodie in black color with a memorable print", 3000, "5-7 y.o.", "clothes", "sweater_black"),
    ("Children's Hoodie", "Pleasant to the touch children's hoodie in black color with a memorable print", 3000, "8-10 y.o.", "clothes", "sweater_black"),
    ("Children's Hoodie", "Pleasant to the touch children's hoodie in black color with a memorable print", 3000, "10-12 y.o.", "clothes", "sweater_black")
]

class Images(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)
    building = relationship("Buildings", back_populates="photo", foreign_keys="Buildings.photo_id")
    building_eng = relationship("Buildings_eng", back_populates="photo", foreign_keys="Buildings_eng.photo_id")
    landmark = relationship("Landmarks", back_populates="photo", foreign_keys="Landmarks.photo_id")
    product = relationship("Products", back_populates="photo", foreign_keys="Products.photo_id")
    product_eng = relationship("Products_eng", back_populates="photo", foreign_keys="Products_eng.photo_id")

class Audio(Base):
    __tablename__ = "audio"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)
    landmark = relationship("Landmarks", back_populates="audio")

class Buildings(Base):
    __tablename__ = "buildings"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(100), unique=True)
    description = Column(String(300), unique=True)
    done = Column(Boolean, default=False)
    photo_id = Column(Integer, ForeignKey("images.id"))
    photo = relationship("Images", back_populates="building", foreign_keys=[photo_id])
    question = relationship("Questions", back_populates="building")


class Questions(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    text = Column(String(100), unique=True)
    building_id = Column(Integer, ForeignKey("buildings.id"))
    photo_id = Column(Integer, ForeignKey("images.id"))
    correct_answer = Column(Integer)
    done = Column(Boolean, default=False)
    building = relationship("Buildings", back_populates="question")
    answer = relationship("Answers", back_populates="question")

class Answers(Base):
    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    text = Column(String(100))
    question_id = Column(Integer, ForeignKey("questions.id"))
    question = relationship("Questions", back_populates="answer")

class Landmarks(Base):
    __tablename__ = "landmarks"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(100), unique=True)
    description = Column(String(1000))
    photo_id = Column(Integer, ForeignKey("images.id"))
    audio_id = Column(Integer, ForeignKey("audio.id"))
    photo = relationship("Images", back_populates="landmark")
    audio = relationship("Audio", back_populates="landmark")

class ProductTypes(Base):
    __tablename__ = "product_types"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(50), unique=True)
    product = relationship("Products", back_populates="product_type")
    product_eng = relationship("Products_eng", back_populates="product_type")
    # Убрано отношение к несуществующей таблице products_eng

class Products(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(100))
    description = Column(String(300))
    price = Column(Integer)
    size = Column(String(100), nullable=True)
    type_id = Column(Integer, ForeignKey("product_types.id"))
    photo_id = Column(Integer, ForeignKey("images.id"))
    product_type = relationship("ProductTypes", back_populates="product")
    photo = relationship("Images", back_populates="product")

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    username = Column(String(50))
    fullname = Column(String(100))
    tg_id = Column(BIGINT, unique=True)
    landmarks_done = Column(Boolean, default=False)
    buildings_done = Column(Integer, default = 0)
    # audio_tour = Column(Boolean, default=False)
    english_tour = Column(Boolean, default=False)
    cart = relationship("Cart", back_populates="user")
    order = relationship("Orders", back_populates="user")


class Cart(Base):
    __tablename__ = "cart"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)
    amount = Column(Integer, nullable=True)
    total_price = Column(Integer, nullable=True)
    ordered = Column(Boolean, default=False)
    user = relationship("Users", back_populates="cart")
    # Убрана связь с Orders

class Orders(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    carts = Column(String)
    date = Column(DateTime)
    finished = Column(Boolean, default=False)
    user = relationship("Users", back_populates="order")

class Buildings_eng(Base):
    __tablename__ = "buildings_eng"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(100), unique=True)
    description = Column(String(300), unique=True)
    done = Column(Boolean, default=False)
    photo_id = Column(Integer, ForeignKey("images.id"))
    photo = relationship("Images", back_populates="building_eng", foreign_keys=[photo_id])
    question = relationship("Questions_eng", back_populates="building")  # Исправлено на Questions_eng

class Questions_eng(Base):
    __tablename__ = "questions_eng"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    text = Column(String(200), unique=True)
    building_id = Column(Integer, ForeignKey("buildings_eng.id"))  # Важно: ForeignKey к buildings_eng.id
    photo_id = Column(Integer, ForeignKey("images.id"))
    correct_answer = Column(Integer)
    done = Column(Boolean, default=False)
    building = relationship("Buildings_eng", back_populates="question")  # Обратное отношение
    answer = relationship("Answers_eng", back_populates="question")

class Answers_eng(Base):
    __tablename__ = "answers_eng"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    text = Column(String(100))
    question_id = Column(Integer, ForeignKey("questions_eng.id"))  # Важно: ForeignKey к questions_eng.id
    question = relationship("Questions_eng", back_populates="answer")

# class Landmarks_eng(Base):
#     __tablename__ = "landmarks_eng"
#
#     id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
#     name = Column(String(100), unique=True)
#     description = Column(String(1000))
#     photo_id = Column(Integer, ForeignKey("images.id"))
#     audio_id = Column(Integer, ForeignKey("audio.id"))
#     photo = relationship("Images", back_populates="landmark")
#     audio = relationship("Audio", back_populates="landmark")
#
class Products_eng(Base):
    __tablename__ = "products_eng"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name = Column(String(100))
    description = Column(String(400))
    price = Column(Integer)
    size = Column(String(100), nullable=True)
    type_id = Column(Integer, ForeignKey("product_types.id"))
    photo_id = Column(Integer, ForeignKey("images.id"))
    product_type = relationship("ProductTypes", back_populates="product_eng")
    photo = relationship("Images", back_populates="product_eng")


async def init_db():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

async def insert_images():
    async with async_session() as session:
        for image_name in image_names:
            session.add(Images(name=image_name))
        await session.commit()

async def insert_buildings():
    async with async_session() as session:
        for els in buildings_list:
            name = els[0]
            description = els[1]
            image_name = f"{name}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            session.add(Buildings(
                name=name,
                description = description,
                done=False,
                photo_id=photo_id
            ))
        await session.commit()

async def insert_questions():
    async with async_session() as session:
        for els in question_list:
            text = els[0]
            correct_answer = els[1]
            image_name = f"{els[3]}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            building_name = els[2]
            query = select(Buildings.id).where(Buildings.name == building_name)
            result = await session.execute(query)
            building_id = result.scalar()
            session.add(Questions(
                text = text,
                building_id = building_id,
                photo_id=photo_id,
                correct_answer=correct_answer
            ))
        await session.commit()


async def insert_answers():
    async with async_session() as session:
        for els in answer_list:
            answer_text = els[0]
            question_text = els[1]

            query = select(Questions.id).where(Questions.text == question_text)
            result = await session.execute(query)
            question_id = result.scalar()

            if question_id:
                session.add(Answers(
                    text=answer_text,
                    question_id=question_id
                ))
        await session.commit()

async def insert_landmarks():
    async with async_session() as session:
        for els in landmarks_list:
            name = els[0]
            description = els[1]
            image_name = f"{els[2]}.png"

            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()

            session.add(Landmarks(
                name=name,
                description=description,
                photo_id=photo_id
            ))
        await session.commit()

async def insert_types():
    async with async_session() as session:
        for els in type_list:
            session.add(ProductTypes(
                name = els
            ))
        await session.commit()

async def insert_products():
    async with async_session() as session:
        for els in products_list:
            name = els[0]
            description = els[1]
            price = els[2]
            size = els[3]
            image_name = f"{els[5]}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            type_name = els[4]
            query = select(ProductTypes.id).where(ProductTypes.name == type_name)
            result = await session.execute(query)
            type_id = result.scalar()
            session.add(Products(
                name=name,
                description = description,
                price = price,
                size = size,
                type_id = type_id,
                photo_id = photo_id
            ))
        await session.commit()

async def insert_buildings_eng():
    async with async_session() as session:
        for els in eng_buildings_list:
            name = els[0]
            description = els[1]
            image_name = f"{name}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            session.add(Buildings_eng(
                name=name,
                description = description,
                done=False,
                photo_id=photo_id
            ))
        await session.commit()

async def insert_questions_eng():
    async with async_session() as session:
        for els in eng_question_list:
            text = els[0]
            correct_answer = els[1]
            image_name = f"{els[3]}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            building_name = els[2]
            query = select(Buildings_eng.id).where(Buildings_eng.name == building_name)
            result = await session.execute(query)
            building_id = result.scalar()
            session.add(Questions_eng(
                text = text,
                building_id = building_id,
                photo_id=photo_id,
                correct_answer=correct_answer
            ))
        await session.commit()


async def insert_answers_eng():
    async with async_session() as session:
        for els in eng_answer_list:
            answer_text = els[0]
            question_text = els[1]

            query = select(Questions_eng.id).where(Questions_eng.text == question_text)
            result = await session.execute(query)
            question_id = result.scalar()

            if question_id:
                session.add(Answers_eng(
                    text=answer_text,
                    question_id=question_id
                ))
        await session.commit()

async def insert_products_eng():
    async with async_session() as session:
        for els in eng_products_list:
            name = els[0]
            description = els[1]
            price = els[2]
            size = els[3]
            image_name = f"{els[5]}.png"
            query = select(Images.id).where(Images.name == image_name)
            result = await session.execute(query)
            photo_id = result.scalar()
            type_name = els[4]
            query = select(ProductTypes.id).where(ProductTypes.name == type_name)
            result = await session.execute(query)
            type_id = result.scalar()
            session.add(Products_eng(
                name=name,
                description = description,
                price = price,
                size = size,
                type_id = type_id,
                photo_id = photo_id
            ))
        await session.commit()


async def main():
    await init_db()
    await insert_images()
    await insert_buildings()
    await insert_questions()
    await insert_answers()
    await insert_landmarks()
    await insert_types()
    await insert_products()
    await insert_buildings_eng()
    await insert_questions_eng()
    await insert_answers_eng()
    await insert_products_eng()
    await async_engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
