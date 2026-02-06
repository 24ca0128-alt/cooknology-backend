import re
import unicodedata
from sqlalchemy import or_, and_
from sqlalchemy.sql.expression import func
from typing import List, Dict, Any
from app.models import Recipe, Ingredient
from app.constants import (
    EASY_MAX_MINUTES,
    ALLERGEN_LABELS,
    ALLERGEN_MANDATORY_CODES,
    ALLERGEN_RECOMMENDED_CODES,
)


STOP_WORDS = {
    "i", "want", "to", "cook", "make", "recipe", "recipes", "show", "me", "please",
    "can", "you", "find", "is", "a", "an", "the", "with", "what", "this",
    "and", "or", "for", "some", "any", "like", "please",
    "using", "ingredient", "ingredients", "have", "pic", "picture", "image", "photo",
    "hi", "hello", "hey", "need", "tell", "give",
    "料理", "レシピ", "作る", "作りたい", "作り方", "方法", "教えて", "見せて",
    "ください", "お願い", "探して", "検索", "材料", "食材", "写真", "画像",
    "これ", "それ", "あれ", "この", "その", "あの",
    "何", "なに", "どれ", "どの", "どう", "今日", "今",
    "簡単", "美味しい", "おすすめ",
    # Japanese particles / single-character fillers (when users add spaces)
    "の", "な", "で", "と", "を", "に", "へ", "が", "も", "や", "か", "は", "ね", "よ",
    # Conversational fillers (to avoid false base queries like "じゃ")
    "じゃ", "じゃあ", "じゃぁ", "じゃー",
    "お願いします", "お願いし",
    "です", "ます", "する", "したい", "あります", "ある", "いる",
    # Burmese (Myanmar) filler words / particles
    "နဲ့", "နှင့်", "ကို", "က", "မှာ", "တော့", "ပါ", "လို့", "တဲ့", "သော",
    "ဘာ", "ဘယ်", "လုပ်", "ချက်", "ချက်ပြုတ်", "ဟင်း", "စား", "စားချင်",
}

# Query qualifiers (soft filters)
QUALIFIERS = {
    "low_calorie": [
        "low calorie", "low-calorie", "light meal", "healthy", "diet",
        "低カロリー", "低かろりー", "低いかろりー", "低いカロリー", "カロリー低い", "低カロ",
        "ကယ်လိုရီနည်း", "ကယ်လိုရီနည်းတဲ့", "ဆီနည်း", "အဆီနည်း",
    ],
    "high_calorie": [
        "high calorie", "high-calorie", "high calories", "high kcal",
        "高カロリー", "高かろりー", "カロリー高い", "高いカロリー",
    ],
    "easy": [
        "easy", "simple", "quick", "easy recipe", "simple recipe",
        "簡単", "かんたん", "簡単な", "時短", "お手軽", "簡単レシピ",
        "လွယ်ကူ", "လွယ်ကူတဲ့", "လွယ်", "အလွယ်", "အလွယ်တကူ", "မြန်",
    ],
    "hard": [
        "hard", "difficult", "complex", "challenging",
        "難しい", "難し", "むずかしい", "難しいレシピ", "難しレシピ",
        "ခက်", "ခက်ခဲ", "ခက်တဲ့", "ခက်သော",
    ],
}

LOW_CAL_MAX = 450
HIGH_CAL_MIN = LOW_CAL_MAX + 1
HARD_MIN_MINUTES = EASY_MAX_MINUTES + 1

# -----------------------------
# Allergen detection (simple keyword-based)
# -----------------------------
ALLERGEN_ORDER = ALLERGEN_MANDATORY_CODES + ALLERGEN_RECOMMENDED_CODES

