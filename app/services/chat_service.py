import re
from app.services.search_service import (
    clean_search_text,
    search_recipes_by_text,
    search_recipes_by_taste_profile,
    get_recipe_details,
    _extract_qualifiers,
    SYNONYM_INDEX,
    _extract_known_terms,
    taste_terms_for,
)
import random

USER_SESSIONS = {}
PAGE_SIZE = 5


def is_japanese(text: str) -> bool:
    return bool(re.search(r'[\u3000-\u303f\u3040-\u309f\u30a0-\u30ff\uff00-\uff9f\u4e00-\u9faf]', text or ""))


# -----------------------------
# Q&A / Trigger responses
# -----------------------------
QA_TRIGGERS = {
    "greeting": {
        "en": ["hi", "hii", "hello", "hey", "heyy", "yo", "hola", "let's cook together"],
        "ja": ["こんにちは", "こんばんは", "おはよう", "やあ", "もしもし", "一緒に作るぞ"],
    },
    "help": {
        "en": ["help", "how to use", "what can you do", "cook", "i am hungry", "cook for me", "what should i cook today"],
        "ja": ["使い方", "ヘルプ", "何ができる", "何かつくって", "何作ったら良いかなあ"],
    },
    "thanks": {
        "en": ["thanks", "thank you", "thx", "ty"],
        "ja": ["ありがとう", "サンキュー", "感謝"],
    },
    "sad": {
        "en": ["im sad", "i am sad", "tired", "exhausted", "bad day", "depressed"],
        "ja": ["疲れた", "しんどい", "つらい", "悲しい"],
    },
    "hungry": {
        "en": ["hungry", "starving", "so hungry"],
        "ja": ["お腹すいた", "腹減った", "おなかすいた"],
    },
    "rude": {
        "en": ["fuck you", "fuck u", "stupid", "idiot"],
        "ja": ["うるさい", "ばか","バーカ", "あほ", "クソ", "アホ", "くそ"],
    },
    "reset": {
        "en": ["reset", "restart", "start over"],
        "ja": ["リセット", "最初から", "やり直し"],
    },
}

QA_TRIGGERS.update({
    "healthy": {
        "en": ["healthy", "low calorie", "light meal", "clean eating", "fit meal"],
        "ja": ["ヘルシー", "低カロリー", "あっさり", "健康", "軽め"],
    },
    "diet_plan": {
        "en": ["diet plan", "weight loss", "cutting", "lose weight", "fat loss"],
        "ja": ["ダイエット", "減量", "痩せたい", "脂肪落とし", "食事管理"],
    },
    "muscle_meal": {
        "en": ["muscle", "muscle growth", "bulk", "bulking", "high protein", "protein meal", "gym meal"],
        "ja": ["筋肉", "筋肥大", "増量", "高タンパク", "たんぱく質", "ジム飯"],
    },
    "vegetarian": {
        "en": ["vegetarian", "veggie", "no meat", "plant based"],
        "ja": ["ベジタリアン", "菜食", "肉なし", "プラントベース"],
    },
    "sick_meal": {
        "en": ["sick", "not feeling well", "flu", "cold", "stomach ache", "recovery meal"],
        "ja": ["風邪", "具合悪い", "体調悪い", "お腹痛い", "病気", "回復食"],
    },
    "kid_meal": {
        "en": ["kid meal", "for kids", "child meal", "kids food"],
        "ja": ["子供", "こども", "子ども", "キッズ", "幼児食"],
    },
    "elderly_meal": {
        "en": ["old people meal", "elderly meal", "for seniors", "soft food"],
        "ja": ["高齢者", "お年寄り", "シニア", "やわらかい", "噛みやすい"],
    },
    "breakfast": {
        "en": ["breakfast", "morning meal", "morning"],
        "ja": ["朝ごはん", "朝ご飯", "朝食"],
    },
    "lunch": {
        "en": ["lunch", "noon meal", "midday"],
        "ja": ["昼ごはん", "昼ご飯", "昼食"],
    },
    "dinner": {
        "en": ["dinner", "evening meal", "supper", "night meal"],
        "ja": ["夜ごはん", "夜ご飯", "夕飯", "晩ごはん", "晩ご飯"],
    },
    "taste_spicy": {
        "en": ["spicy", "hot", "chili", "burning", "spice"],
        "ja": ["辛い", "激辛", "旨辛", "唐辛子"],
    },
    "taste_sweet": {
        "en": ["sweet", "sugary", "honey", "dessert"],
        "ja": ["甘い", "あまい", "スイーツ"],
    },
    "taste_sour": {
        "en": ["sour", "tangy", "lemon", "vinegar"],
        "ja": ["酸っぱい", "すっぱい", "レモン", "お酢"],
    },
})

QA_TRIGGERS.setdefault("quick_meal", {"en": [], "ja": []})

QA_TRIGGERS["quick_meal"]["en"].extend([
    "quick food",
    "easy food",
    "fast food at home",
    "lazy meal",
    "simple meal",
    "instant meal",
    "emergency food",
    "late night food",
    "after work meal",
    "tired to cook",
    "dont want to cook",
    "don't want to cook",
    "too tired to cook",
])

QA_TRIGGERS["quick_meal"]["ja"].extend([
    "手軽",
    "ラクなごはん",
    "すぐ食べたい",
    "めんどくさい",
    "作りたくない",
    "疲れてる",
    "仕事終わり",
    "夜遅い",
    "簡単ごはん",
])


