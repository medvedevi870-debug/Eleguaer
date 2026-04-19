# -*- coding: utf-8 -*-
"""Procedural generation of 50k+ demo devices with Russian specs text for RAG/FTS."""
from __future__ import annotations

import json
import random
from typing import Any, Dict, Iterator, List, Tuple

BRANDS = [
    "Samsung",
    "Apple",
    "Xiaomi",
    "Sony",
    "LG",
    "ASUS",
    "Lenovo",
    "HP",
    "Dell",
    "Acer",
    "MSI",
    "Huawei",
    "Honor",
    "Realme",
    "OnePlus",
    "Google",
    "Nokia",
    "Motorola",
    "OPPO",
    "Vivo",
    "TCL",
    "Hisense",
    "Philips",
    "Panasonic",
    "JBL",
    "Bose",
    "Sennheiser",
    "Audio-Technica",
    "HyperX",
    "Razer",
    "Logitech",
    "Corsair",
    "SteelSeries",
    "Keychron",
    "BenQ",
    "ViewSonic",
    "Gigabyte",
    "Zowie",
    "Elgato",
    "Creative",
    "Fifine",
    "Maono",
    "Marshall",
    "Anker",
    "Baseus",
    "UGREEN",
    "TP-Link",
    "D-Link",
]

CAT_WEIGHTS: List[Tuple[float, str, str]] = [
    (0.20, "smartphones", "Смартфоны"),
    (0.09, "tablets", "Планшеты"),
    (0.10, "laptops", "Ноутбуки"),
    (0.18, "audio", "Аудио"),
    (0.12, "peripherals", "Периферия ПК"),
    (0.07, "displays", "Мониторы"),
    (0.07, "tvs", "Телевизоры"),
    (0.07, "wearables", "Смарт-часы и браслеты"),
    (0.10, "pc_accessories", "Аксессуары для ПК"),
]


def _pick(rng: random.Random, pool: List[str], n: int = 1) -> List[str]:
    k = min(n, len(pool))
    return rng.sample(pool, k)


def _feat_json(rng: random.Random, pool: List[str], lo: int, hi: int) -> str:
    n = rng.randint(lo, hi)
    feats = _pick(rng, pool, min(n, len(pool)))
    return json.dumps(feats, ensure_ascii=False)


def _hl(rng: random.Random, lines: List[str], k: int = 3) -> str:
    return json.dumps(_pick(rng, lines, min(k, len(lines))), ensure_ascii=False)


def gen_smartphone(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    ser = rng.choice(["Galaxy", "Note", "Edge", "Neo", "Pro", "Lite", "Ultra", "X", "Z", "A", "M"])
    num = rng.randint(10, 9999)
    title = f"Смартфон {b} {ser} {num}"
    ram = rng.choice([4, 6, 8, 12, 16])
    rom = rng.choice([64, 128, 256, 512, 1024])
    inch = round(rng.uniform(5.4, 6.9), 1)
    hz = rng.choice([60, 90, 120, 144, 165])
    cam = rng.choice(["48+12+5 Мп", "50+50+12 Мп", "64+12+8 Мп", "108+12+10+10 Мп", "200+12+10 Мп"])
    bat = rng.choice([4000, 4500, 5000, 5500, 6000])
    chip = rng.choice(["Snapdragon 8 Gen 3", "Snapdragon 7+ Gen 2", "Dimensity 9300", "Dimensity 8200", "Exynos 2400", "Google Tensor G3", "Apple A17 Pro"])
    specs = (
        f"{title}. Дисплей {inch}″, частота обновления {hz} Гц, яркость до {rng.randint(800, 2500)} нит. "
        f"Платформа {chip}, оперативная память {ram} ГБ, накопитель {rom} ГБ. Основная камера {cam}, фронтальная {rng.choice([8, 12, 16, 32])} Мп. "
        f"Аккумулятор {bat} мА·ч, быстрая зарядка до {rng.choice([25, 33, 45, 67, 80, 120])} Вт. "
        f"Связь 5G, Wi‑Fi {rng.choice(['6', '6E', '7'])}, Bluetooth {rng.choice([5.2, 5.3, 5.4])}, NFC: {rng.choice(['да', 'нет'])}. "
        f"Защита корпуса {rng.choice(['IP53', 'IP64', 'IP65', 'IP67', 'IP68'])}, стекло {rng.choice(['Gorilla Glass Victus 2', 'Gorilla Glass 5', 'Ceramic Shield'])}. "
        f"Стереодинамики, разъём {rng.choice(['USB-C', 'USB-C без 3.5 мм', 'USB-C + 3.5 мм'])}. Вес около {rng.randint(160, 240)} г."
    )
    pool = ["5g", "nfc", "wireless_charge", "ip67", "super_amoled_120", "high_refresh"]
    hlines = [
        f"Экран {inch}″ {hz} Гц",
        f"{ram}/{rom} ГБ памяти",
        f"Камера {cam}",
        f"Аккумулятор {bat} мА·ч",
        f"Чипсет {chip}",
    ]
    price = rng.randint(7990, 189990)
    return (
        "smartphones",
        "Смартфоны",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 3, 5),
        price,
        round(rng.uniform(3.8, 4.95), 2),
        rng.randint(50, 25000),
    )


