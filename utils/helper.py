import re
import json
from datetime import datetime


def format_datetime(dt, format='%B %d, %Y %I:%M %p'):
    """Format a datetime object."""
    if not dt:
        return ''
    return dt.strftime(format)


def format_date(dt, format='%B %d, %Y'):
    """Format a date object."""
    if not dt:
        return ''
    return dt.strftime(format)


def truncate_text(text, max_length=200):
    """Truncate text to a maximum length."""
    if not text:
        return ''
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + '...'


def safe_json_loads(data, default=None):
    """Safely parse JSON data."""
    if not data:
        return default
    try:
        if isinstance(data, str):
            return json.loads(data)
        return data
    except (json.JSONDecodeError, TypeError):
        return default


def safe_json_dumps(data):
    """Safely serialize data to JSON."""
    try:
        return json.dumps(data)
    except (TypeError, ValueError):
        return None


def get_score_color(score):
    """Get a color for a score value."""
    if score >= 85:
        return '#4caf50'  # Green
    elif score >= 70:
        return '#2196f3'  # Blue
    elif score >= 50:
        return '#ff9800'  # Orange
    else:
        return '#f44336'  # Red


def get_score_label(score):
    """Get a label for a score value."""
    if score >= 85:
        return 'Excellent'
    elif score >= 70:
        return 'Good'
    elif score >= 50:
        return 'Fair'
    else:
        return 'Needs Improvement'


def get_priority_color(priority):
    """Get a color for a priority level."""
    colors = {
        'high': '#f44336',
        'medium': '#ff9800',
        'low': '#4caf50'
    }
    return colors.get(priority, '#9e9e9e')


def get_category_icon(category):
    """Get an icon class for a category."""
    icons = {
        'technical': 'fa-code',
        'soft': 'fa-users',
        'tool': 'fa-tools',
        'language': 'fa-language',
        'keywords': 'fa-key',
        'format': 'fa-file-alt',
        'content': 'fa-pen',
        'grammar': 'fa-spell-check',
        'sections': 'fa-list',
        'experience': 'fa-briefcase',
        'education': 'fa-graduation-cap',
        'skills': 'fa-star'
    }
    return icons.get(category, 'fa-circle')


def extract_years_from_text(text):
    """Extract years of experience from text."""
    if not text:
        return None
    pattern = r'(\d+)\s*(?:\+|more\s*)?years?'
    match = re.search(pattern, text, re.IGNORECASE)
    if match:
        return int(match.group(1))
    return None


def calculate_percentage(part, whole):
    """Calculate percentage."""
    if whole == 0:
        return 0
    return round((part / whole) * 100, 1)


def is_valid_date_range(start, end):
    """Check if a date range is valid."""
    if not start or not end:
        return False
    try:
        start_date = datetime.strptime(start, '%Y-%m-%d')
        end_date = datetime.strptime(end, '%Y-%m-%d')
        return start_date <= end_date
    except (ValueError, TypeError):
        return False


def get_file_extension(filename):
    """Get file extension from filename."""
    if '.' not in filename:
        return ''
    return filename.rsplit('.', 1)[1].lower()


def sanitize_filename(filename):
    """Sanitize a filename for safe storage."""
    # Remove path components
    filename = filename.replace('\\', '/').split('/')[-1]
    # Remove special characters
    filename = re.sub(r'[^\w\s.-]', '', filename)
    # Replace spaces with underscores
    filename = re.sub(r'\s+', '_', filename)
    return filename.strip('._')