# -----------------------------
# i18n messages
# -----------------------------
I18N = {
    "en": {
        "ask_photo_or_keyword": "Please send a photo or type a recipe keyword.",
        "please_search_first": "Please search first.",
        "all_done": "That's all!",
        "invalid_number": "Please choose a valid number from the list.",
        "no_match": "No recipes found for '{query}'.",
        "no_match_image": "📸 I see **{label}** ({conf}%), but found no recipes for '{query}'.",
        "list_header": "🔎 Found {total} recipes for **'{query}'**:\n\n",
        "list_more_hint": "\n👉 Type **next** / **more** / **次** for more.",
        "list_pick_hint": "\n👉 Type a **number** (1-5) to open a recipe.",
        "ask_flavor": "**What flavor are you in the mood for?**\n\nSpicy\nSweet\nSour\nSavory",
        "no_flavor_match": "No matches. Try simple words like 'beef', 'egg', 'tofu'.",
        "identified_prefix": "📸 Identified: **{label}**\n\n",

        # English comment: photo-only fallback message
        "ai_unclear_photo": "📸 I couldn't recognize the food clearly. Please try a clearer photo or type a keyword (example: chicken, pork, egg). (Confidence: {conf}%)",
    },
    "ja": {
        "ask_photo_or_keyword": "写真を送るか、レシピのキーワードを入力してね。",
        "please_search_first": "先に検索してね。",
        "all_done": "これ以上はないよ！",
        "invalid_number": "リストの番号を選んでね。",
        "no_match": "「{query}」のレシピが見つからなかったよ。",
        "no_match_image": "📸 **{label}** っぽい（{conf}%）けど、「{query}」のレシピは見つからなかったよ。",
        "list_header": "🔎 「{query}」で **{total}件** 見つかったよ：\n\n",
        "list_more_hint": "\n👉 続きを見るなら「次」/「もっと」って送ってね。",
        "list_pick_hint": "\n👉 詳細を見るなら番号（1〜5）を送ってね。",
        "ask_flavor": "今どんな味が食べたい？\n\n辛い\n甘い\n酸っぱい\nしょっぱい",
        "no_flavor_match": "見つからなかったよ。簡単な単語（例：beef / egg / tofu）で試してね。",
        "identified_prefix": "📸 判定：**{label}**\n\n",

        # English comment: keep message Japanese for UI
        "ai_unclear_photo": "📸 食材がはっきり判定できなかったよ。もっと明るく近い写真にするか、キーワード（例：chicken / pork / egg）も一緒に送ってね。（信頼度：{conf}%）",
    }
}

# -----------------------------
# i18n replies (multiple + emotional + emojis)
# -----------------------------
I18N["en"].update({
    "greeting": [
        "Hi! 👋 What are we cooking today? 🍳😊",
        "Heyyy 😄 Feeling hungry or just saying hi? 🍔",
        "Hello! 👀 Ready to make something tasty? 😋",
    ],
    "help": [
        "I got you 😌🍽️\n• Type a recipe keyword 📝\n• Send a food photo 📸\n• Say next / more 👉\n• Type 1–5 for details 🔢",
        "Not sure what to eat? 😋 Just tell me or send a pic 📸🍜",
    ],
    "thanks": [
        "Anytime! 😊 Happy cooking 🍳✨",
        "You’re welcomeee 😄 Let’s eat good today 🍕",
    ],
    "sad": [
        "Aww 😔 that sounds rough… how about some comfort food? 🍲💛",
        "Come here 🫂 Food won’t fix everything, but it helps a bit 🍜",
    ],
    "hungry": [
        "OKAY OKAY 😤🍔 let’s fix that hunger right now!",
        "I hear you 😋🍽️ what are you craving?",
    ],
    "rude": [
        "LOL chill 😌 fuck u too 😘",
        "HAHA okay bestie 😆 fuck u too 💅",
        "😌 noted. anyway… what are we cooking?",
    ],
    "reset_done": [
        "All reset 🔄✨ Fresh start! What do you want to eat? 🍽️",
        "Clean slate 😌 Tell me what you’re craving 🍕",
    ],
    "time_quick_prompt": "This dish can take some time. If you’re in a hurry, I can show recipes you can make in 30 minutes or less. Would you like to see them?",
    "time_quick_ask": "Sure! What do you want to cook? Send a photo or tell me the ingredient/meat name.",
    "time_quick_no": "Got it. If you want a faster option later, just tell me.",
    "guide_calories": "Got it: {base}. Which calories do you want?\n\n1. High\n2. Low\n3. Either",
    "guide_time": "How long should it take?\n\n1. Short (≤30 mins)\n2. Long (>30 mins)\n3. Either",
    "guide_taste": "What taste do you want?\n\n1. Spicy\n2. Sweet\n3. Sour\n4. Savory\n5. Either",
    "guide_invalid": "Please choose a number from the list.",
})

I18N["ja"].update({
    "greeting": [
        "こんにちは！😊 今日は何を食べたい？🍱",
        "やあ〜 👋 お腹すいてる？😋",
        "こんばんは 🌙 美味しいもの作ろ！🍳",
    ],
    "help": [
        "できることはこちら👇😌\n・キーワード検索 📝\n・写真で検索 📸\n・「次」「もっと」 👉\n・番号（1〜5）で詳細 🔢",
        "迷ってる？🤔 食材名か写真を送ってね 📸🍅",
    ],
    "thanks": [
        "どういたしまして！😊 楽しく料理しよう 🍳✨",
        "こちらこそ〜 😄 また聞いてね 🍽️",
    ],
    "sad": [
        "そっか… 😔 無理しないでね。温かい料理どう？🍲💛",
        "疲れたよね 🫂 美味しいもの一緒に考えよ 🍜",
    ],
    "hungry": [
        "はいはい 😆🍚 今すぐ美味しいの探そ！",
        "お腹すいたね〜 😋 何食べたい？",
    ],
    "rude": [
        "はいはい 😌 fuck u too 💅笑",
        "うんうん 😆 じゃあ次いこう？🍳",
    ],
    "reset_done": [
        "リセット完了 🔄✨ 何を作る？🍱",
        "最初からだよ〜 😌 今日は何食べる？",
    ],
    "time_quick_prompt": "この料理は時間がかかります。お急ぎなら30分以内で作れる他の料理があります。見てみたいですか？",
    "time_quick_ask": "了解！何を作りたい？写真またはお肉の名前を送ってね。",
    "time_quick_no": "了解！また早く作れるのが必要なら教えてね。",
    "guide_calories": "「{base}」だね。カロリーはどっち？\n\n1. 高い\n2. 低い\n3. こだわらない",
    "guide_time": "調理時間は？\n\n1. 短い（30分以内）\n2. 長い（30分超）\n3. こだわらない",
    "guide_taste": "味の好みは？\n\n1. 辛い\n2. 甘い\n3. 酸っぱい\n4. しょっぱい\n5. こだわらない",
    "guide_invalid": "番号で選んでね。",
})