def gen_tablet(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    title = f"Планшет {b} Tab {rng.randint(5, 14)} {rng.choice(['Lite', 'Pro', 'Ultra', 'FE', 'Plus', 'Max'])}"
    inch = rng.choice([8.0, 8.7, 10.1, 10.9, 11.0, 12.4, 12.9, 13, 14.6])
    ram = rng.choice([4, 6, 8, 12, 16])
    rom = rng.choice([64, 128, 256, 512, 1024])
    hz = rng.choice([60, 90, 120, 144])
    specs = (
        f"{title}. IPS/LCD или AMOLED {inch}″, {hz} Гц, разрешение до {rng.choice(['2K', '2.5K', '3K', '4K'])}. "
        f"Процессор {rng.choice(['Snapdragon 8+ Gen 1', 'Dimensity 9000', 'Apple M2', 'Kirin 9000SL', 'Unisoc T616'])}, RAM {ram} ГБ, {rom} ГБ UFS. "
        f"Батарея {rng.randint(7000, 12000)} мА·ч, зарядка {rng.choice([18, 25, 33, 45, 67])} Вт. Стерео {rng.randint(2, 8)} динамиков, микрофоны с шумоподавлением. "
        f"Поддержка стилуса: {rng.choice(['опционально', 'в комплекте', 'нет'])}. Wi‑Fi {rng.choice(['5', '6', '6E'])}, LTE/5G: {rng.choice(['Wi‑Fi only', 'LTE', '5G'])}. "
        f"Камеры {rng.choice(['8 Мп', '13 Мп', '13+5 Мп', '50+2 Мп'])}. Корпус {rng.choice(['металл', 'алюминий+стекло', 'пластик'])}."
    )
    pool = ["high_refresh", "dolby_vision_tab", "fast_charge_33w", "wireless"]
    hlines = [f"Экран {inch}″", f"{ram}/{rom} ГБ", f"{hz} Гц", "Стереозвук", "Большая батарея"]
    price = rng.randint(6990, 149990)
    return (
        "tablets",
        "Планшеты",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 2, 4),
        price,
        round(rng.uniform(3.7, 4.9), 2),
        rng.randint(30, 12000),
    )


