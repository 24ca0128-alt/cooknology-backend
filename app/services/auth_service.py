from app.extensions import db
from app.models import User
from app.constants import ALLERGEN_ALLOWED_CODES, ALLERGEN_NONE_CODE


def _normalize_allergens(raw):
    if raw is None:
        return None, "Allergen selection is required"

    if isinstance(raw, str):
        items = [raw]
    elif isinstance(raw, (list, tuple)):
        items = list(raw)
    else:
        return None, "Allergens must be a list"

    cleaned = []
    for item in items:
        if item is None:
            continue
        s = str(item).strip().lower()
        if not s:
            continue
        cleaned.append(s)

    if not cleaned:
        return None, "Allergen selection is required"

    if ALLERGEN_NONE_CODE in cleaned:
        if len(cleaned) > 1:
            return None, "Choose either 'none' or specific allergens"
        return [], None

    cleaned = [c for c in cleaned if c in ALLERGEN_ALLOWED_CODES]
    if not cleaned:
        return None, "Invalid allergens"
    return cleaned, None


def register_user(email, password, username=None, allergens=None):
    """
    Creates a new user.
    Returns: (User_Object, Error_String)
    """
    # Allergen selection is required
    normalized_allergens, allergen_error = _normalize_allergens(allergens)
    if allergen_error:
        return None, allergen_error

    # 1. Check if email already exists
    if User.query.filter_by(email=email).first():
        return None, "Email already exists"

    # 2. Auto-generate username if not provided
    if not username:
        base = email.split("@")[0]
        username = base
        i = 1
        while User.query.filter_by(username=username).first():
            username = f"{base}{i}"
            i += 1

    # 3. Create and Save
    try:
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        new_user.set_allergens(normalized_allergens)
        db.session.add(new_user)
        db.session.commit()
        return new_user, None
    except Exception as e:
        db.session.rollback()
        return None, str(e)


def authenticate_user(email, password):
    """
    Checks credentials.
    Returns: User_Object or None
    """
    if not email or not password:
        return None

    user = User.query.filter_by(email=email).first()
    if user and user.check_password(password):
        return user

    return None