I18N["en"].update({
    "healthy": [
        "Healthy mode 🥗✨ Tell me what ingredients you have (or send a photo 📸) and I’ll suggest light recipes 😋",
        "Let’s keep it light 💚 What do you have—chicken, tofu, eggs, veggies? 🥦🍗🥚",
    ],
    "diet_plan": [
        "Diet plan mode 📉🔥 Want *weight loss* or *maintenance*? Tell me your goal + ingredients 🥗",
        "Okay! 😌 For fat loss: lean protein + veggies + less oil 🥗🍗 Want breakfast/lunch/dinner ideas?",
    ],
    "muscle_meal": [
        "Muscle meal mode 💪🏋️ High-protein time! What do you have—chicken, eggs, tofu, tuna? 🍗🥚🥫",
        "Bulk / gym meal 🔥 Aim: protein + carbs + veggies 🍚🍗🥦 Send ingredients or a photo 📸",
    ],
    "vegetarian": [
        "Vegetarian mode 🌱😋 Tofu, beans, mushrooms are your besties 🍄🫘 Want quick or full meal?",
        "No meat? No problem 🌿 Tell me what veggies/beans you have 🥦🍅",
    ],
    "sick_meal": [
        "Aww 😷💛 Let’s go gentle: soup, porridge, warm tea 🍲🍵 What symptoms—cold or stomach?",
        "Feel better soon 🫂 Soft + warm foods help: congee, miso soup, noodles 🍜",
    ],
    "kid_meal": [
        "Kids meal mode 👶🍱 Easy + yummy! Mild flavors, soft texture 😋 What ingredients do you have?",
        "For kids 😄 Try simple rice/egg/chicken/veggies 🍚🥚🍗",
    ],
    "elderly_meal": [
        "Elderly-friendly meal 👵🍲 Soft, easy-to-chew foods: soups, steamed dishes, tofu 💛",
        "Let’s make it gentle 😌 Less salt + soft texture 🍲 Tell me ingredients!",
    ],
    "breakfast": [
        "Breakfast time 🍳☀️ Want quick (5–10 min) or proper breakfast? 😋",
        "Morning meal vibes ☕🥚 Tell me what you have: eggs, bread, rice, yogurt? 🍞🍚",
    ],
    "lunch": [
        "Lunch idea 🍱✨ Quick and filling—what ingredients do you have? 😋",
        "Midday meal 🥪🍜 Tell me if you want light or heavy lunch 😄",
    ],
    "dinner": [
        "Dinner time 🌙🍲 Comfort food or healthy dinner? 😋",
        "Evening meal 🍛✨ Tell me your mood: spicy 🔥 or light 🥗?",
    ],
    "taste_spicy": [
        "Spicy mood 🔥😈 Say less! What protein do you have—chicken, beef, tofu? 🍗🥩🌱",
        "Okay spice lover 🌶️🔥 Want noodles 🍜, rice 🍚, or soup 🍲?",
    ],
    "taste_sweet": [
        "Sweet mood 🍯😋 Are we talking dessert 🍰 or sweet-savory dish? 🍗🍯",
        "Sweet vibes ✨🍫 Tell me what you want: snack, drink, or meal 😄",
    ],
    "taste_sour": [
        "Sour mood 🍋😋 Want something tangy—lemon/vinegar style? 🍋🥗",
        "Tangy cravings 😆🍋 Noodles 🍜 or salad 🥗?",
    ],
})

I18N["ja"].update({
    "healthy": [
        "ヘルシーモード 🥗✨ 食材を教えて（または写真📸）→ あっさりレシピ提案するよ 😋",
        "軽めにいこ〜 💚 鶏むね/豆腐/卵/野菜ある？🍗🌱🥚🥦",
    ],
    "diet_plan": [
        "ダイエット食モード 📉🔥 目的は「減量」？それとも「維持」？食材も教えてね 🥗",
        "減量なら😌 低脂質＋高タンパク＋野菜 🥗🍗  朝/昼/夜どれ？",
    ],
    "muscle_meal": [
        "筋肉メシ 💪🏋️ 高タンパクいこ！鶏肉/卵/豆腐/ツナある？🍗🥚🌱🥫",
        "ジム飯🔥 たんぱく質＋炭水化物＋野菜 🍚🍗🥦 写真📸でもOK！",
    ],
    "vegetarian": [
        "ベジモード 🌱😋 豆腐・豆・きのこ最強 🍄🫘 早いのがいい？しっかり？",
        "お肉なしOK 🌿 ある野菜や豆を教えてね 🥦🍅",
    ],
    "sick_meal": [
        "大丈夫？😷💛 優しいごはん：おかゆ・スープ・うどん 🍲🍜 風邪？お腹？",
        "早く良くなってね 🫂 温かくて柔らかいのがいいよ 🍲",
    ],
    "kid_meal": [
        "子ども向けごはん 👶🍱 優しい味＋柔らかめが安心 😋 食材ある？",
        "キッズごはん 😄 卵・ごはん・鶏肉・野菜が鉄板 🍚🥚🍗",
    ],
    "elderly_meal": [
        "高齢者向けごはん 👵🍲 噛みやすい・飲み込みやすいのが◎ 豆腐/煮物/スープ 💛",
        "やさしめに😌 薄味＋柔らかい食感 🍲 食材教えてね！",
    ],
    "breakfast": [
        "朝ごはん 🍳☀️ 5〜10分で作る？ちゃんと作る？😋",
        "朝の気分 ☕🥚 卵/パン/ごはん/ヨーグルトある？🍞🍚",
    ],
    "lunch": [
        "昼ごはん 🍱✨ さっと作る？しっかり食べる？😋",
        "お昼どうする？🥪🍜 軽め or ガッツリ？😄",
    ],
    "dinner": [
        "夜ごはん 🌙🍲 こってり？ヘルシー？😋",
        "夕飯 🍛✨ 辛い🔥？あっさり🥗？",
    ],
    "taste_spicy": [
        "辛いのいこ🔥😈 たんぱく質は何ある？鶏/牛/豆腐？🍗🥩🌱",
        "辛党だね🌶️🔥 麺🍜？ごはん🍚？スープ🍲？",
    ],
    "taste_sweet": [
        "甘い気分 🍯😋 スイーツ🍰？それとも甘辛おかず？🍗🍯",
        "甘めのやつね ✨🍫 おやつ？ドリンク？ごはん？😄",
    ],
    "taste_sour": [
        "酸っぱいのいこ🍋😋 レモン/お酢系が好き？🥗",
        "さっぱりしたいね😆🍋 麺🍜？サラダ🥗？",
    ],
})

