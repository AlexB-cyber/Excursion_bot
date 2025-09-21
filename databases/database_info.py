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
    ("forge", "Старинное здание кузнечных мастерских. Сегодня это пространство для лекций, мастер-классов и арт-проектов. Дух прошлого здесь живет в каждом кирпиче", "rus"),
    ("commandants_house", "Бывшее административное здание, а теперь — площадка для образовательных центров и культурных событий. Обратите внимание на его строгий классический фасад", "rus"),
    ("bottle", "Здание бывшей тюрьмы — сердце гастрономии и моды. Здесь вы найдете рестораны, дизайн-маркеты и уютные лаунж-зоны", "rus"),
    ("twelve_house", "Бывшие склады, ставшие местом для цифровых выставок, завораживающих дух. А еще — здесь сохранились исторические интерьеры, которые стоит увидеть", "rus"),
    ("forge", "Ancient building of blacksmiths. Today it's a space for lectures, workshops and art projects. The spirit of the past is in every brick", "eng"),
    ("commandants_house", "Historically an administrative building, now a place for educational centers and cultural events. Note its amazing classical facade", "eng"),
    ("bottle", "Building that previously was a prison became the heart of gastronomy and fashion. Here you'll see restaurants, design-markets and cozy lounge-zones", "eng"),
    ("twelve_house", "Formerly depots that became place for digital breathtaking exhibitions. Also historical interiors were saved for you to see them", "eng")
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
    ("Квартиры раннего советского времени", "Каким стилем вдохновлен интерьер Кузни?", "rus"),
    ("Петербургские квартиры начала ХХ века", "Каким стилем вдохновлен интерьер Кузни?", "rus"),
    ("Европейские дома ХIX века", "Каким стилем вдохновлен интерьер Кузни?", "rus"),
    ("Средневековыми тавернами", "Каким стилем вдохновлен интерьер Кузни?", "rus"),

    ("Пообедать в ресторане", "Чем можно заняться в Кузне?", "rus"),
    ("Отлично провести время в клубе", "Чем можно заняться в Кузне?", "rus"),
    ("Работать и организовывать встречи", "Чем можно заняться в Кузне?", "rus"),
    ("Все сразу", "Чем можно заняться в Кузне?", "rus"),

    ("Ничего, дом пустовал", "Что располагалось в Доме коменданта в советский период?", "rus"),
    ("Радиостанция", "Что располагалось в Доме коменданта в советский период?", "rus"),
    ("Контора морских ведомств", "Что располагалось в Доме коменданта в советский период?", "rus"),
    ("Увеселительные заведения", "Что располагалось в Доме коменданта в советский период?", "rus"),

    ("Он долгое время не был достроен", "Дом коменданта долгое время не причислялся к ансамблю острова, почему?", "rus"),
    ("Он считался несчастливым зданием", "Дом коменданта долгое время не причислялся к ансамблю острова, почему?", "rus"),
    ("Слишком отличался по стилю от остальных", "Дом коменданта долгое время не причислялся к ансамблю острова, почему?", "rus"),
    ("Он был просто домом семьи коменданта", "Дом коменданта долгое время не причислялся к ансамблю острова, почему?", "rus"),

    ("Литературе и искусству", "Чему посвящен первый этаж Бутылки?", "rus"),
    ("Гастрономии", "Чему посвящен первый этаж Бутылки?", "rus"),
    ("Спорту и уходу за собой", "Чему посвящен первый этаж Бутылки?", "rus"),
    ("Музыке", "Чему посвящен первый этаж Бутылки?", "rus"),

    ("'Не лезь в бутылку'", "По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?", "rus"),
    ("'Истина в вине'", "По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?", "rus"),
    ("'Вино — это поэзия в бутылках'", "По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?", "rus"),
    ("'Смерть в бутылку не заткнешь'", "По легенде, благодаря названию Бутылка пошло некоторое крылатое выражение. Какое?", "rus"),

    ("'Был только снег'", "Какой выставки никогда не было в Цифергаузе в Доме 12?", "rus"),
    ("'Техника: от колеса до искусственного интеллекта'", "Какой выставки никогда не было в Цифергаузе в Доме 12?", "rus"),
    ("'Эволюция'", "Какой выставки никогда не было в Цифергаузе в Доме 12?", "rus"),
    ("'Сады'", "Какой выставки никогда не было в Цифергаузе в Доме 12?", "rus"),

    ("'Моей матерью был компьютер'", "К какой выставке относится этот экспонат?", "rus"),
    ("'Мой друг нейросеть: признание архитектора'", "К какой выставке относится этот экспонат?", "rus"),
    ("'Сады'", "К какой выставке относится этот экспонат?", "rus"),
    ("'Эволюция'", "К какой выставке относится этот экспонат?", "rus"),

    ("A flats of an early Soviet period", "By what style was The Forge's interior inspired?", "eng"),
    ("A Saint-Petersburg's flats of the beginning of XX century", "By what style was The Forge's interior inspired?", "eng"),
    ("European's houses of XIX century", "By what style was The Forge's interior inspired?", "eng"),
    ("Medieval taverns", "By what style was The Forge's interior inspired?", "eng"),

    ("Have a dinner at the restaurant", "How can you spend your time in The Forge", "eng"),
    ("Have a great time in the club", "How can you spend your time in The Forge", "eng"),
    ("Work and hold meetings", "How can you spend your time in The Forge", "eng"),
    ("Everything at once", "How can you spend your time in The Forge", "eng"),

    ("Nothing, hose was empty", "What was situated in The Commandant's House during Soviet period?", "eng"),
    ("Radio-station", "What was situated in The Commandant's House during Soviet period?", "eng"),
    ("Office of the naval control", "What was situated in The Commandant's House during Soviet period?", "eng"),
    ("Entertainment places", "What was situated in The Commandant's House during Soviet period?", "eng"),

    ("It was unfinished for a long time", "For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?", "eng"),
    ("There was a legend that the building is cursed", "For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?", "eng"),
    ("It's style was too much different from other buildings' one", "For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?", "eng"),
    ("It was just a house of a commandant's family", "For a long time The Commandant's House wasn't a part of the whole-island ensemble. Why?", "eng"),

    ("Literature and art", "What is the theme of The Bottle's first floor?", "eng"),
    ("Gastronomy", "What is the theme of The Bottle's first floor?", "eng"),
    ("Sport and selfcare", "What is the theme of The Bottle's first floor?", "eng"),
    ("Music", "What is the theme of The Bottle's first floor?", "eng"),

    ("'Не лезь в бутылку!'", "According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?", "eng"),
    ("'Истина в вине!'", "According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?", "eng"),
    ("'Вино — это поэзия в бутылках!'", "According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?", "eng"),
    ("'Смерть в бутылку не заткнешь!'", "According to the legend, there is the catch phrase that was inspired by this building's name. What phrase is it?", "eng"),

    ("'Был только снег!' / 'There was only snow'", "Which exhibition has never been show in Zifergauz in The House 12?", "eng"),
    ("'Техника: от колеса до искусственного интеллекта!' / 'Technique: from the wheel until the AI'", "Which exhibition has never been show in Zifergauz in The House 12?", "eng"),
    ("'Эволюция!' / 'Evolution'", "Which exhibition has never been show in Zifergauz in The House 12?", "eng"),
    ("'Сады!' / 'Gardens'", "Which exhibition has never been show in Zifergauz in The House 12?", "eng"),

    ("'Моей матерью был компьютер!' / 'I was born by computer'", "What exhibition does this exhibit accord to?", "eng"),
    ("'Мой друг нейросеть: признание архитектора!' / 'My friend neural network. Architecture's acceptance'", "What exhibition does this exhibit accord to?", "eng"),
    ("'Сады!' / 'Gardens'", "What exhibition does this exhibit accord to?", "eng"),
    ("'Эволюция!' / 'Evolution'", "What exhibition does this exhibit accord to?", "eng")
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
    ),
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
    ("Плед для пикника «Крестики-нолики»", f"Лёгкий и компактный плед для пикника из влагостойкой ткани, выпущенный совместно с брендом «Время Перемен». Складывается в карман, который можно подвесить за карабин. В центре пледа — нанесённое шелкографией поле для игры в крестики-нолики. Размер 135 х 100 см. Сделано в Санкт-Петербурге.", 1790, None, "souvenirs", "tic_tac_toe", "rus"),
    ("Плед для пикника «Чайка»", f"Лёгкий и компактный плед для пикника из влагостойкой ткани, выпущенный совместно с брендом «Время Перемен». Складывается в карман, который можно подвесить за карабин. В углу пледа — нанесённый шелкографией «сюрприз» от пролетавшей чайки. Размер 170 х 125 см. Сделано в Санкт-Петербурге.", 1990, None, "souvenirs", "seagull", "rus"),
    ("Сборная модель «Фрегат»", "Деревянная сборная модель детской площадки «Фрегат». Собирается без клея и инструментов. Можно красить акриловыми красками. Уровень сложности: низкий. Материал: берёзовая фанера. Сделано в России.", 800, None, "souvenirs", "constructor_toy", "rus"),
    ("Аромо-свеча №6", "Ароматическая свеча. \nВерх: сосновая хвоя, мята. Середина: кипарис, лимон. \nБаза: мох, мускус, сандаловое дерево, кедр. Время горения 50 часов. Сделано в России ограниченным тиражом.", 3500, None, "souvenirs", "aroma_candle", "rus"),
    ("Многоразовые трубочки", "2 прямых и 2 изогнутых многоразовых трубочки из ударо- и жаропрочного стекла с ёршиком для мытья. Подходят для холодных и горячих напитков. Не рекомендуется мыть в посудомоечной машине. Страна производства: Китай", 1200, "Синие", "souvenirs", "tubes", "rus"),
    ("Многоразовые трубочки", "2 прямых и 2 изогнутых многоразовых трубочки из ударо- и жаропрочного стекла с ёршиком для мытья. Подходят для холодных и горячих напитков. Не рекомендуется мыть в посудомоечной машине. Страна производства: Китай", 1200, "Разноцветные", "souvenirs", "tubes", "rus"),

    ("Открытка «Бутылка-1986»", "Открытка 10,5 х 14,8 см с фотографией «Бутылки», сделанной в 1986 году.", 100, None, "postcards", "bottle_postcard", "rus"),
    ("Открытка «Круги на полях»", "Открытка 10,5 х 14,8 см с видом газона с высоты птичьего полета.", 100, None, "postcards", "green_postcard", "rus"),
    ("Открытка «Капля»", "Открытка 10,5 х 14,8 см с каплей в виде аббревиатуры NHI — New Holland Island.", 100, None, "postcards", "pink_postcard", "rus"),
    ("Открытка «Привет из Новой Голландии»", "Открытка 10,5 х 14,8 см в ретро-стиле.", 100, None, "postcards", "red_postcard", "rus"),
    ("Открытка «Большой газон»", "Открытка 10,5 х 14,8 см с газоном и парковыми стульями.", 100, None, "postcards", "green_vertical_postcard", "rus"),
    ("3D-открытка «Жар-птица»", "Лентикулярная (стерео-варио) открытка с изображением инсталляции «Жар-птица» и трёхмерным эффектом. Открытку можно отправить по почте. Инсталляция «Жар-птица» группы Poetic Kinetics была установлена в Новой Голландии летом 2017 года.", 100, None, "postcards", "3d_postcard", "rus"),
    ("Открытка «Винтаж»", "Открытка 10,5 х 14,8 см с изображением паркового стула на «состаренной» бумаге", 100, None, "postcards", "chair_postcard", "rus"),
    ("Открытка «Карандашная чайка»", "Открытка 10,5 х 14,8 см с карандашным рисунком чайки — логотипа Новой Голландии", 100, None, "postcards", "pencil_postcard", "rus"),
    ("Открытка «Письмо»", "Открытка 10,5 х 14,8 см с дополнительными строчками для длинного послания", 100, None, "postcards", "letter_postcard", "rus"),
    ("Открытка «Озёрная чайка»", "Открытка 10,5 х 14,8 см с фотографией озёрной чайки и логотипом Новой Голландии, который вдохновлён этой птицей", 100, None, "postcards", "lake_postcard", "rus"),

    ("Детский свитер", f"Приятный на ощупь детский свитер зеленого цвета с запоминающимся принтом", 3000, "3-4 года", "clothes", "sweater", "rus"),
    ("Детский свитер", f"Приятный на ощупь детский свитер зеленого цвета с запоминающимся принтом", 3000, "5-7 лет", "clothes", "sweater", "rus"),
    ("Детский свитер", f"Приятный на ощупь детский свитер зеленого цвета с запоминающимся принтом", 3000, "8-10 лет", "clothes", "sweater", "rus"),
    ("Детский свитер", f"Приятный на ощупь детский свитер зеленого цвета с запоминающимся принтом", 3000, "10-12 лет", "clothes", "sweater", "rus"),
    ("Детская футболка", f"Фирменная футболка Новой Голландии с чайкой на груди для маленьких фанатов Новой Голландии. Сделано в Санкт-Петербурге.", 2200, "3-4 года", "clothes", "tshirt", "rus"),
    ("Детская футболка", f"Фирменная футболка Новой Голландии с чайкой на груди для маленьких фанатов Новой Голландии. Сделано в Санкт-Петербурге.", 2200, "5-7 лет", "clothes", "tshirt", "rus"),
    ("Детская футболка", f"Фирменная футболка Новой Голландии с чайкой на груди для маленьких фанатов Новой Голландии. Сделано в Санкт-Петербурге.", 2200, "8-10 лет", "clothes", "tshirt", "rus"),
    ("Детская футболка", f"Фирменная футболка Новой Голландии с чайкой на груди для маленьких фанатов Новой Голландии. Сделано в Санкт-Петербурге.", 2200, "10-12 лет", "clothes", "tshirt", "rus"),
    ("Детская толстовка", f"Приятный на ощупь детский свитер черного цвета с запоминающимся принтом", 3000, "3-4 года", "clothes", "sweater_black", "rus"),
    ("Детская толстовка", f"Приятный на ощупь детский свитер черного цвета с запоминающимся принтом", 3000, "5-7 лет", "clothes", "sweater_black", "rus"),
    ("Детская толстовка", f"Приятный на ощупь детский свитер черного цвета с запоминающимся принтом", 3000, "8-10 лет", "clothes", "sweater_black", "rus"),
    ("Детская толстовка", f"Приятный на ощупь детский свитер черного цвета с запоминающимся принтом", 3000, "10-12 лет", "clothes", "sweater_black", "rus"),

    ("The rug for the picnic «Tic-Tac-Toe»", f"The light and compact rug for picnic made of waterproof fabric released joinly with brand «Time to change» («Время перемен»). Can be put in the pocket that can be hanged on the carbine. In the middle of the rug there is the field for playing tic-tac-toe game. Size (100cm X 135cm). Made in Saint-Petersburg", 1790, None, "souvenirs", "tic_tac_toe", "eng"),
    ("The rug for the picnic «Seagull»", f"The light and compact rug for picnic made of waterproof fabric released joinly with brand 'Time to change' ('Время перемен'). Can be put in the pocket that can be hanged on the carbine. In the corner of the rug there is the «surprise» from a seagull. Size (100cm X 135cm). Made in Saint-Petersburg", 1990, None, "souvenirs", "seagull", "eng"),
    ("DIY model «Frigate» ", "Wooden model showing playground «Frigate». Does not need clue and instruments. Can be painted with acrylic paint. Hardness level: low. Material: birch plywood. Made in Russia", 800, None, "souvenirs", "constructor_toy", "eng"),
    ("Aroma-candle №6", "Aroma-candle. \nTop: pine, mint. Middle: cypress, lemon. nBasic: moss, musk, sandalwood, cedar. Burning time 50 hours. Made in Russia limited edition.", 3500, None, "souvenirs", "aroma_candle", "eng"),
    ("Reusable tubes", "2 straight and 2 curved refillable tubes made of impact- and heat-resistant glass with a wash screen. Suitable for cold and hot drinks. Do not wash in the dishwasher. Made in China", 1200, "Blue", "souvenirs", "tubes", "eng"),
    ("Reusable tubes", "2 straight and 2 curved refillable tubes made of impact- and heat-resistant glass with a wash screen. Suitable for cold and hot drinks. Do not wash in the dishwasher. Made in China", 1200, "Multicolored", "souvenirs", "tubes", "eng"),

    ("Postcard «The Bottle-1986»", "Postcards 10,5 х 14,8 см with the photo of The Bottle made in 1986", 100, None, "postcards", "bottle_postcard", "eng"),
    ("Postcard «Crop circles»", "Postcard 10,5 х 14,8 см with the view of the pitch from the high", 100, None, "postcards", "green_postcard", "eng"),
    ("Postcard «Drop»", "Postcard 10,5 х 14,8 см with the drop shaped as an abbreviate NHI — New Holland Island.", 100, None, "postcards", "pink_postcard", "eng"),
    ("Postcard «Hello from New Holland»", "Retro-styled postcard 10,5 х 14,8 см.", 100, None, "postcards", "red_postcard", "eng"),
    ("Postcard «Huge pitch»", "Postcard 10,5 х 14,8 см showing a pitch and park chairs.", 100, None, "postcards", "green_vertical_postcard", "eng"),
    ("3D-postcard «Firebird» («Жар-птица»)", "Lenticular postcard with the image of the installation «Firebird» and 3D-effect. Can be sent by mail. The Poetic Kinetics band's installation was placed on the Island in summer 2017", 100, None, "postcards", "3d_postcard", "eng"),
    ("Postcard «Vintage»", "Postcard 10,5 х 14,8 см with the image of a garden chair on the aged paper.", 100, None, "postcards", "chair_postcard", "eng"),
    ("Postcard «Pencil seagull»", "Postcard 10,5 х 14,8 см with the pencil drawing of the seagull — New Holland's logo", 100, None, "postcards", "pencil_postcard", "eng"),
    ("Postcard «Letter»", "Postcard 10,5 х 14,8 см with additional lines for a long message", 100, None, "postcards", "letter_postcard", "eng"),
    ("Postcard «Lake seagull»", "Postcard 10,5 х 14,8 см with a photo of a lake seagull and New Holland's logo inspired by this bird.", 100, None, "postcards", "lake_postcard", "eng"),

    ("Children's sweater", f"Pleasant for touching green sweater with the memorable print", 3000, "3-4 y.o.", "clothes", "sweater", "eng"),
    ("Children's sweater", f"Pleasant for touching green sweater with the memorable print", 3000, "5-7 y.o.", "clothes", "sweater", "eng"),
    ("Children's sweater", f"Pleasant for touching green sweater with the memorable print", 3000, "8-10 y.o.", "clothes", "sweater", "eng"),
    ("Children's sweater", f"Pleasant for touching green sweater with the memorable print", 3000, "10-12 y.o.", "clothes", "sweater", "eng"),
    ("Children's T-shirt", "Official New Holland T-shirt with a seagull on the chest for little fans of New Holland. Made in Saint Petersburg.", 2200, "3-4 y.o", "clothes", "tshirt", "eng"),
    ("Children's T-shirt", "Official New Holland T-shirt with a seagull on the chest for little fans of New Holland. Made in Saint Petersburg.", 2200, "5-7 y.o.", "clothes", "tshirt", "eng"),
    ("Children's T-shirt", "Official New Holland T-shirt with a seagull on the chest for little fans of New Holland. Made in Saint Petersburg.", 2200, "8-10 y.o.", "clothes", "tshirt", "eng"),
    ("Children's T-shirt", "Official New Holland T-shirt with a seagull on the chest for little fans of New Holland. Made in Saint Petersburg.", 2200, "10-12 y.o.", "clothes", "tshirt", "eng"),
    ("Children's Hoodie", "Pleasant to the touch children's hoodie in black color with a memorable print", 3000, "3-4 y.o.", "clothes", "sweater_black", "eng"),
    ("Children's Hoodie", "Pleasant to the touch children's hoodie in black color with a memorable print", 3000, "5-7 y.o.", "clothes", "sweater_black", "eng"),
    ("Children's Hoodie", "Pleasant to the touch children's hoodie in black color with a memorable print", 3000, "8-10 y.o.", "clothes", "sweater_black", "eng"),
    ("Children's Hoodie", "Pleasant to the touch children's hoodie in black color with a memorable print", 3000, "10-12 y.o.", "clothes", "sweater_black", "eng")
]