def gen_laptop(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    title = f"Ноутбук {b} {rng.choice(['Legion', 'Vivobook', 'ThinkBook', 'Pavilion', 'Inspiron', 'Predator', 'Swift', 'IdeaPad', 'Galaxy Book'])} {rng.randint(10, 99)}"
    cpu = rng.choice(
        [
            "Intel Core Ultra 7 155H",
            "Intel Core i5-13500H",
            "Intel Core i7-13700H",
            "AMD Ryzen 7 7840HS",
            "AMD Ryzen 9 7940HS",
            "Apple M3 Pro",
            "Apple M2",
        ]
    )
    gpu = rng.choice(["RTX 4050", "RTX 4060", "RTX 4070", "Intel Arc", "Radeon 780M", "встроенная графика"])
    ram = rng.choice([8, 16, 32, 64])
    ssd = rng.choice([256, 512, 1024, 2048])
    scr = rng.choice(['14" 2.8K OLED 90 Гц', '15.6" FHD 144 Гц IPS', '16" WQXGA 165 Гц', '13.3" Retina'])
    specs = (
        f"{title}. Экран {scr}. Процессор {cpu}, дискретная графика {gpu}. Оперативная память DDR5 {ram} ГБ, SSD {ssd} ГБ. "
        f"Порты: {rng.choice(['2×USB-C TB4', 'USB-C + HDMI 2.1 + USB-A', 'USB4 + SD-картридер'])}. Wi‑Fi {rng.choice(['6', '6E', '7'])}, Bluetooth 5.3. "
        f"Клавиатура с подсветкой, тачпад прецизионный. Вес от {rng.uniform(1.1, 2.6):.2f} кг. Охлаждение {rng.choice(['двойные вентиляторы', 'vapor chamber', 'гибридное'])}. "
        f"Аудио: {rng.choice(['Dolby Atmos', 'Nahimic', 'Bang & Olufsen'])}. Веб-камера {rng.choice(['720p', '1080p', '1080p ИК'])} с шторкой."
    )
    pool = ["rtx_4060", "ddr5_ram", "tb4_port", "high_refresh_display", "oled_laptop", "evo_certified", "metal_chassis", "apple_silicon", "fanless", "wifi6"]
    hlines = [scr, f"{cpu}", f"RAM {ram} ГБ / SSD {ssd} ГБ", f"GPU {gpu}"]
    price = rng.randint(34990, 349990)
    return (
        "laptops",
        "Ноутбуки",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 3, 6),
        price,
        round(rng.uniform(3.9, 4.95), 2),
        rng.randint(40, 9000),
    )


def gen_audio(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    kind = rng.choice(["Наушники", "TWS-наушники", "Игровая гарнитура", "Портативная колонка", "USB-микрофон", "Студийный микрофон"])
    title = f"{kind} {b} {rng.choice(['Air', 'Pro', 'Max', 'Live', 'Pulse', 'Bass', 'Studio', 'X', 'Neo', 'Elite'])} {rng.randint(100, 9999)}"
    anc = rng.choice(["ANC до 45 дБ", "гибридный ANC", "без ANC", "прозрачность окружающего звука"])
    codecs = rng.choice(["SBC, AAC, aptX Adaptive, LDAC", "SBC, AAC", "SBC, AAC, LC3"])
    drivers = rng.choice(
        ["8 мм динамические", "10 мм композитные", "40 мм магнитные", "50 мм неодимовые"]
    )
    specs = (
        f"{title}. {anc}. Драйверы {drivers}. "
        f"Кодеки Bluetooth: {codecs}, версия BT {rng.choice(['5.2', '5.3', '5.4'])}. "
        f"Автономность до {rng.randint(6, 60)} ч, кейс до {rng.randint(12, 48)} ч (для TWS). Зарядка USB-C, быстрая зарядка {rng.choice(['да', '5 мин = 1 ч'])}. "
        f"Микрофоны: {rng.choice(['beamforming 3 шт.', 'двойной ENC', 'съёмный бум', 'капсюль конденсаторный 16 мм'])}. "
        f"Частотный диапазон {rng.choice(['20–20000 Гц', '15–22000 Гц', '20–40000 Гц'])}. Для колонки: мощность RMS {rng.randint(8, 80)} Вт, защита IP{rng.choice(['X4', 'X5', 'X6', '67'])}."
    )
    pool = ["wireless", "anc", "ldac", "multipoint_bt", "voice_assistant"]
    hlines = [anc, "Bluetooth", "USB-C зарядка", "Микрофон с шумодавом", codecs]
    price = rng.randint(1490, 89990)
    return (
        "audio",
        "Аудио",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 2, 4),
        price,
        round(rng.uniform(3.6, 4.95), 2),
        rng.randint(20, 35000),
    )