I18N["en"]["quick_meal"] = [
    "Got you ⏱️😌 Let’s do a quick meal! 5–10 mins okay? 🍳✨ What ingredients do you have?",
    "Busy mode ON ⚡🍽️ Eggs, rice, noodles, or bread? Tell me what’s in your kitchen 😋",
    "No time? No problem 😎⏱️ Send a photo 📸 or name 1–2 ingredients and I’ll make it fast!",
]

I18N["ja"]["quick_meal"] = [
    "時短モード⏱️😌 5〜10分で作れるよ！🍳 何の食材ある？",
    "忙しいね⚡🍽️ 卵・ごはん・麺・パンある？😋",
    "時間ない時こそ任せて😎⏱️ 写真📸か食材名送って！",
]

def t(lang: str, key: str, **kwargs) -> str:
    lang = "ja" if lang == "ja" else "en"
    template = I18N[lang].get(key, "")

    # English comment: if template is a list, pick one randomly
    if isinstance(template, list):
        template = random.choice(template) if template else ""

    try:
        return template.format(**kwargs)
    except Exception:
        return template

def _match_trigger(lang: str, msg_lower: str) -> str | None:
    """
    English comment:
    Return trigger key if msg matches.
    Avoid false positives like 'this' containing 'hi'.
    """
    if not msg_lower:
        return None

    for key, langs in QA_TRIGGERS.items():
        phrases = langs.get(lang, []) + langs.get("en", [])  # allow fallback
        for p in phrases:
            p = (p or "").strip().lower()
            if not p:
                continue

            # Japanese: substring matching is fine
            if lang == "ja":
                if p in msg_lower:
                    return key
                continue

            # english : short words should match as whole words
            if " " in p or len(p) >= 4:
                if p in msg_lower:
                    return key
            else:
                if re.search(rf"\b{re.escape(p)}\b", msg_lower):
                    return key

    return None

def _reset_session(user_id: int, lang: str):
    USER_SESSIONS[user_id] = {
        "state": None,
        "results": [],
        "offset": 0,
        "last_query": "",
        "last_base_query": "",
        "last_qualifiers": {},
        "quick_base_query": "",
        "lang": lang,
    }


def _get_session(user_id: int) -> dict:
    if user_id not in USER_SESSIONS:
        USER_SESSIONS[user_id] = {
            "state": None,
            "results": [],
            "offset": 0,
            "last_query": "",
            "last_base_query": "",
            "last_qualifiers": {},
            "quick_base_query": "",
            "lang": "en",
        }
    return USER_SESSIONS[user_id]


def _merge_qualifiers(prev: dict, new: dict) -> dict:
    merged = dict(prev or {})

    if new.get("easy"):
        merged["easy"] = True
        merged["hard"] = False
    if new.get("hard"):
        merged["hard"] = True
        merged["easy"] = False
    if new.get("low_calorie"):
        merged["low_calorie"] = True
        merged["high_calorie"] = False
    if new.get("high_calorie"):
        merged["high_calorie"] = True
        merged["low_calorie"] = False

    return merged


def _apply_diet_mode(flags: dict, diet_mode: str | None, has_query: bool) -> dict:
    if not has_query:
        return flags
    mode = (diet_mode or "").strip().lower()
    if mode not in {"diet", "low", "true", "1", "yes"}:
        return flags
    if flags.get("high_calorie") or flags.get("low_calorie"):
        return flags
    updated = dict(flags)
    updated["low_calorie"] = True
    return updated


def _extract_ingredient_terms(text: str) -> list[str]:
    if not text:
        return []
    known = _extract_known_terms(text)
    if known:
        return known
    tokens = text.split()
    return [t for t in tokens if t in SYNONYM_INDEX]


def _detect_taste(msg_lower: str) -> str | None:
    if any(w in msg_lower for w in ["spicy", "hot", "chili", "辛い", "激辛", "旨辛"]):
        return "spicy"
    if any(w in msg_lower for w in ["sweet", "sugar", "honey", "甘い", "あまい"]):
        return "sweet"
    if any(w in msg_lower for w in ["sour", "acid", "lemon", "酸っぱい", "すっぱい"]):
        return "sour"
    if any(w in msg_lower for w in ["salty", "salt", "savory", "しょっぱい"]):
        return "salty"
    return None


def _taste_profile_matches(profile: str | None, taste: str | None) -> bool:
    if not profile or not taste:
        return False
    terms = taste_terms_for(taste)
    if not terms:
        return False
    profile_lower = profile.lower()
    for term in terms:
        if term.isascii():
            if term in profile_lower:
                return True
        else:
            if term in profile:
                return True
    return False


def _filter_results_by_taste(results: list[dict], taste: str | None) -> list[dict]:
    if not results or not taste:
        return results
    filtered = [r for r in results if _taste_profile_matches(r.get("taste_profile"), taste)]
    return filtered


def _next_guide_state(qualifiers: dict) -> str:
    if not qualifiers.get("calorie_done"):
        return "GUIDE_CALORIES"
    if not qualifiers.get("time_done"):
        return "GUIDE_TIME"
    return "GUIDE_DONE"


