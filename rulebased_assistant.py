

import string
import requests
from bs4 import BeautifulSoup

# Each rule maps a set of trigger keywords to a response.
# The bot checks the cleaned input for any of these keywords.
RULES = [
    {
        "keywords": ["hello", "hi", "hey"],
        "response": "Hello! How can I help you today?"
    },
    {
        "keywords": ["how are you", "how're you"],
        "response": "I'm just a program, but I'm running smoothly! How about you?"
    },
    {
        "keywords": ["your name", "who are you"],
        "response": "I'm a rule-based assistant built for the InternGrow Python track."
    },
    {
        "keywords": ["bye", "goodbye", "exit", "quit"],
        "response": "Goodbye! Have a great day."
    },
    {
        "keywords": ["thank"],
        "response": "You're welcome!"
    },
    {
        "keywords": ["help"],
        "response": "You can greet me, ask who I am, say thanks, or ask me about "
                     "any topic (e.g. 'tell me about Python') and I'll look it up "
                     "on Wikipedia if I don't already know a response."
    },
]

EXIT_KEYWORDS = {"bye", "goodbye", "exit", "quit"}


def clean_input(text):
 
    text = text.lower().strip()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text


def match_rule(cleaned_text):

    for rule in RULES:
        for keyword in rule["keywords"]:
            if keyword in cleaned_text:
                return rule["response"]
    return None


def is_exit_command(cleaned_text):

    return any(keyword in cleaned_text for keyword in EXIT_KEYWORDS)


def extract_topic(cleaned_text):

    lead_ins = ["tell me about", "what is", "who is", "search", "define", "explain"]
    for phrase in lead_ins:
        if cleaned_text.startswith(phrase):
            return cleaned_text.replace(phrase, "", 1).strip()
    return cleaned_text


def scrape_wikipedia_summary(topic):

    if not topic:
        return "I'm not sure what you're asking about. Could you rephrase that?"

    search_topic = topic.title().replace(" ", "_")
    url = f"https://en.wikipedia.org/wiki/{search_topic}"

    try:
        response = requests.get(url, timeout=6, headers={"User-Agent": "Mozilla/5.0"})
        if response.status_code != 200:
            return f"I couldn't find a Wikipedia page for '{topic}'."

        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.select("p")

        for paragraph in paragraphs:
            text = paragraph.get_text().strip()
            # Skip empty or very short paragraphs (often disambiguation notes).
            if len(text) > 50:
                return text

        return f"I found the page for '{topic}' but couldn't extract a summary."

    except requests.RequestException as error:
        return f"I couldn't reach Wikipedia right now ({error})."


def get_bot_response(user_input):

    cleaned_text = clean_input(user_input)

    if not cleaned_text:
        return "Please type something so I can help you."

    rule_response = match_rule(cleaned_text)
    if rule_response:
        return rule_response

    # No rule matched -> treat it as a topic and look it up on Wikipedia.
    topic = extract_topic(cleaned_text)
    return scrape_wikipedia_summary(topic)


def main():
    print("=" * 55)
    print("  INTELLIGENT RULE-BASED ASSISTANT")
    print("=" * 55)
    print("Type 'help' to see what I can do, or 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        cleaned_text = clean_input(user_input)

        if is_exit_command(cleaned_text):
            print("Bot:", match_rule(cleaned_text))
            break

        response = get_bot_response(user_input)
        print("Bot:", response)


if __name__ == "__main__":
    main()