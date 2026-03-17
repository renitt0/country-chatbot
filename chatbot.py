"""
chatbot.py - Main Country Information Chatbot
Manages user input, API calls, and combined responses with robust error handling.
"""

import sys
from config import (
    WELCOME_MESSAGE,
    GOODBYE_MESSAGE,
    PROMPT_COUNTRY,
    PROMPT_CONTINUE,
    GETTING_INFO_MESSAGE,
    NEGATIVE_RESPONSES
)
from errorhandler import (
    validate_country_input,
    validate_yes_no_input
)
from apis import (
    fetch_country_data,
    fetch_random_fact
)

# Global flag to prevent double banner
BANNER_DISPLAYED = False

def display_welcome_banner():
    """Ensure welcome banner is only printed once per session."""
    global BANNER_DISPLAYED
    if not BANNER_DISPLAYED:
        print(WELCOME_MESSAGE)
        BANNER_DISPLAYED = True

def display_combined_response(country_res, fact_res):
    """
    Display results based on what succeeded, ensuring the user gets
    as much information as possible even if one API fails.
    """
    
    # CASE 1: Country API Succeeded
    if country_res['success']:
        country_name = country_res['name']
        capital = country_res['capital']
        pop = country_res['population']
        area = country_res['area']
        
        # Format extra stats for better experience
        stats_str = f" (Population: {pop:,}, Area: {area:,} km²)"
        
        # Display Capital information
        print(f"\n✅ The capital of {country_name} is {capital}.{stats_str}")
        
        # Handing Fact success/failure
        if fact_res['success']:
            print(f"💡 Did you know: {fact_res['fact']}\n")
        else:
            print(f"⚠️  (Fun fact could not be retrieved: {fact_res['error']})\n")
            
    # CASE 2: Country API Failed but Fact Succeeded
    elif fact_res['success']:
        print(f"\n❌ I could not find information about that country: {country_res['error']}")
        print(f"💡 But here is a random fun fact for you: {fact_res['fact']}\n")
        
    # CASE 3: Both failed
    else:
        print(f"\n❌ I'm sorry, I couldn't retrieve any information.")
        print(f"   Country Error: {country_res['error']}")
        print(f"   Fact Error: {fact_res['error']}\n")


def main():
    """Main chatbot application loop."""
    display_welcome_banner()
    
    while True:
        # 1. Get and validate country input
        while True:
            country_input = input(PROMPT_COUNTRY).strip()
            
            # Allow quit from main prompt
            if country_input.lower() in NEGATIVE_RESPONSES:
                print(GOODBYE_MESSAGE)
                return
            
            is_valid, error_msg = validate_country_input(country_input)
            if is_valid:
                break
            else:
                print(f"⚠️  {error_msg}")
        
        # 2. Fetch data from APIs
        print(GETTING_INFO_MESSAGE)
        country_res = fetch_country_data(country_input)
        fact_res = fetch_random_fact()
        
        # 3. Handle and display the combined response
        display_combined_response(country_res, fact_res)
        
        # 4. Looping Conversation: ask to continue
        while True:
            response = input(PROMPT_CONTINUE).strip()
            is_yes, is_valid = validate_yes_no_input(response)
            
            if is_valid:
                if not is_yes:
                    print(GOODBYE_MESSAGE)
                    return
                else:
                    break
            else:
                print("⚠️  Invalid input. Please answer with 'yes' or 'no'.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(GOODBYE_MESSAGE)
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ A critical error occurred: {str(e)}")
        sys.exit(1)