def _build_query_from_guide(guide: dict) -> str:
    if not guide:
        return ""
    tokens = []
    base = (guide.get("base_query") or "").strip()
    if base:
        tokens.append(base)

    q = guide.get("qualifiers") or {}
    if q.get("low_calorie"):
        tokens.append("low calorie")
    if q.get("high_calorie"):
        tokens.append("high calorie")
    if q.get("easy"):
        tokens.append("easy")
    if q.get("hard"):
        tokens.append("hard")
    return " ".join(tokens).strip()


def _prompt_for_state(lang: str, state: str, base: str = "") -> str:
    if state == "GUIDE_CALORIES":
        return t(lang, "guide_calories", base=base or "this ingredient")
    if state == "GUIDE_TIME":
        return t(lang, "guide_time")
    return t(lang, "guide_invalid")


def _should_direct_ingredient_search(msg_lower: str) -> bool:
    if not msg_lower:
        return False
    patterns = [
        # Japanese
        "あります", "ある", "持って", "持ってる", "持っています",
        "これで", "この食材で", "で作れる", "何作れる", "何が作れる", "作れますか",
        "作れる", "料理を作れる", "作りたい",
        # English
        "i have", "we have", "have only", "with this", "with these",
        "what can i make", "what can i cook", "what can we make", "what can we cook",
        "using", "ingredients",
    ]
    return any(p in msg_lower for p in patterns)


def _is_time_question(msg_lower: str) -> bool:
    if not msg_lower:
        return False
    # Japanese time-taking questions
    if "時間" in msg_lower and any(k in msg_lower for k in ["かか", "長", "どれくらい", "どのくらい"]):
        return True
    # English
    if any(k in msg_lower for k in ["how long", "takes time", "time to cook", "long time"]):
        return True
    return False


def _parse_yes_no(msg_lower: str, choice: int | None) -> bool | None:
    if choice == 1:
        return True
    if choice == 2:
        return False
    if any(w in msg_lower for w in ["yes", "yeah", "yep", "ok", "okay", "sure", "はい", "うん", "見たい", "見てみたい"]):
        return True
    if any(w in msg_lower for w in ["no", "nope", "nah", "いいえ", "いらない", "不要", "見ない"]):
        return False
    return None


def _parse_guide_calorie(msg_lower: str, choice: int | None) -> str | None:
    if choice in {1, 2, 3}:
        return "high" if choice == 1 else "low" if choice == 2 else "any"
    if any(w in msg_lower for w in ["high", "高", "高い", "高カロリー"]):
        return "high"
    if any(w in msg_lower for w in ["low", "低", "低い", "低カロリー"]):
        return "low"
    if any(w in msg_lower for w in ["either", "any", "どちらでも", "こだわらない", "なんでも"]):
        return "any"
    return None


def _parse_guide_time(msg_lower: str, choice: int | None) -> str | None:
    if choice in {1, 2, 3}:
        return "short" if choice == 1 else "long" if choice == 2 else "any"
    if any(w in msg_lower for w in ["short", "quick", "fast", "短", "短い", "時短"]):
        return "short"
    if any(w in msg_lower for w in ["long", "slow", "長", "長い"]):
        return "long"
    if any(w in msg_lower for w in ["either", "any", "どちらでも", "こだわらない", "なんでも"]):
        return "any"
    return None


def _parse_guide_taste(msg_lower: str, choice: int | None) -> str | None:
    if choice in {1, 2, 3, 4, 5}:
        return (
            "spicy" if choice == 1 else
            "sweet" if choice == 2 else
            "sour" if choice == 3 else
            "salty" if choice == 4 else
            "any"
        )
    if any(w in msg_lower for w in ["spicy", "hot", "chili", "辛", "辛い", "激辛", "旨辛"]):
        return "spicy"
    if any(w in msg_lower for w in ["sweet", "sugar", "honey", "甘", "甘い", "あまい"]):
        return "sweet"
    if any(w in msg_lower for w in ["sour", "acid", "lemon", "酸", "酸っぱい", "すっぱい"]):
        return "sour"
    if any(w in msg_lower for w in ["salty", "salt", "savory", "しょっぱい"]):
        return "salty"
    if any(w in msg_lower for w in ["either", "any", "どちらでも", "こだわらない", "なんでも"]):
        return "any"
    return None


def _format_list(lang: str, results, offset: int, query: str) -> str:
    batch = results[offset: offset + PAGE_SIZE]
    if not batch:
        return t(lang, "no_match", query=query)

    msg = t(lang, "list_header", total=len(results), query=query)

    for i, r in enumerate(batch, start=1):
        kcal = r.get("calories")

        # normalize kcal (handles int/float/"410"/"410 kcal")
        kcal_text = "-"
        if kcal not in (None, 0, "0", ""):
            try:
                if isinstance(kcal, str):
                    s = kcal.strip().lower()
                    # If already contains 'kcal', extract number and rebuild cleanly
                    if "kcal" in s:
                        m = re.search(r"(\d+(?:\.\d+)?)", s)
                        kcal_text = f"{int(float(m.group(1)))} kcal" if m else "-"
                    else:
                        kcal_text = f"{int(float(s))} kcal"
                else:
                    kcal_text = f"{int(float(kcal))} kcal"
            except Exception:
                kcal_text = "-"

        easy_tag = ""
        if r.get("is_easy"):
            easy_tag = " | Easy" if lang == "en" else " | 簡単"

        msg += f"{i}. {r['title']} ({kcal_text}{easy_tag})\n"

    if offset + PAGE_SIZE < len(results):
        msg += t(lang, "list_more_hint")

    msg += t(lang, "list_pick_hint")
    return msg



def _parse_choice_number(msg: str):
    m = re.search(r"\b(\d+)\b", msg or "")
    return int(m.group(1)) if m else None


