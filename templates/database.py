# Database utilities for the TrustLens application
# This file provides helper functions for database operations in templates

def format_date(date_string):
    """Format date string for display"""
    if not date_string:
        return "N/A"
    try:
        from datetime import datetime
        dt = datetime.strptime(date_string, '%Y-%m-%d %H:%M:%S')
        return dt.strftime('%d %b %Y, %H:%M')
    except:
        return date_string

def get_status_badge(is_scam):
    """Get CSS class for scam/safe badge"""
    return "badge-scam" if is_scam else "badge-safe"

def get_status_text(is_scam):
    """Get text for scam/safe status"""
    return "Scam" if is_scam else "Safe"

def truncate_text(text, length=50):
    """Truncate text for display"""
    if not text:
        return ""
    return text[:length] + "..." if len(text) > length else text
