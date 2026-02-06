EASY_MAX_MINUTES = 30

# -----------------------------
# Allergen master list (Japan: 8 mandatory + 20 recommended)
# -----------------------------
ALLERGEN_NONE_CODE = "none"

ALLERGEN_MANDATORY_CODES = [
    "egg",
    "milk",
    "wheat",
    "buckwheat",
    "peanut",
    "shrimp",
    "crab",
    "walnut",
]

ALLERGEN_RECOMMENDED_CODES = [
    "abalone",
    "squid",
    "salmon_roe",
    "orange",
    "cashew_nut",
    "kiwifruit",
    "beef",
    "sesame",
    "salmon",
    "mackerel",
    "soybean",
    "chicken",
    "banana",
    "pork",
    "peach",
    "yam",
    "apple",
    "gelatin",
    "almond",
    "macadamia_nut",
]

ALLERGEN_LABELS = {
    # Mandatory (8)
    "egg": {"ja": "卵", "en": "Egg", "group": "mandatory"},
    "milk": {"ja": "乳", "en": "Milk", "group": "mandatory"},
    "wheat": {"ja": "小麦", "en": "Wheat", "group": "mandatory"},
    "buckwheat": {"ja": "そば", "en": "Buckwheat", "group": "mandatory"},
    "peanut": {"ja": "落花生", "en": "Peanut", "group": "mandatory"},
    "shrimp": {"ja": "えび", "en": "Shrimp", "group": "mandatory"},
    "crab": {"ja": "かに", "en": "Crab", "group": "mandatory"},
    "walnut": {"ja": "くるみ", "en": "Walnut", "group": "mandatory"},
    # Recommended (20)
    "abalone": {"ja": "あわび", "en": "Abalone", "group": "recommended"},
    "squid": {"ja": "いか", "en": "Squid", "group": "recommended"},
    "salmon_roe": {"ja": "いくら", "en": "Salmon roe", "group": "recommended"},
    "orange": {"ja": "オレンジ", "en": "Orange", "group": "recommended"},
    "cashew_nut": {"ja": "カシューナッツ", "en": "Cashew nut", "group": "recommended"},
    "kiwifruit": {"ja": "キウイフルーツ", "en": "Kiwifruit", "group": "recommended"},
    "beef": {"ja": "牛肉", "en": "Beef", "group": "recommended"},
    "sesame": {"ja": "ごま", "en": "Sesame", "group": "recommended"},
    "salmon": {"ja": "さけ", "en": "Salmon", "group": "recommended"},
    "mackerel": {"ja": "さば", "en": "Mackerel", "group": "recommended"},
    "soybean": {"ja": "大豆", "en": "Soybean", "group": "recommended"},
    "chicken": {"ja": "鶏肉", "en": "Chicken", "group": "recommended"},
    "banana": {"ja": "バナナ", "en": "Banana", "group": "recommended"},
    "pork": {"ja": "豚肉", "en": "Pork", "group": "recommended"},
    "peach": {"ja": "もも", "en": "Peach", "group": "recommended"},
    "yam": {"ja": "やまいも", "en": "Yam", "group": "recommended"},
    "apple": {"ja": "りんご", "en": "Apple", "group": "recommended"},
    "gelatin": {"ja": "ゼラチン", "en": "Gelatin", "group": "recommended"},
    "almond": {"ja": "アーモンド", "en": "Almond", "group": "recommended"},
    "macadamia_nut": {"ja": "マカダミアナッツ", "en": "Macadamia nut", "group": "recommended"},
}

ALLERGEN_ALLOWED_CODES = set(ALLERGEN_LABELS.keys())