def gen_peripheral(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    kind = rng.choice(["Мышь", "Клавиатура", "Веб-камера", "Коврик", "Геймпад"])
    title = f"{kind} {b} {rng.choice(['Pro', 'Lite', 'X', 'G', 'K', 'C', 'Stream', 'Ultra'])}-{rng.randint(100, 9999)}"
    if "Мышь" in title:
        dpi = rng.choice([6400, 8000, 12000, 16000, 26000, 30000])
        specs = (
            f"{title}. Сенсор {rng.choice(['оптический', 'лазерный', 'HERO', 'Focus Pro 30K'])}, разрешение до {dpi} DPI, опрос {rng.choice([125, 250, 500, 1000])} Гц. "
            f"Переключатели {rng.choice(['Omron 20M', 'оптические', 'механические'])}. {rng.choice(['Проводная USB-C', 'Bluetooth + 2.4 ГГц', 'тройной режим'])}. "
            f"Вес {rng.randint(55, 140)} г, {rng.choice(['6', '8', '11'])} программируемых кнопок. Зарядка {rng.choice(['встроенная Li-Po', 'AA батарейки'])}."
        )
        pool = ["wireless", "silent_clicks", "darkfield_sensor", "mechanical"]
    elif "Клавиатура" in title:
        specs = (
            f"{title}. Раскладка {rng.choice(['полная', 'TKL', '60%', '75%'])}. Переключатели {rng.choice(['Cherry MX Red', 'Cherry MX Brown', 'Gateron Yellow', 'оптические', 'низкопрофильные'])}. "
            f"{rng.choice(['Hot-swap', 'пайка'])}. Подсветка RGB {rng.choice(['per-key', 'зональная', 'белая'])}. {rng.choice(['Проводная', 'Bluetooth 5.0', '2.4 ГГц + BT'])}. "
            f"Программное обеспечение {rng.choice(['есть', 'QMK/VIA', 'нет'])}."
        )
        pool = ["mechanical", "hotswap", "gasket_mount", "aluminum_case", "wireless"]
    elif "Веб-камера" in title:
        specs = (
            f"{title}. Разрешение {rng.choice(['1080p60', '1080p30', '4K30', '1440p60'])}, объектив {rng.choice(['стекло', 'пластик'])}. "
            f"Автофокус {rng.choice(['PDAF', 'фикс'])}. HDR, коррекция экспозиции. Угол {rng.choice([72, 78, 90, 103])}°. Крепление {rng.choice(['на монитор', 'штатив 1/4'])}. "
            f"Микрофоны стерео с шумоподавлением. Подключение USB-A/USB-C."
        )
        pool = ["wireless"]
    else:
        specs = (
            f"{title}. Материал {rng.choice(['ткань', 'хардпластик', 'гибрид'])}. Размер {rng.choice(['S', 'M', 'L', 'XL', 'XXL'])}. "
            f"Подсветка RGB: {rng.choice(['да', 'нет'])}. Совместимость с софтом {rng.choice(['iCUE', 'G HUB', 'универсально'])}."
        )
        pool = ["wireless", "mechanical"]
    hlines = ["Эргономика", "Для игр и работы", "Совместимость Windows/macOS", "USB подключение"]
    price = rng.randint(490, 34990)
    return (
        "peripherals",
        "Периферия ПК",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 2, 4),
        price,
        round(rng.uniform(3.5, 4.9), 2),
        rng.randint(10, 18000),
    )