ALLERGEN_KEYWORDS = {
    # Mandatory (8)
    "egg": ["egg", "eggs", "卵", "たまご", "玉子", "卵白", "卵黄"],
    "milk": ["milk", "dairy", "cheese", "butter", "cream", "yogurt", "牛乳", "乳", "チーズ", "バター", "クリーム", "ヨーグルト"],
    "wheat": ["wheat", "flour", "小麦", "小麦粉"],
    "buckwheat": ["buckwheat", "そば", "蕎麦"],
    "peanut": ["peanut", "peanuts", "落花生", "ピーナッツ"],
    "shrimp": ["shrimp", "prawn", "えび", "エビ"],
    "crab": ["crab", "かに", "カニ"],
    "walnut": ["walnut", "walnuts", "くるみ", "胡桃"],
    # Recommended (20)
    "abalone": ["abalone", "あわび", "アワビ"],
    "squid": ["squid", "いか", "イカ"],
    "salmon_roe": ["salmon roe", "ikura", "いくら", "イクラ"],
    "orange": ["orange", "オレンジ"],
    "cashew_nut": ["cashew", "カシューナッツ"],
    "kiwifruit": ["kiwi", "キウイ"],
    "beef": ["beef", "牛肉"],
    "sesame": ["sesame", "ごま", "胡麻"],
    "salmon": ["salmon", "さけ", "鮭", "サーモン"],
    "mackerel": ["mackerel", "さば", "鯖"],
    "soybean": ["soy", "soybean", "tofu", "miso", "soy sauce", "大豆", "豆腐", "味噌", "しょうゆ", "醤油"],
    "chicken": ["chicken", "鶏肉", "とり", "チキン"],
    "banana": ["banana", "バナナ"],
    "pork": ["pork", "豚肉", "豚", "ポーク"],
    "peach": ["peach", "もも", "桃"],
    "yam": ["yam", "yamaimo", "やまいも", "山芋", "長芋"],
    "apple": ["apple", "りんご", "リンゴ"],
    "gelatin": ["gelatin", "ゼラチン"],
    "almond": ["almond", "アーモンド"],
    "macadamia_nut": ["macadamia", "マカダミア"],
}


def _contains_keyword(text: str, text_lower: str, kw: str) -> bool:
    if not kw:
        return False
    if kw.isascii():
        return re.search(rf"\\b{re.escape(kw)}\\b", text_lower) is not None
    return kw in text


def detect_allergens_for_recipe(recipe: Recipe) -> List[str]:
    if not recipe:
        return []

    text_parts = [recipe.title or "", getattr(recipe, "description", "") or ""]
    if recipe.ingredients:
        text_parts.extend([ing.name or "" for ing in recipe.ingredients])

    combined = " ".join([t for t in text_parts if t]).strip()
    if not combined:
        return []

    combined_lower = combined.lower()
    found = set()

    for code, keywords in ALLERGEN_KEYWORDS.items():
        for kw in keywords:
            if _contains_keyword(combined, combined_lower, kw):
                found.add(code)
                break

    # Keep a stable order (mandatory -> recommended)
    return [c for c in ALLERGEN_ORDER if c in found]


TASTE_TERMS = {
    "spicy": ["spicy", "hot", "chili", "辛", "激辛", "旨辛"],
    "sweet": ["sweet", "甘", "あま"],
    "sour": ["sour", "酸", "すっぱ"],
    "salty": ["salty", "savory", "塩", "しょっぱ", "塩辛"],
}


def taste_terms_for(taste: str | None) -> List[str]:
    if not taste:
        return []
    return TASTE_TERMS.get(taste, [])


def _allergen_labels(codes: List[str], lang: str) -> List[str]:
    labels = []
    for code in codes:
        meta = ALLERGEN_LABELS.get(code)
        if not meta:
            continue
        labels.append(meta["ja"] if lang == "ja" else meta["en"])
    return labels


def _split_allergens(codes: List[str]):
    mandatory = []
    recommended = []
    for code in codes:
        meta = ALLERGEN_LABELS.get(code) or {}
        if meta.get("group") == "mandatory":
            mandatory.append(code)
        elif meta.get("group") == "recommended":
            recommended.append(code)
    return mandatory, recommended

