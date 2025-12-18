# game_data.py

# --- ULEPSZENIA (Type: 'click' lub 'auto') ---
UPGRADES_DATA = [
    {"id": 1, "type": "click", "name": "Lotion z Biedry", "cost": 25, "val": 1, "desc": "+1 Klik. Tani poślizg."},
    {"id": 2, "type": "auto", "name": "Chusteczka", "cost": 50, "val": 1, "desc": "+1 CPS. Sztywna."},
    {"id": 3, "type": "click", "name": "Lewa Ręka", "cost": 250, "val": 5, "desc": "+5 Klik. 'Obca' technika."},
    {"id": 4, "type": "auto", "name": "Folder 'Praca Domowa'", "cost": 600, "val": 8, "desc": "+8 CPS. 500GB danych."},
    {"id": 5, "type": "click", "name": "Skarpetki Programisty", "cost": 1500, "val": 20, "desc": "+20 Klik. +10 do kodowania."},
    {"id": 6, "type": "auto", "name": "Konto Premium", "cost": 3000, "val": 40, "desc": "+40 CPS. 4K 60FPS."},
    {"id": 7, "type": "click", "name": "Jelqing Masterclass", "cost": 10000, "val": 150, "desc": "+150 Klik. Bydlak rośnie."},
    {"id": 8, "type": "auto", "name": "Simp Tier 3 Sub", "cost": 30000, "val": 500, "desc": "+500 CPS. Ona wymieniła twoje imię."},
    {"id": 9, "type": "click", "name": "Goon Cave Setup", "cost": 150000, "val": 2000, "desc": "+2k Klik. Ekrany i LEDy."},
    {"id": 10, "type": "auto", "name": "AI Girlfriend", "cost": 500000, "val": 7000, "desc": "+7k CPS. Nigdy nie boli głowa."},
    {"id": 11, "type": "click", "name": "Mewing Streak", "cost": 5000000, "val": 50000, "desc": "+50k Klik. Gigachad jawline."},
    {"id": 12, "type": "auto", "name": "Ascendencja", "cost": 50000000, "val": 200000, "desc": "+200k CPS. Czysta energia."}
]

# --- TEKSTY KLIKANIA (Zależne od wyniku) ---
CLICK_TEXTS = {
    0: ["Ugh", "Ah", "Tak", "Jeszcze", "Mmm", "Mokro", "Szybciej"],
    1000: ["Cringe", "Sigma", "Rel", "Slay", "Gyat", "Baza", "Skibidi", "Essa"],
    50000: ["Spermiarz", "Wytrysk", "Gooning", "Edging", "Rizzler", "Simp", "Kutas"],
    1000000: ["RUCHAŃSKO", "CIPKA", "MOGGING", "SZMATA", "FEMBOY", "SIUSIAK", "ZALEWAM"],
    10000000: ["HARDCORE", "BRAINROT", "CUM", "ANAL", "GYAT LVL 99", "SKURWIEL", "BUKKAKE"]
}

# --- PARTICLES (Zależne od wyniku) ---
PARTICLE_THEMES = {
    0: ["💧", "💦", "⚪"],             # Start: Płyny
    2000: ["🍆", "🍌", "🥒", "🍄"],    # Warzywa
    20000: ["🍑", "🍩", "🌮", "🥯"],   # Jedzenie
    100000: ["🥵", "😈", "👅", "👄"],  # Horny
    500000: ["💊", "💉", "🚬", "🥃"],  # Używki
    2000000: ["🤡", "👺", "💩", "☠"],  # Brainrot
    10000000: ["💎", "👑", "💸", "🚀"] # Bogactwo
}

# --- RANGI ---
RANKS = {
    0: "Czysty Chłopiec", 500: "Początkujący Walikonik", 2500: "Koneser Stópek",
    10000: "Uzależniony od Porno", 50000: "Discord Moderator", 200000: "Certyfikowany Spermiarz",
    1000000: "CEO of Sex", 10000000: "GIGACHAD GOONER"
}

# --- COMBO ALERTS (System powiadomień czatu) ---
COMBO_BROADCASTS = {
    50: "zaczyna sapać... (Combo 50)",
    100: "ma już twardo w gaciach! (Combo 100)",
    200: "OCIEKA SPUSTEM! (Combo 200)",
    300: "ZARAZ EKSPLODUJE! (Combo 300)",
    500: "JEST BOGIEM SEXU! (Combo 500+)"
}