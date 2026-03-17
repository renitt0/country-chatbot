"""
errorhandler.py - Input Validation for Country Chatbot
"""

from config import (
    MIN_COUNTRY_LENGTH,
    MAX_COUNTRY_LENGTH,
    AFFIRMATIVE_RESPONSES,
    NEGATIVE_RESPONSES
)

def validate_country_input(country_name):
    """
    Validate country name input.
    Returns (is_valid, error_msg)
    """
    if not country_name or not country_name.strip():
        return False, "Please enter a country name."
    
    name = country_name.strip()
    
    if len(name) < MIN_COUNTRY_LENGTH:
        return False, f"Country name is too short (min {MIN_COUNTRY_LENGTH} characters)."
    if len(name) > MAX_COUNTRY_LENGTH:
        return False, f"Country name is too long (max {MAX_COUNTRY_LENGTH} characters)."
    
    # Check for valid characters: letters, spaces, hyphens, apostrophes
    if not all(c.isalpha() or c in " -'" for c in name):
        return False, "Country name contains invalid characters."
        
    return True, None

def validate_yes_no_input(response):
    """
    Normalize and validate yes/no response.
    Returns (is_affirmative, is_valid)
    """
    if not response:
        return None, False
        
    res = response.strip().lower()
    
    if res in AFFIRMATIVE_RESPONSES:
        return True, True
    elif res in NEGATIVE_RESPONSES:
        return False, True
    else:
        return None, False