# Detect and remove time expressions like "30分以内" / "30分" / "30 min"
def _extract_time_qualifiers(text: str):
    if not text:
        return text, False, False

    easy = False
    hard = False

    # Japanese minutes (normalized NFKC, so full-width digits become ASCII)
    jp_re = re.compile(
        r"(?P<minutes>\d{1,3})\s*分\s*(?P<suffix>以内|以下|未満|くらい|ぐらい|程度|ほど|位|以上|超|より|オーバー)?"
    )

    def _jp_repl(match):
        nonlocal easy
        nonlocal hard
        minutes = int(match.group("minutes"))
        suffix = match.group("suffix") or ""

        if suffix in {"以上", "超", "より", "オーバー"}:
            if minutes >= EASY_MAX_MINUTES:
                hard = True
            return " "

        # If minutes is small enough, treat as easy
        if minutes <= EASY_MAX_MINUTES:
            easy = True
        elif minutes > EASY_MAX_MINUTES:
            hard = True
        return " "

    cleaned = jp_re.sub(_jp_repl, text)

    # English minutes
    en_re = re.compile(
        r"(?:(?P<prefix>over|more than|at least|>=|under|less than|<=|within|up to|no more than)\s*)?"
        r"(?P<minutes>\d{1,3})\s*(?:minutes|minute|mins|min)\s*"
        r"(?P<suffix>over|more|less|under|within|up to|or more|or less)?",
        re.IGNORECASE,
    )

    def _en_repl(match):
        nonlocal easy
        nonlocal hard

        minutes = int(match.group("minutes"))
        prefix = (match.group("prefix") or "").lower()
        suffix = (match.group("suffix") or "").lower()

        over_markers = {"over", "more", "or more", "more than", "at least", ">="}
        under_markers = {"under", "less", "or less", "less than", "<=", "within", "up to", "no more than"}

        over = prefix in over_markers or suffix in over_markers
        under = prefix in under_markers or suffix in under_markers

        if over and minutes >= EASY_MAX_MINUTES:
            hard = True
            return " "

        if under and minutes <= EASY_MAX_MINUTES:
            easy = True
            return " "

        # No explicit comparator: use the threshold
        if minutes <= EASY_MAX_MINUTES:
            easy = True
        elif minutes > EASY_MAX_MINUTES:
            hard = True
        return " "

    cleaned = en_re.sub(_en_repl, cleaned)
    return cleaned, easy, hard


# Remove qualifier phrases and return flags
def _extract_qualifiers(text: str):
    flags = {"low_calorie": False, "high_calorie": False, "easy": False, "hard": False}
    if not text:
        return text, flags

    # normalize width (half-width katakana, full-width digits, etc.)
    cleaned = unicodedata.normalize("NFKC", text)

    # time-based easy/hard detection (e.g., 30分以内 / 30分 / 30 min)
    cleaned, time_easy, time_hard = _extract_time_qualifiers(cleaned)
    if time_easy:
        flags["easy"] = True
    if time_hard:
        flags["hard"] = True
    for key, phrases in QUALIFIERS.items():
        for p in phrases:
            if not p:
                continue
            if p.isascii():
                if re.search(re.escape(p), cleaned, flags=re.IGNORECASE):
                    flags[key] = True
                    cleaned = re.sub(re.escape(p), " ", cleaned, flags=re.IGNORECASE)
            else:
                if p in cleaned:
                    flags[key] = True
                    cleaned = cleaned.replace(p, " ")

    return cleaned, flags

# Simple Japanese detection for tokenization decisions.
JAPANESE_RE = re.compile(r'[\u3000-\u303f\u3040-\u309f\u30a0-\u30ff\uff00-\uff9f\u4e00-\u9faf]')
MYANMAR_RE = re.compile(r'[\u1000-\u109F\uAA60-\uAA7F]')

def _script_kind(text: str) -> str:
    if not text:
        return "other"
    if MYANMAR_RE.search(text):
        return "myanmar"
    if JAPANESE_RE.search(text):
        return "japanese"
    if text.isascii():
        return "ascii"
    return "other"

# Extract rough tokens from Japanese sentences without spaces.
def _tokenize_japanese(text: str) -> List[str]:
    tokens: List[str] = []
    # Kanji sequences (e.g., 鶏肉, 野菜)
    tokens.extend(re.findall(r"[\u4e00-\u9fff]+", text))
    # Katakana sequences (e.g., チキン)
    tokens.extend(re.findall(r"[\u30a0-\u30ff]+", text))
    # Hiragana sequences (e.g., うどん) - keep only length >= 3 to avoid particles
    tokens.extend([t for t in re.findall(r"[\u3040-\u309f]+", text) if len(t) >= 3])

    # Remove stop words and duplicates while preserving order
    seen = set()
    cleaned: List[str] = []
    for t in tokens:
        if t in STOP_WORDS or t in seen:
            continue
        seen.add(t)
        cleaned.append(t)
    return cleaned

