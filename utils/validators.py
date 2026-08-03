import re


def validate_email(email):
    """Validate email address format."""
    if not email or len(email) > 120:
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_password(password):
    """Validate password strength."""
    if not password or len(password) < 8:
        return False
    if len(password) > 128:
        return False
    # Must contain at least one letter and one number
    has_letter = bool(re.search(r'[a-zA-Z]', password))
    has_number = bool(re.search(r'\d', password))
    return has_letter and has_number


def validate_username(username):
    """Validate username format."""
    if not username or len(username) < 3 or len(username) > 20:
        return False
    pattern = r'^[a-zA-Z0-9_]+$'
    return bool(re.match(pattern, username))


def validate_url(url):
    """Validate URL format."""
    if not url or len(url) > 255:
        return False
    pattern = r'^(https?://)?(www\.)?[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)+([/?].*)?$'
    return bool(re.match(pattern, url))


def validate_phone(phone):
    """Validate phone number format."""
    if not phone:
        return True  # Phone is optional
    if len(phone) > 20:
        return False
    pattern = r'^\+?[\d\s\-().]{7,20}$'
    return bool(re.match(pattern, phone))


def validate_name(name):
    """Validate person name."""
    if not name:
        return True  # Name is optional
    if len(name) > 120:
        return False
    pattern = r'^[a-zA-Z\s\'-]+$'
    return bool(re.match(pattern, name))


def validate_file_extension(filename, allowed_extensions):
    """Validate file extension."""
    if '.' not in filename:
        return False
    ext = filename.rsplit('.', 1)[1].lower()
    return ext in allowed_extensions


def validate_file_size(file_size, max_size):
    """Validate file size."""
    return file_size <= max_size


def validate_text_length(text, min_length=0, max_length=None):
    """Validate text length."""
    if not text:
        return min_length == 0
    if max_length and len(text) > max_length:
        return False
    return len(text) >= min_length