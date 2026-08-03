import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename
from utils.constants import ALLOWED_EXTENSIONS, MAX_FILE_SIZE


def allowed_file(filename):
    """Check if a file has an allowed extension."""
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_file_type(filename):
    """Get the file type from filename."""
    if '.' not in filename:
        return None
    return filename.rsplit('.', 1)[1].lower()


def get_file_size(file_path):
    """Get file size in bytes."""
    try:
        return os.path.getsize(file_path)
    except OSError:
        return 0


def generate_unique_filename(original_filename):
    """Generate a unique filename for storage."""
    filename = secure_filename(original_filename)
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    unique_name = f"{uuid.uuid4().hex}_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
    return f"{unique_name}.{ext}" if ext else unique_name


def get_upload_path(upload_folder, file_type):
    """Get the upload directory path for a file type."""
    subfolder = 'pdf' if file_type == 'pdf' else 'docx'
    path = os.path.join(upload_folder, subfolder)
    os.makedirs(path, exist_ok=True)
    return path


def validate_file(file):
    """Validate an uploaded file."""
    if not file or not file.filename:
        return False, 'No file selected.'

    if not allowed_file(file.filename):
        return False, 'Invalid file type. Please upload a PDF or DOCX file.'

    # Check file size
    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)

    if size > MAX_FILE_SIZE:
        return False, 'File is too large. Maximum size is 16MB.'

    if size == 0:
        return False, 'File is empty.'

    return True, None


def delete_file(file_path):
    """Delete a file if it exists."""
    try:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
            return True
    except OSError:
        pass
    return False


def format_file_size(size_bytes):
    """Format file size in human-readable format."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"