import os
from werkzeug.utils import secure_filename
from flask import current_app

# allowed image extensions
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

def allowed_file(filename : str) -> bool:
    """Check if file has a valid extension"""

    return(
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )

def save_upload_file(file_storage, user_id = None) -> dict:
    """Save upload image and return file data"""
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_folder, exist_ok=True)

    filename = secure_filename(file_storage.filename)

    import uuid
    filename = f"{uuid.uuid4().hex}_{filename}"

    file_path = os.path.join(upload_folder, filename)
    file_storage.save(file_path)

    return {
        "filename" : filename,
        "filepath" : file_path,
        "user_id" : user_id
    }