def process_chat_request(
    user_id: int,
    user_message: str,
    image_data=None,
    offset=None,
    diet_mode: str | None = None,
    analytics_mode: bool = False,
    user_allergens: list[str] | None = None,
):
    session = _get_session(user_id)

    msg = (user_message or "").strip()
    msg_lower = msg.lower()
    next_words = {"next", "more", "page", "次", "つぎ", "もっと"}
    explicit_taste = _detect_taste(msg_lower)

    detected_lang = "ja" if is_japanese(msg) else None
    choice = _parse_choice_number(msg_lower)

    if detected_lang:
        lang = "ja"
    elif (msg_lower in next_words) or (choice is not None) or (msg.strip() == ""):
        lang = session.get("lang", "en")
    else:
        lang = "en"

    session["lang"] = lang
    USER_SESSIONS[user_id] = session

    if isinstance(offset, int) and offset >= 0:
        session["offset"] = offset
        USER_SESSIONS[user_id] = session

    # -----------------------------
    # 0) Quick time suggestion confirm
    # -----------------------------
    if session.get("state") == "WAITING_QUICK_CONFIRM":
        yn = _parse_yes_no(msg_lower, choice)
        if yn is None:
            # If user typed a new query, exit this state and continue normally
            session["state"] = None
            session["quick_base_query"] = ""
            USER_SESSIONS[user_id] = session
        elif yn is False:
            session["state"] = None
            session["quick_base_query"] = ""
            USER_SESSIONS[user_id] = session
            return {"reply": t(lang, "time_quick_no"), "action": "IDLE"}
        else:
            session["state"] = "WAITING_QUICK_QUERY"
            session["quick_base_query"] = ""
            USER_SESSIONS[user_id] = session
            return {"reply": t(lang, "time_quick_ask"), "action": "IDLE"}

    # -----------------------------
    # 1) Guided filter flow
    # -----------------------------
    if str(session.get("state", "")).startswith("GUIDE_"):
        guide = session.get("guide") or {}
        qualifiers = guide.get("qualifiers") or {}
        state = session.get("state")

        # If user types a new base query during the guide, restart the guide flow.
        override = False

        if state == "GUIDE_CALORIES":
            selection = _parse_guide_calorie(msg_lower, choice)
            if selection is None:
                new_stripped, _ = _extract_qualifiers(msg)
                new_text_query = clean_search_text(new_stripped)
                if new_text_query:
                    override = True
                else:
                    return {"reply": t(lang, "guide_invalid"), "action": "IDLE"}
            else:
                qualifiers["calorie_done"] = True
                if selection == "high":
                    qualifiers["high_calorie"] = True
                elif selection == "low":
                    qualifiers["low_calorie"] = True
        elif state == "GUIDE_TIME":
            selection = _parse_guide_time(msg_lower, choice)
            if selection is None:
                new_stripped, _ = _extract_qualifiers(msg)
                new_text_query = clean_search_text(new_stripped)
                if new_text_query:
                    override = True
                else:
                    return {"reply": t(lang, "guide_invalid"), "action": "IDLE"}
            else:
                qualifiers["time_done"] = True
                if selection == "short":
                    qualifiers["easy"] = True
                elif selection == "long":
                    qualifiers["hard"] = True
        elif state == "GUIDE_TASTE":
            # Taste is no longer prompted; reset the guide flow.
            override = True

        if override:
            session["state"] = None
            session["guide"] = {}
            USER_SESSIONS[user_id] = session
        else:
            guide["qualifiers"] = qualifiers
            session["guide"] = guide

            next_state = _next_guide_state(qualifiers)
            session["state"] = next_state

            if next_state != "GUIDE_DONE":
                USER_SESSIONS[user_id] = session
                return {"reply": _prompt_for_state(lang, next_state, guide.get("base_query", "")), "action": "IDLE"}

        if not override:
            # Run search with collected filters
            query = _build_query_from_guide(guide)
            if not query:
                session["state"] = None
                session["guide"] = {}
                USER_SESSIONS[user_id] = session
                return {"reply": t(lang, "ask_photo_or_keyword"), "action": "IDLE"}

            taste = (guide.get("qualifiers") or {}).get("taste")
            found = search_recipes_by_text(user_id, query, taste=taste)
            found = _filter_results_by_taste(found, taste)
            if not found:
                session["state"] = None
                session["guide"] = {}
                USER_SESSIONS[user_id] = session
                return {"reply": t(lang, "no_match", query=query), "action": "NO_MATCH"}

            session["results"] = found
            session["offset"] = 0
            session["last_query"] = query
            base_stripped, base_flags = _extract_qualifiers(query)
            base_query = clean_search_text(base_stripped)
            if base_query:
                session["last_base_query"] = base_query
            session["last_qualifiers"] = base_flags
            session["state"] = None
            session["guide"] = {}
            USER_SESSIONS[user_id] = session

            return {"reply": _format_list(lang, found, 0, query), "action": "LIST"}

    # -----------------------------
    # 1) Time question prompt
    # -----------------------------
    if _is_time_question(msg_lower):
        base = session.get("last_base_query") or ""
        if base:
            session["state"] = "WAITING_QUICK_CONFIRM"
            session["quick_base_query"] = base
            USER_SESSIONS[user_id] = session
            return {"reply": t(lang, "time_quick_prompt"), "action": "IDLE"}
        return {"reply": t(lang, "ask_photo_or_keyword"), "action": "IDLE"}

    # -----------------------------
    # 2) NEXT paging
    # -----------------------------
    if msg_lower in next_words:
        results = session.get("results") or []
        if not results:
            return {"reply": t(lang, "please_search_first"), "action": "IDLE"}

        new_offset = (session.get("offset") or 0) + PAGE_SIZE
        if new_offset >= len(results):
            return {"reply": t(lang, "all_done"), "action": "NO_MORE"}

        session["offset"] = new_offset
        USER_SESSIONS[user_id] = session

        return {
            "reply": _format_list(lang, results, new_offset, session.get("last_query") or ""),
            "action": "LIST"
        }

    # -----------------------------
    # 2) NUMBER selection
    # -----------------------------
    if choice is not None:
        results = session.get("results") or []
        if not results:
            return {"reply": t(lang, "please_search_first"), "action": "IDLE"}

        off = session.get("offset") or 0
        idx = off + (choice - 1) if 1 <= choice <= PAGE_SIZE else (choice - 1)

        if 0 <= idx < len(results):
            rid = results[idx]["id"]
            detail = get_recipe_details(
                rid,
                lang=lang,
                analytics_mode=bool(analytics_mode),
                user_allergens=user_allergens or [],
            )
            return {"reply": detail, "action": "DETAIL"}

        return {"reply": t(lang, "invalid_number"), "action": "IDLE"}

    trigger = _match_trigger(lang, msg_lower)

    if trigger == "reset":
        _reset_session(user_id, lang)
        return {"reply": t(lang, "reset_done"), "action": "RESET"}

    if trigger in {"greeting", "help", "thanks", "sad", "hungry", "rude"}:
        return {"reply": t(lang, trigger), "action": "SMALL_TALK"}
    
    # -----------------------------
    # 3) Recommendation flow (ask flavor)
    # -----------------------------
    recommend_keywords = [
        "recommend", "recommendation", "suggest", "suggestion",
        "what to eat", "what should i eat", "what can i eat",
        "what to cook", "what should i cook", "what can i cook",
        "dont know what to cook", "don't know what to cook",
        "any idea", "any ideas", "choose for me", "pick for me", "decide for me",
        "im hungry", "i'm hungry", "dinner idea", "lunch idea", "breakfast idea",
        "meal idea", "menu idea",
        "おすすめ", "オススメ", "オススメして", "おすすめして",
        "何食べ", "何食べる", "何食べよう", "何食べれば",
        "何作る", "何作ろう", "何作れば",
        "献立", "メニュー", "何がいい", "決めて", "選んで", "提案して", "教えて"
    ]

    if any(k in msg_lower for k in recommend_keywords):
        session["state"] = "WAITING_FLAVOR"
        session["lang"] = lang
        USER_SESSIONS[user_id] = session
        return {"reply": t(lang, "ask_flavor"), "action": "IDLE"}

    if session.get("state") == "WAITING_FLAVOR":
        flavor = msg_lower
        session["state"] = None
        USER_SESSIONS[user_id] = session

        taste = _detect_taste(flavor)
        if taste:
            found = search_recipes_by_taste_profile(user_id, taste)
        else:
            query = clean_search_text(flavor)
            found = search_recipes_by_text(user_id, query)
        if not found:
            return {"reply": t(lang, "no_flavor_match"), "action": "NO_MATCH"}

        session["results"] = found
        session["offset"] = 0
        session["last_query"] = flavor
        USER_SESSIONS[user_id] = session
        return {"reply": _format_list(lang, found, 0, flavor), "action": "LIST"}

    # -----------------------------
    # 4) Text + Photo search (FIXED)
    # -----------------------------
    detected_label = None
    ai_meta = None

    if image_data:
        try:
            from app.services.ai_service import predict_food_from_image as _predict_food_from_image
        except Exception:
            ai_meta = {"error": "ai_unavailable", "confidence": 0.0}
            detected_label = None
        else:
            ai_meta = _predict_food_from_image(image_data) or {}
            detected_label = ai_meta.get("label")  # already canonicalized in ai_service

    stripped_query, flags = _extract_qualifiers(msg)
    text_query = clean_search_text(stripped_query)  # may become ""
    label_query = clean_search_text(detected_label) if detected_label else ""
    has_query_signal = bool(text_query or label_query)
    flags = _apply_diet_mode(flags, diet_mode, has_query_signal)

    direct_ingredient_search = _should_direct_ingredient_search(msg_lower)
    if direct_ingredient_search and text_query:
        ingredient_terms = _extract_ingredient_terms(stripped_query)
        if ingredient_terms:
            text_query = " ".join(ingredient_terms)

    # Start guided flow when a base query is detected (text or image)
    base_query_for_guide = text_query or label_query
    if base_query_for_guide and not direct_ingredient_search:
        guide = {
            "base_query": base_query_for_guide,
            "qualifiers": {},
        }

        # Calorie preference
        if flags.get("low_calorie"):
            guide["qualifiers"]["low_calorie"] = True
            guide["qualifiers"]["calorie_done"] = True
        if flags.get("high_calorie"):
            guide["qualifiers"]["high_calorie"] = True
            guide["qualifiers"]["calorie_done"] = True

        # Time preference
        if flags.get("easy"):
            guide["qualifiers"]["easy"] = True
            guide["qualifiers"]["time_done"] = True
        if flags.get("hard"):
            guide["qualifiers"]["hard"] = True
            guide["qualifiers"]["time_done"] = True

        # Taste preference (only if explicitly asked; we do not prompt for it)
        if explicit_taste:
            guide["qualifiers"]["taste"] = explicit_taste

        next_state = _next_guide_state(guide["qualifiers"])
        session["guide"] = guide
        session["state"] = next_state
        USER_SESSIONS[user_id] = session

        if next_state != "GUIDE_DONE":
            return {"reply": _prompt_for_state(lang, next_state, guide.get("base_query", "")), "action": "IDLE"}

        # If everything already provided, run search immediately.
        query = _build_query_from_guide(guide)
        if not query:
            session["state"] = None
            session["guide"] = {}
            USER_SESSIONS[user_id] = session
            return {"reply": t(lang, "ask_photo_or_keyword"), "action": "IDLE"}

        taste = (guide.get("qualifiers") or {}).get("taste")
        found = search_recipes_by_text(user_id, query, taste=taste)
        found = _filter_results_by_taste(found, taste)
        if not found:
            session["state"] = None
            session["guide"] = {}
            USER_SESSIONS[user_id] = session
            return {"reply": t(lang, "no_match", query=query), "action": "NO_MATCH"}

        session["results"] = found
        session["offset"] = 0
        session["last_query"] = query
        base_stripped, base_flags = _extract_qualifiers(query)
        base_query = clean_search_text(base_stripped)
        if base_query:
            session["last_base_query"] = base_query
        session["last_qualifiers"] = base_flags
        session["state"] = None
        session["guide"] = {}
        USER_SESSIONS[user_id] = session

        return {"reply": _format_list(lang, found, 0, query), "action": "LIST"}

    # English comment: If user sent ONLY photo and AI failed, return clear message
    if image_data and not label_query and not text_query and not any(flags.values()):
        conf_percent = int((ai_meta.get("confidence") or 0.0) * 100) if ai_meta else 0
        return {
            "reply": t(lang, "ai_unclear_photo", conf=conf_percent),
            "action": "IDLE",
            "meta": {"ai": ai_meta}
        }

    if not text_query and not label_query and not any(flags.values()) and not image_data:
        if explicit_taste:
            found = search_recipes_by_taste_profile(user_id, explicit_taste)
            if not found:
                return {"reply": t(lang, "no_flavor_match"), "action": "NO_MATCH"}
            session["results"] = found
            session["offset"] = 0
            session["last_query"] = msg
            USER_SESSIONS[user_id] = session
            return {"reply": _format_list(lang, found, 0, msg), "action": "LIST"}
        return {"reply": t(lang, "ask_photo_or_keyword"), "action": "IDLE"}

    # Build query for all cases
    # If user asked only for qualifiers (e.g., "low calorie", "簡単"),
    # reuse last base query and keep previous qualifiers when possible.
    last_base = session.get("last_base_query") or ""
    last_qualifiers = session.get("last_qualifiers") or {}
    if not text_query and any(flags.values()):
        qualifier_tokens = []
        if last_base:
            merged = _merge_qualifiers(last_qualifiers, flags)
            if merged.get("easy"):
                qualifier_tokens.append("easy")
            if merged.get("hard"):
                qualifier_tokens.append("hard")
            if merged.get("low_calorie"):
                qualifier_tokens.append("low calorie")
            if merged.get("high_calorie"):
                qualifier_tokens.append("high calorie")
        query = " ".join([x for x in [last_base, label_query] + qualifier_tokens if x]).strip()
    else:
        qualifier_tokens = []
        if flags.get("easy"):
            qualifier_tokens.append("easy")
        if flags.get("hard"):
            qualifier_tokens.append("hard")
        if flags.get("low_calorie"):
            qualifier_tokens.append("low calorie")
        if flags.get("high_calorie"):
            qualifier_tokens.append("high calorie")
        query = " ".join([x for x in [label_query, text_query] + qualifier_tokens if x]).strip()

    if not query:
        return {"reply": t(lang, "ask_photo_or_keyword"), "action": "IDLE"}

    # 1) Try combined first
    found = search_recipes_by_text(user_id, query, taste=explicit_taste)
    found = _filter_results_by_taste(found, explicit_taste)

    # 2) Fallbacks if combined returns nothing
    if not found and label_query:
        found = search_recipes_by_text(user_id, label_query, taste=explicit_taste)
        found = _filter_results_by_taste(found, explicit_taste)

    if not found and text_query:
        found = search_recipes_by_text(user_id, text_query, taste=explicit_taste)
        found = _filter_results_by_taste(found, explicit_taste)

    if not found:
        if detected_label:
            conf_percent = int((ai_meta.get("confidence") or 0.0) * 100)
            return {
                "reply": t(lang, "no_match_image", label=detected_label, conf=conf_percent, query=query),
                "action": "NO_MATCH",
                "meta": {"ai": ai_meta}
            }
        return {"reply": t(lang, "no_match", query=query), "action": "NO_MATCH"}

    session["results"] = found
    session["offset"] = 0
    session["last_query"] = query
    base_stripped, base_flags = _extract_qualifiers(query)
    base_query = clean_search_text(base_stripped)
    if base_query:
        session["last_base_query"] = base_query
    session["last_qualifiers"] = base_flags
    USER_SESSIONS[user_id] = session

    reply = _format_list(lang, found, 0, query)

    # Show identified label when image exists
    if detected_label:
        reply = t(lang, "identified_prefix", label=detected_label) + reply

    return {"reply": reply, "action": "LIST", "meta": {"ai": ai_meta}}
    if session.get("state") == "WAITING_QUICK_QUERY":
        # Accept photo or ingredient/dish name, then show quick recipes (<=30 mins)
        detected_label = None
        ai_meta = None
        if image_data:
            try:
                from app.services.ai_service import predict_food_from_image as _predict_food_from_image
            except Exception:
                ai_meta = {"error": "ai_unavailable", "confidence": 0.0}
                detected_label = None
            else:
                ai_meta = _predict_food_from_image(image_data) or {}
                detected_label = ai_meta.get("label")

        stripped_query, flags = _extract_qualifiers(msg)
        text_query = clean_search_text(stripped_query)
        label_query = clean_search_text(detected_label) if detected_label else ""
        has_query_signal = bool(text_query or label_query)
        flags = _apply_diet_mode(flags, diet_mode, has_query_signal)

        if not text_query and not label_query:
            return {"reply": t(lang, "ask_photo_or_keyword"), "action": "IDLE"}

        qualifier_tokens = ["easy"]
        if flags.get("low_calorie"):
            qualifier_tokens.append("low calorie")
        if flags.get("high_calorie"):
            qualifier_tokens.append("high calorie")

        query = " ".join([x for x in [label_query, text_query] + qualifier_tokens if x]).strip()

        found = search_recipes_by_text(user_id, query, taste=explicit_taste)
        found = _filter_results_by_taste(found, explicit_taste)
        session["state"] = None
        session["quick_base_query"] = ""
        if not found:
            USER_SESSIONS[user_id] = session
            return {"reply": t(lang, "no_match", query=query), "action": "NO_MATCH"}

        session["results"] = found
        session["offset"] = 0
        session["last_query"] = query
        base_stripped, base_flags = _extract_qualifiers(query)
        base_query = clean_search_text(base_stripped)
        if base_query:
            session["last_base_query"] = base_query
        session["last_qualifiers"] = base_flags
        USER_SESSIONS[user_id] = session
        return {"reply": _format_list(lang, found, 0, query), "action": "LIST"}
