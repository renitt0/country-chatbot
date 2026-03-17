# Country Information Chatbot - Design & Logic

This document explains how I built the chatbot, the choices I made, and how I handled errors to make it work smoothly.

## Project Structure

I divided the code into different files to keep things organized. This way, each file has one specific job:

1. **`chatbot.py`**: This is the main file. It handles the conversation loop (asking "yes/no" to continue) and combines all the data together.
2. **`apis.py`**: I put all the API request code here. It talks to the internet and gets the raw data.
3. **`config.py`**: A place to store settings, like the API links and the welcome messages. If I want to change a message, I only have to edit it here.
4. **`errorhandler.py`**: This checks if the user's input (like the country name) is valid before we even try to send it to the API.

---

## Design Choices

### 1. Simple API Calls

I used "sequential" API calls (one after the other). This choice was made for two main reasons:
- **Data Dependency**: Initially, when I planned to use the Numbers API, I needed to take a value from the first API (like a year or population) and use it as a parameter for the second call. This naturally requires the calls to happen in order.
- **Simplicity**: For a command-line tool, sequential code is much easier to read, test, and debug compared to complex concurrent code.

### 2. Handling Missing Data (The Logic Matrix)

I wanted the chatbot to be useful even if one of the APIs fails. Here is how it handles different situations:

| If this happens...                    | Result                                                                              |
| :------------------------------------ | :---------------------------------------------------------------------------------- |
| **Everything works**                  | Show capital, population, area, and a fun fact.                                     |
| **Country found, but fact fails**     | Show all the country data, but let the user know the fact service is down.          |
| **Country not found, but fact works** | Show the error for the country, but still give the user a random fun fact to enjoy. |
| **Both fail**                         | Give a clear message saying we couldn't get any info this time.                     |

### 3. API Changes & Decisions

- **Why I switched to Useless Facts API**: At first, I tried using the Numbers API, but it was down way too often. I switched to the **Useless Facts API** because it is much more reliable.
- **Random Facts**: The new API only provides random facts and doesn't let me search by a specific year. So, the facts are random, but they still make the chatbot fun.
- **Extra Stats**: Since I couldn't search for a specific "independence year" in the facts API (and the country API doesn't provide it reliably), I decided to add **Population** and **Land Area** to the response. This gives the user more useful information about the country.

---

## Error Handling

I added several layers to make sure the program doesn't crash:

1. **Strict Matching**: I added a special setting (`fullText=true`) to the API link. This makes sure that if you type something like "Indi", it won't accidentally give you stats for "Indian Ocean" or "India" unless it's an exact match.
2. **Input Cleaning**: The code automatically removes extra spaces and checks for weird characters.
3. **Timeouts**: If the internet is slow or an API server is having a bad day, the program will wait for 10 seconds and then stop. This keeps the chatbot from "freezing."
4. **Clear Error Messages**: Instead of a technical crash, the user gets a friendly message like "Country not found" or "Please enter a valid name."

---

## How to Run

1. **Install Dependencies**: Make sure you have the `requests` library installed.
   ```bash
   pip install -r requirements.txt
   ```
2. **Start the Chatbot**: Run the following command in your terminal:
   ```bash
   python chatbot.py
   ```
3. **Explore**: Type in a country name and enjoy the facts! Type 'quit' or 'exit' when you want to stop.