def _extract_known_terms(text: str) -> List[str]:
    if not text:
        return []
    found: List[str] = []
    text_lower = text.lower()
    for term in SYNONYM_INDEX.keys():
        if not term:
            continue
        if term.isascii():
            if re.search(rf"\b{re.escape(term)}\b", text_lower):
                found.append(term)
        else:
            if term in text:
                found.append(term)
    # preserve order, de-dup
    seen = set()
    uniq: List[str] = []
    for t in found:
        if t in seen:
            continue
        seen.add(t)
        uniq.append(t)
    return uniq

def _edit_distance(a: str, b: str) -> int:
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    # simple DP; strings are short
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur = [i]
        for j, cb in enumerate(b, start=1):
            cost = 0 if ca == cb else 1
            cur.append(min(
                prev[j] + 1,      # deletion
                cur[j - 1] + 1,   # insertion
                prev[j - 1] + cost  # substitution
            ))
        prev = cur
    return prev[-1]

def _fuzzy_normalize_token(token: str) -> str:
    if not token:
        return token
    if token in SYNONYM_INDEX:
        return token

    kind = _script_kind(token)
    if kind not in {"ascii", "myanmar", "japanese"}:
        return token

    best_term = None
    best_dist = None

    for term in SYNONYM_INDEX.keys():
        if _script_kind(term) != kind:
            continue
        dist = _edit_distance(token, term)
        if best_dist is None or dist < best_dist:
            best_dist = dist
            best_term = term

    if best_dist is None:
        return token

    length = len(token)
    if kind == "myanmar":
        max_dist = 1 if length <= 4 else 2
    elif kind == "japanese":
        max_dist = 1 if length <= 3 else 2
    else:
        max_dist = 1 if length <= 4 else 2

    return best_term if best_dist <= max_dist else token

# Map synonyms so cross-language ingredient queries match the same recipes.
SYNONYM_GROUPS = [
    {"chicken", "チキン", "鶏肉", "ကြက်သား"},
    {"beef", "ビーフ", "牛肉", "အမဲသား"},
    {"pork", "ポーク", "豚肉", "ဝက်သား", "豚バラ", "豚ばら", "豚バラ肉", "豚ばら肉"},
    {"fish", "フィッシュ", "魚", "さかな", "ငါး"},
    {"shrimp", "エビ", "えび", "海老", "ပုစွန်"},
    {"egg", "エッグ", "卵", "たまご", "玉子", "ဥ"},
    {"tofu", "豆腐", "とうふ", "တို့ဖူး"},
    {"rice", "ライス", "ご飯", "ごはん", "白米", "ဆန်", "ထမင်း"},
    {"noodles", "ヌードル", "麺", "めん", "ခေါက်ဆွဲ"},
    {"onion", "オニオン", "玉ねぎ", "たまねぎ", "ကြက်သွန်နီ"},
    {"garlic", "ガーリック", "にんにく", "ニンニク", "ကြက်သွန်ဖြူ"},
    {"tomato", "トマト", "ခရမ်းချဉ်သီး"},
    {"potato", "ポテト", "じゃがいも", "ジャガイモ", "အာလူး"},
    {"carrot", "キャロット", "にんじん", "ニンジン", "人参", "မုန်လာဥနီ"},
    {"cabbage", "キャベツ", "ဂေါ်ဖီ"},
    {"mushroom", "きのこ", "キノコ", "しいたけ", "椎茸", "မှို"},
    {"eggplant", "なす", "ナス", "茄子"},
]

SYNONYM_INDEX = {}
for _group in SYNONYM_GROUPS:
    for _term in _group:
        SYNONYM_INDEX[_term] = _group

