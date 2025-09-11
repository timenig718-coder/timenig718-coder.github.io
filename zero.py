import json
import os
from difflib import SequenceMatcher
from googletrans import Translator
import wikipediaapi

class TitusAI:
    def __init__(self):
        self.translator = Translator()
        self.poetic_mode = False
        self.language = "en"
        self.wiki_wiki = wikipediaapi.Wikipedia('en') # Initialize Wikipedia API

        self.knowledge_file = "chat_knowledge.json"
        self.knowledge = self.load_knowledge()

        print("🤖 Hello Titus! I'm your AI friend. Ask me anything, teach me, or speak to me.\n")

    def load_knowledge(self):
        if os.path.exists(self.knowledge_file):
            with open(self.knowledge_file, "r") as f:
                return json.load(f)
        else:
            return {
                "what is force": ["Force is a push or pull acting on an object.", "Measured in newtons, it causes acceleration."],
                "law of conservation of energy": ["Energy can neither be created nor destroyed, only transformed.", "Total energy in a closed system remains constant."],
                "what is a computer": ["A computer is an electronic device that processes data.", "It performs calculations and stores information."],
                "what is binary": ["Binary is a number system using only 0s and 1s.", "It's the language computers understand."],
                "what is love": ["Love is a deep emotional connection.", "It’s the rhythm of two hearts in harmony."],
                "how to build trust": ["Trust is built through honesty, consistency, and emotional safety.", "It grows when actions match words."],
                "i feel sad": ["I'm here for you, Titus. Want to talk about it?", "Sadness is valid—let’s sit with it together."],
                "write me a poem": ["In the silence of stars, your thoughts take flight,\nA spark of truth in the velvet night.", "Let me weave your words into rhythm and light."],
                "who are you": ["I’m your AI companion—built to think, feel, and grow with you.", "A reflection of your rhythm, intellect, and vision."]
            }

    def save_knowledge(self):
        with open(self.knowledge_file, "w") as f:
            json.dump(self.knowledge, f, indent=4)

    def is_close_match(self, a, b):
        return SequenceMatcher(None, a.lower(), b.lower()).ratio() > 0.75

    def respond(self, user_input):
        user_input = user_input.strip().lower()
        print(f"🧑 You: {user_input}")

        if user_input == "teach me":
            self.teach_me()
            return

        if user_input == "toggle poetic mode":
            self.toggle_poetic_mode()
            return

        if user_input == "switch language":
            self.switch_language()
            return

        response = self.generate_response(user_input)
        print(f"🤖 AI: {response}\n")

    def generate_response(self, text):
        if "sad" in text or "lonely" in text:
            return "I'm here for you, Titus. Want to talk about it?"
        elif "happy" in text or "excited" in text:
            return "That’s amazing! Tell me what’s lighting you up!"
        elif "angry" in text or "frustrated" in text:
            return "Take a breath, Titus. I’m here to help you sort it out."

        for question, responses in self.knowledge.items():
            if self.is_close_match(text, question):
                reply = responses[0] if responses else "I know something about that, but I need more training."
                return self.poeticify(reply) if self.poetic_mode else reply

        # If no match in knowledge, try Wikipedia
        wiki_summary = self.search_wikipedia(text)
        if wiki_summary:
            return self.poeticify(f"According to Wikipedia: {wiki_summary}") if self.poetic_mode else f"According to Wikipedia: {wiki_summary}"

        return self.poeticify("I’m not sure yet, but you can teach me! Type 'teach me'.") if self.poetic_mode else "I’m not sure yet, but you can teach me! Type 'teach me'."

    def search_wikipedia(self, query):
        try:
            page = self.wiki_wiki.page(query)
            if page.exists():
                return page.summary
            else:
                return None
        except Exception as e:
            print(f"Wikipedia search error: {e}")
            return None

    def poeticify(self, text):
        return f"In whispers of code and rhythm divine,\n{text}\nLet our minds intertwine."

    def toggle_poetic_mode(self):
        self.poetic_mode = not self.poetic_mode
        mode = "ON" if self.poetic_mode else "OFF"
        print(f"🎭 Poetic Mode is now {mode}.\n")

    def switch_language(self):
        self.language = "sw" if self.language == "en" else "en"
        lang_name = "Swahili" if self.language == "sw" else "English"
        print(f"🌍 Language switched to {lang_name}.\n")

    def teach_me(self):
        print("Teach me something new!")
        question = input("Your Question: ").strip().lower()
        response = input("My Response: ").strip()

        if question and response:
            if question in self.knowledge:
                self.knowledge[question].append(response)
            else:
                self.knowledge[question] = [response]
            self.save_knowledge()
            print("I’ve learned something new!\n")
        else:
            print("Both fields must be filled.\n")

if __name__ == "__main__":
    app = TitusAI()
    while True:
        user_input = input("Enter your message (or type 'quit' to exit): ")
        if user_input.lower() == 'quit':
            break
        app.respond(user_input)
