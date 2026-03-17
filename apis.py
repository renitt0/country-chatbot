"""
apis.py - API Integration for Country Chatbot
"""

import requests
from config import RESTCOUNTRIES_API, FACT_API, TIMEOUT

def fetch_country_data(country_name):
    """Fetch country information with strict fullText matching."""
    try:
        url = f"{RESTCOUNTRIES_API}/{country_name}?fullText=true"
        response = requests.get(url, timeout=TIMEOUT)
        
        if response.status_code == 404:
            return {
                'success': False,
                'error': f"Country '{country_name}' not found. Please check spelling."
            }
        
        response.raise_for_status()
        data = response.json()
        
        if not data or not isinstance(data, list):
            return {'success': False, 'error': "Unexpected API format."}
            
        country = data[0]
        common_name = country.get('name', {}).get('common', country_name)
        capitals = country.get('capital', [])
        capital = capitals[0] if capitals else "N/A"
        population = country.get('population', 0)
        area = country.get('area', 0.0)
        
        return {
            'success': True,
            'name': common_name,
            'capital': capital,
            'population': population,
            'area': area,
            'error': None
        }
    except Exception as e:
        return {'success': False, 'error': str(e)}

def fetch_random_fact():
    """Fetch random trivia from Useless Facts API."""
    try:
        # Use a fresh request to avoid any potential caching or corruption issues
        response = requests.get(FACT_API, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()
        
        fact = data.get('text')
        if fact:
            return {'success': True, 'fact': fact, 'error': None}
        return {'success': False, 'error': "Empty fact response."}
    except Exception as e:
        # Ensure we return a clean error string
        return {'success': False, 'error': str(e)}