def clean_search_text(text: str) -> str:
    if not text: return ""
    # Normalize width (e.g., half-width katakana) and other compatibility forms.
    text = unicodedata.normalize("NFKC", text)
    text = text.lower()
    text = re.sub(r"[^a-z0-9\u3040-\u30ff\u4e00-\u9fff\u1000-\u109f\uAA60-\uAA7F\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    # If Japanese sentence without spaces, extract rough tokens
    if JAPANESE_RE.search(text) and " " not in text:
        tokens = _tokenize_japanese(text)
        if tokens:
            return " ".join(tokens)
    # If Myanmar sentence without spaces, keep as-is (we will also extract known terms)
    words = text.split()
    filtered = [w for w in words if w and w not in STOP_WORDS]
    normalized = [_fuzzy_normalize_token(w) for w in filtered]
    return " ".join(normalized).strip()

def search_recipes_by_text(
    user_id: int,
    query_string: str,
    limit: int = 50,
    taste: str | None = None,
) -> List[Dict[str, Any]]:
    """
    Search Logic:
    - Allow: my recipes OR system recipes OR public recipes
    - Match: (AND across keywords) with (OR inside each keyword: title/desc/ingredient)
    """
    if not isinstance(query_string, str):
        query_string = str(query_string) if query_string else ""

    stripped_query, flags = _extract_qualifiers(query_string or "")
    known_terms = _extract_known_terms(stripped_query)
    cleaned_query = clean_search_text(stripped_query)
    if known_terms:
        cleaned_query = " ".join(known_terms + ([cleaned_query] if cleaned_query else []))
    keywords = cleaned_query.split()
    if not keywords and not any(flags.values()):
        return []

    SYSTEM_USER_ID = 6

    # English comment: base query with outer join for ingredient search
    q = Recipe.query.outerjoin(Ingredient, Ingredient.recipe_id == Recipe.id)

    # permission filter (add public recipes)
    owner_condition = or_(
        Recipe.user_id == user_id,           # My recipes
        Recipe.user_id == SYSTEM_USER_ID,    # Seed/system recipes
        Recipe.is_public.is_(True)           # Other users' public recipes
    )
    q = q.filter(owner_condition)

    def _per_keyword_conditions(kw: str):
        synonyms = SYNONYM_INDEX.get(kw, {kw})
        per_kw = []
        for syn in synonyms:
            like_str = f"%{syn}%"
            per_kw.append(Recipe.title.ilike(like_str))
            if hasattr(Recipe, "description"):
                per_kw.append(Recipe.description.ilike(like_str))
            per_kw.append(Ingredient.name.ilike(like_str))
        return or_(*per_kw)

    # Apply qualifier filters
    if flags.get("low_calorie") and not flags.get("high_calorie"):
        q = q.filter(Recipe.total_calories.isnot(None))
        q = q.filter(Recipe.total_calories <= LOW_CAL_MAX)
    elif flags.get("high_calorie") and not flags.get("low_calorie"):
        q = q.filter(Recipe.total_calories.isnot(None))
        q = q.filter(Recipe.total_calories >= HIGH_CAL_MIN)

    if flags.get("easy") and not flags.get("hard"):
        q = q.filter(Recipe.cook_time_minutes.isnot(None))
        q = q.filter(Recipe.cook_time_minutes <= EASY_MAX_MINUTES)
    elif flags.get("hard") and not flags.get("easy"):
        q = q.filter(Recipe.cook_time_minutes.isnot(None))
        q = q.filter(Recipe.cook_time_minutes >= HARD_MIN_MINUTES)

    # Taste filter (strict, if requested)
    taste_terms = taste_terms_for(taste)
    if taste_terms:
        taste_conds = [Recipe.taste_profile.ilike(f"%{t}%") for t in taste_terms]
        q = q.filter(or_(*taste_conds))

    # Split keywords into ingredient vs other terms
    ingredient_keywords = [kw for kw in keywords if kw in SYNONYM_INDEX]
    other_keywords = [kw for kw in keywords if kw not in SYNONYM_INDEX]

    ingredient_groups = [_per_keyword_conditions(kw) for kw in ingredient_keywords]
    other_groups = [_per_keyword_conditions(kw) for kw in other_keywords]

    # Always require ingredient keywords if present
    q_base = q.filter(and_(*ingredient_groups)) if ingredient_groups else q

    # keyword matching (AND across other keywords)
    if other_groups:
        q_and = q_base.filter(and_(*other_groups))
    else:
        q_and = q_base

    rows = q_and.distinct().order_by(Recipe.id.desc()).limit(limit).all()

    # fallback 1: if ingredient keyword exists, allow ingredient-only results
    if not rows and ingredient_groups:
        rows = q_base.distinct().order_by(Recipe.id.desc()).limit(limit).all()

    # fallback 2: if no ingredient keywords, try OR across keywords
    if not rows and not ingredient_groups and len(other_groups) > 1:
        q_or = q_base.filter(or_(*other_groups))
        rows = q_or.distinct().order_by(Recipe.id.desc()).limit(limit).all()

    return [{
        "id": r.id,
        "title": r.title,
        "cook_time": r.cook_time_minutes,
        "calories": r.total_calories,
        "is_easy": r.is_easy,
        "taste_profile": r.taste_profile,
        "image_url": r.image_file if hasattr(r, "image_file") else None
    } for r in rows]


def search_recipes_by_taste_profile(
    user_id: int,
    taste: str,
    limit: int = 50,
) -> List[Dict[str, Any]]:
    taste_terms = taste_terms_for(taste)
    if not taste_terms:
        return []

    SYSTEM_USER_ID = 6
    q = Recipe.query
    owner_condition = or_(
        Recipe.user_id == user_id,
        Recipe.user_id == SYSTEM_USER_ID,
        Recipe.is_public.is_(True),
    )
    q = q.filter(owner_condition)
    taste_conds = [Recipe.taste_profile.ilike(f"%{t}%") for t in taste_terms]
    q = q.filter(or_(*taste_conds))

    rows = q.distinct().order_by(Recipe.id.desc()).limit(limit).all()
    return [{
        "id": r.id,
        "title": r.title,
        "cook_time": r.cook_time_minutes,
        "calories": r.total_calories,
        "is_easy": r.is_easy,
        "taste_profile": r.taste_profile,
        "image_url": r.image_file if hasattr(r, "image_file") else None
    } for r in rows]

def get_recipe_details(
    recipe_id: int,
    lang: str = "en",
    analytics_mode: bool = False,
    user_allergens: List[str] | None = None,
) -> str:
    recipe = Recipe.query.get(recipe_id)

    if not recipe:
        return "Sorry, I cannot find that detail."
    
    # title
    details = f"**{recipe.title}**\n"
    easy_tag = " | Easy" if recipe.is_easy and lang != "ja" else (" | 簡単" if recipe.is_easy else "")
    details += f" Time: {recipe.cook_time_minutes} mins | {recipe.total_calories} kcal{easy_tag}\n\n"

    # Ingredients
    details += "**Ingredients:**\n"
    if recipe.ingredients:
        for ing in recipe.ingredients:
            details += f"- {ing.name} ({ing.quantity or ''} {ing.unit or ''})\n"
    else:
        details += "- No ingredients listed.\n"

    # Allergen analytics (optional)
    if analytics_mode:
        detected = detect_allergens_for_recipe(recipe)
        mandatory_codes, recommended_codes = _split_allergens(detected)

        if lang == "ja":
            details += "\n**アレルゲン（推定）:**\n"
            if not detected:
                details += "なし\n"
            else:
                if mandatory_codes:
                    details += f"- 必須: {', '.join(_allergen_labels(mandatory_codes, lang))}\n"
                if recommended_codes:
                    details += f"- 推奨: {', '.join(_allergen_labels(recommended_codes, lang))}\n"
        else:
            details += "\n**Allergens (estimate):**\n"
            if not detected:
                details += "None detected\n"
            else:
                if mandatory_codes:
                    details += f"- Mandatory: {', '.join(_allergen_labels(mandatory_codes, lang))}\n"
                if recommended_codes:
                    details += f"- Recommended: {', '.join(_allergen_labels(recommended_codes, lang))}\n"

        if user_allergens:
            overlap = [c for c in user_allergens if c in detected]
            if overlap:
                if lang == "ja":
                    details += f"⚠️ あなたのアレルゲン: {', '.join(_allergen_labels(overlap, lang))}\n"
                else:
                    details += f"⚠️ Matches your allergens: {', '.join(_allergen_labels(overlap, lang))}\n"
    
    # Instructions
    details += "\n **Instructions:**\n"

    raw_instr = getattr(recipe, 'instructions', None) or recipe.description or "No instructions provided."

    final_instr = raw_instr

    if "JP:" in raw_instr and "EN:" in raw_instr:
        parts = raw_instr.split("JP:")
        en_parts = parts[0].replace("EN:", "").strip()
        jp_parts = parts[1].strip() if len(parts) > 1 else ""

        if lang == "ja":
            final_instr = jp_parts
        else:
            final_instr = en_parts
    details += f"{final_instr}\n"
    return details

def get_random_recommendations(user_id: int, limit = 5):
    SYSTEM_USER_ID = 6

    return Recipe.query.filter(
        or_(Recipe.user_id == user_id, Recipe.user_id == SYSTEM_USER_ID)
    ).order_by(func.random()).limit(limit).all()