def gen_display(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    inch = rng.choice([23.8, 24, 25, 27, 28, 31.5, 32, 34, 38, 49])
    title = f"Монитор {b} Ultra {rng.choice(['Vision', 'Gear', 'Edge', 'Pro'])} {inch}\""
    specs = (
        f"{title}. Панель {rng.choice(['IPS', 'Fast IPS', 'VA', 'OLED', 'QD-OLED'])}, разрешение {rng.choice(['FHD', 'QHD', 'WQHD', '4K UHD', 'UW-QHD'])}. "
        f"Частота {rng.choice([75, 100, 144, 165, 180, 240, 360])} Гц, отклик {rng.choice(['1 мс MPRT', '1 мс GtG', '0.03 мс OLED'])}. "
        f"{rng.choice(['G-Sync Compatible', 'FreeSync Premium', 'Adaptive-Sync'])}. Яркость {rng.randint(300, 450)} нит, HDR {rng.choice(['HDR10', 'DisplayHDR 400', 'DisplayHDR 600', 'нет'])}. "
        f"Порты {rng.choice(['HDMI 2.1 + DP 1.4', '2×HDMI + DP', 'USB-C 65 Вт PD + DP'])}. USB-hub {rng.choice(['нет', '2 порта', '4 порта'])}."
    )
    pool = ["nano_ips", "high_refresh", "hdr", "vrr_gsync", "hdmi21_gaming"]
    hlines = [f"{inch}″", "Игровой режим", "Низкая задержка", "HDR"]
    price = rng.randint(8990, 189990)
    return (
        "displays",
        "Мониторы",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 2, 5),
        price,
        round(rng.uniform(3.8, 4.92), 2),
        rng.randint(20, 8000),
    )


def gen_tv(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    inch = rng.choice([43, 50, 55, 65, 75, 85])
    title = f"Телевизор {b} QLED {inch}\" {rng.choice(['2023', '2024', '2025'])}"
    specs = (
        f"{title}. Разрешение {rng.choice(['4K UHD', '4K 120 Гц', '8K'])}. Подсветка {rng.choice(['mini-LED full array', 'QLED', 'OLED evo'])}. "
        f"Процессор изображения {rng.choice(['α9 Gen6', 'Neo Quantum 4K', 'X1 Ultimate', 'P5 AI'])}. HDMI 2.1 ×{rng.randint(2, 4)}, eARC. "
        f"Операционная система {rng.choice(['webOS', 'Tizen', 'Google TV', 'Android TV'])}. Звук {rng.choice(['2.1', '2.2.2', '5.1.2'])} с Dolby Atmos. "
        f"Игровой режим ALLM/VRR {rng.choice(['да', 'частично'])}. Потребление в режиме ожидания до {rng.choice([0.3, 0.5, 0.8])} Вт."
    )
    pool = ["hdr", "qled_panel", "hdmi21_gaming", "voice_assistant"]
    hlines = [f"{inch}″ 4K", "HDMI 2.1", "Smart TV", "Dolby Vision / HDR10+"]
    price = rng.randint(24990, 599990)
    return (
        "tvs",
        "Телевизоры",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 2, 4),
        price,
        round(rng.uniform(3.7, 4.88), 2),
        rng.randint(50, 12000),
    )


def gen_wearable(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    title = f"Смарт-часы {b} Watch {rng.choice(['Active', 'Pro', 'Ultra', 'GT', 'Sense', 'Fit'])} {rng.randint(3, 9)}"
    specs = (
        f"{title}. Дисплей {rng.choice(['AMOLED 1.4″', 'AMOLED 1.5″', 'LTPO 1.3″'])}, Always-On. "
        f"Датчики: {rng.choice(['ЧСС, SpO2, ЭКГ', 'ЧСС, SpO2', 'ЧСС, температура'])}. GPS {rng.choice(['двухдиапазонный', 'L1', 'L1+L5'])}. "
        f"Автономность до {rng.randint(2, 21)} дней, зарядка {rng.choice(['беспроводная магнитная', 'пиновая'])}. "
        f"Защита {rng.choice(['IP68', '5ATM', 'IP67'])}. NFC оплаты: {rng.choice(['да', 'нет'])}. Совместимость {rng.choice(['Android/iOS', 'только Android', 'только iOS'])}."
    )
    pool = ["wireless", "nfc", "voice_assistant"]
    hlines = ["AMOLED", "GPS", "Здоровье", "Водозащита"]
    price = rng.randint(3990, 79990)
    return (
        "wearables",
        "Смарт-часы и браслеты",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 2, 3),
        price,
        round(rng.uniform(3.8, 4.9), 2),
        rng.randint(30, 22000),
    )


