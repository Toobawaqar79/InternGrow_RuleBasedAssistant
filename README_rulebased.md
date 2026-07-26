# InternGrow Intelligent Rule-Based Assistant

A conditional conversation bot built for the **InternGrow Python Programming Track** (Task 4).

## What it does

- A rule-based chatbot that matches your input against a set of pre-mapped keyword → response rules (greetings, "who are you," "thanks," "help," "bye")
- Cleans input (lowercases text, strips punctuation) so matching works regardless of capitalization or punctuation
- **Upgrade:** if no rule matches, the bot treats your message as a topic and scrapes a **live Wikipedia summary** for it using `requests` + `BeautifulSoup`, instead of just saying "I don't understand"

## Requirements

- Python 3.8+
- Libraries: `requests`, `beautifulsoup4`

## Setup

```bash
pip install requests beautifulsoup4
```

## Usage

```bash
python3 rule_based_assistant.py
```

Type a message and press Enter. Type `bye`, `exit`, or `quit` to end the conversation.

## Example interaction

```
========================================================
  INTELLIGENT RULE-BASED ASSISTANT
========================================================
Type 'help' to see what I can do, or 'exit' to quit.

You: hello
Bot: Hello! How can I help you today?

You: tell me about python
Bot: Python is a high-level, general-purpose programming language...

You: thanks
Bot: You're welcome!

You: bye
Bot: Goodbye! Have a great day.
```

## How the "unknown query" fallback works

1. Your message is cleaned and checked against the rule list first
2. If nothing matches, common lead-in phrases like "tell me about," "what is," or "who is" are stripped off, leaving just the topic (e.g. "python")
3. The bot requests that topic's Wikipedia page and extracts the first meaningful paragraph using BeautifulSoup
4. If the page doesn't exist or Wikipedia can't be reached, the bot replies with a clear explanation instead of crashing

## Notes

- The bot only extracts the first substantial paragraph of a Wikipedia article — it's a live web scrape, not a stored/cached dataset.
- If your topic phrasing doesn't match an actual Wikipedia article title, the bot will let you know it couldn't find a page rather than guessing.

---
Built as part of the InternGrow Python Programming Track internship.