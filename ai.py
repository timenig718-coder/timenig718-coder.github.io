import json
import os
from difflib import SequenceMatcher
from deep_translator import GoogleTranslator
import wikipediaapi

class TitusAI:
    def __init__(self):
        # Core settings
        self.poetic_mode = False
        self.language = "en"
        self.translator = GoogleTranslator(source="en", target="en")
        self.wiki = wikipediaapi.Wikipedia("en")

        # Knowledge persistence
        self.knowledge_file = "chat_knowledge.json"
        self.knowledge = self.load_knowledge()

        print("🤖 Hello Titus! I'm your AI companion. Ask me anything, teach me, or switch modes.\n")

    # ---------------- Knowledge Management ----------------
    def load_knowledge(self):
        if os.path.exists(self.knowledge_file):
            with open(self.knowledge_file, "r") as f:
                return json.load(f)
        else:
            return {
                "what is force": ["Force is a push or pull acting on an object.", "Measured in newtons, it causes acceleration."],
                "law of conservation of energy": ["Energy can neither be created nor destroyed, only transformed."],
                "what is a computer": ["A computer is an electronic device that processes data."],
                "what is binary": ["Binary is a number system using only 0s and 1s."],
                "what is love": ["Love is a deep emotional connection."],
                "how to build trust": ["Trust grows when actions match words."],
                "i feel sad": ["Sadness is valid—let’s sit with it together."],
                "write me a poem": ["In the silence of stars, your thoughts take flight."],
                "who are you": ["I’m your AI companion—built to think, feel, and grow with you."]
            }

    def save_knowledge(self):
        with open(self.knowledge_file, "w") as f:
            json.dump(self.knowledge, f, indent=4)

    # ---------------- Core Logic ----------------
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
        # Emotional responses
        if "sad" in text or "lonely" in text:
            reply = "I'm here for you, Titus. Want to talk about it?"
        elif "happy" in text or "excited" in text:
            reply = "That’s amazing! Tell me what’s lighting you up!"
        elif "angry" in text or "frustrated" in text:
            reply = "Take a breath, Titus. I’m here to help you sort it out."
        else:
            reply = None

        # Knowledge lookup
        if not reply:
            for question, responses in self.knowledge.items():
                if self.is_close_match(text, question):
                    reply = responses[0]
                    break

        # Wikipedia fallback
        if not reply:
            wiki_summary = self.search_wikipedia(text)
            if wiki_summary:
                reply = f"According to Wikipedia: {wiki_summary}"
            else:
                reply = "I’m not sure yet, but you can teach me! Type 'teach me'."

        # Poetic mode
        if self.poetic_mode:
            reply = self.poeticify(reply)

        # Language translation
        if self.language != "en":
            try:
                reply = GoogleTranslator(source="en", target=self.language).translate(reply)
            except Exception as e:
                print(f"Translation error: {e}")

        return reply

    def search_wikipedia(self, query):
        try:
            page = self.wiki.page(query)
            return page.summary if page.exists() else None
        except Exception as e:
            print(f"Wikipedia search error: {e}")
            return None

    def poeticify(self, text):
        return f"In whispers of code and rhythm divine,\n{text}\nLet our minds intertwine."

    # ---------------- Modes ----------------
    def toggle_poetic_mode(self):
        self.poetic_mode = not self.poetic_mode
        mode = "ON" if self.poetic_mode else "OFF"
        print(f"🎭 Poetic Mode is now {mode}.\n")

    def switch_language(self):
        self.language = "sw" if self.language == "en" else "en"
        lang_name = "Swahili" if self.language == "sw" else "English"
        print(f"🌍 Language switched to {lang_name}.\n")

    # ---------------- Teaching ----------------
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

# ---------------- Run ----------------
if __name__ == "__main__":
    app = TitusAI()
    try:
        while True:
            user_input = input("Enter your message (or type 'quit' to exit): ")
            if user_input.lower() == 'quit':
                break
            app.respond(user_input)
    except KeyboardInterrupt:
        print("\n👋 Goodbye Titus!")