def gen_pc_accessory(rng: random.Random) -> Tuple[Any, ...]:
    b = rng.choice(BRANDS)
    kind = rng.choice(
        [
            "USB-хаб",
            "Док-станция",
            "Подставка для ноутбука",
            "Кабель USB-C",
            "SSD внешний",
            "ИБП",
            "Сетевой фильтр",
            "Кронштейн VESA",
            "Подсветка корпуса ARGB",
            "Контроллер вентиляторов",
        ]
    )
    title = f"{kind} {b} {rng.choice(['Hub', 'Dock', 'Stand', 'Cable', 'Drive', 'Power'])} {rng.randint(20, 999)}"
    specs = (
        f"{title}. Назначение: {rng.choice(['дом/офис', 'игры', 'профессиональная работа'])}. "
        f"Порты: {rng.choice(['USB 3.2 Gen2×4', 'USB-C TB4×2 + USB-A×3', 'HDMI + DP + RJ45 + USB'])}. "
        f"Питание {rng.choice(['без БП', 'адаптер 65 Вт', 'адаптер 100 Вт', 'адаптер 180 Вт'])}. "
        f"Совместимость Windows/macOS/Linux. Материал {rng.choice(['алюминий', 'ABS+металл', 'сталь'])}. "
        f"Длина кабеля {rng.choice([0.5, 1, 1.5, 2])} м. Сертификации {rng.choice(['CE, FCC', 'Ростест'])}."
    )
    pool = ["wireless", "tb4_port", "wifi6"]
    hlines = ["Для ПК и ноутбуков", "USB-C", "Надёжное питание", "Металлический корпус"]
    price = rng.randint(390, 29990)
    return (
        "pc_accessories",
        "Аксессуары для ПК",
        b,
        title,
        specs,
        _hl(rng, hlines),
        _feat_json(rng, pool, 1, 3),
        price,
        round(rng.uniform(3.5, 4.85), 2),
        rng.randint(5, 9000),
    )


_GENERATORS = {
    "smartphones": gen_smartphone,
    "tablets": gen_tablet,
    "laptops": gen_laptop,
    "audio": gen_audio,
    "peripherals": gen_peripheral,
    "displays": gen_display,
    "tvs": gen_tv,
    "wearables": gen_wearable,
    "pc_accessories": gen_pc_accessory,
}


def _pick_category(rng: random.Random) -> str:
    r = rng.random()
    acc = 0.0
    for w, key, _ in CAT_WEIGHTS:
        acc += w
        if r <= acc:
            return key
    return CAT_WEIGHTS[-1][1]


def iter_device_rows(count: int, seed: int = 42) -> Iterator[Tuple[Any, ...]]:
    rng = random.Random(seed)
    for _ in range(count):
        key = _pick_category(rng)
        yield _GENERATORS[key](rng)


SQL_SCHEMA = """
PRAGMA journal_mode=WAL;
CREATE TABLE IF NOT EXISTS devices (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  category_key TEXT NOT NULL,
  category_label TEXT NOT NULL,
  brand TEXT NOT NULL,
  title TEXT NOT NULL,
  specs_text TEXT NOT NULL,
  highlights_json TEXT NOT NULL,
  features_json TEXT NOT NULL,
  price_rub INTEGER NOT NULL,
  avg_rating REAL NOT NULL,
  reviews_count INTEGER NOT NULL
);
CREATE VIRTUAL TABLE IF NOT EXISTS devices_fts USING fts5(
  title,
  specs_text,
  features_json,
  content='devices',
  content_rowid='id',
  tokenize='unicode61 remove_diacritics 1'
);
"""
