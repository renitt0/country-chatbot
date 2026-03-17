"""
config.py - Configuration for Country Information Chatbot
"""

# API Endpoints
RESTCOUNTRIES_API = "https://restcountries.com/v3.1/name"
# Ensure the URL is exactly correct (v2)
FACT_API = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"

# Settings
TIMEOUT = 10

# Input validation
MIN_COUNTRY_LENGTH = 2
MAX_COUNTRY_LENGTH = 60

# Messages
WELCOME_MESSAGE = """
╔════════════════════════════════════════════╗
║   🌍 COUNTRY INFORMATION CHATBOT 🌍       ║
║                                            ║
║   Learn about any country's capital and   ║
║   discover interesting facts!             ║
║                                            ║
║   Type 'quit' or 'exit' to leave          ║
╚════════════════════════════════════════════╝
"""

GOODBYE_MESSAGE = "\nThanks for chatting! Goodbye. 👋\n"

PROMPT_COUNTRY = "Enter a country name: "
PROMPT_CONTINUE = "Would you like to know about another country? (yes/no): "
GETTING_INFO_MESSAGE = "⏳ Fetching information..."

# Response Mapping for continue prompt
AFFIRMATIVE_RESPONSES = ['yes', 'y', 'yeah', 'yep', 'ok', 'okay', 'sure']
NEGATIVE_RESPONSES = ['no', 'n', 'nope', 'quit', 'exit', 'bye']