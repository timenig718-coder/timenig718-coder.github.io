import tkinter as tk
from tkinter import scrolledtext, messagebox
import json
import os
from difflib import SequenceMatcher
import pyttsx3
import speech_recognition as sr
from googletrans import Translator

class TitusAI:
    def __init__(self, root):
        self.root = root
        self.root.title("Titus' AI Companion")
        self.root.geometry("850x700")

        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 170)
        self.recognizer = sr.Recognizer()
        self.translator = Translator()

        self.poetic_mode = False
        self.language = "en"

        self.knowledge_file = "chat_knowledge.json"
        self.knowledge = self.load_knowledge()

        self.chat_log = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, font=("Arial", 12))
        self.chat_log.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.chat_log.insert(tk.END, "🤖 Hello Titus! I'm your AI friend. Ask me anything, teach me, or speak to me.\n\n")

        self.entry = tk.Entry(self.root, font=("Arial", 12))
        self.entry.pack(padx=10, pady=5, fill=tk.X)
        self.entry.bind("<Return>", self.respond)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="🎙️ Speak", command=self.listen_voice, font=("Arial", 11)).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="➕ Teach Me", command=self.open_teach_window, font=("Arial", 11)).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="🎭 Toggle Poetic Mode", command=self.toggle_poetic_mode, font=("Arial", 11)).grid(row=0, column=2, padx=5)
        tk.Button(button_frame, text="🌍 Switch Language", command=self.switch_language, font=("Arial", 11)).grid(row=0, column=3, padx=5)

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

    def speak(self, text):
        if self.language != "en":
            text = self.translator.translate(text, dest=self.language).text
        self.engine.say(text)
        self.engine.runAndWait()

    def listen_voice(self):
        try:
            with sr.Microphone() as source:
                self.chat_log.insert(tk.END, "🎙️ Listening...\n")
                audio = self.recognizer.listen(source, timeout=5)
                user_input = self.recognizer.recognize_google(audio)
                self.chat_log.insert(tk.END, f"🧑 You (voice): {user_input}\n")
                response = self.generate_response(user_input)
                self.chat_log.insert(tk.END, f"🤖 AI: {response}\n\n")
                self.speak(response)
        except Exception as e:
            self.chat_log.insert(tk.END, f"⚠️ Voice error: {str(e)}\n\n")

    def respond(self, event=None):
        user_input = self.entry.get().strip()
        self.chat_log.insert(tk.END, f"🧑 You: {user_input}\n")
        self.entry.delete(0, tk.END)
        response = self.generate_response(user_input)
        self.chat_log.insert(tk.END, f"🤖 AI: {response}\n\n")
        self.speak(response)

    def generate_response(self, text):
        text = text.lower()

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

        return self.poeticify("I’m not sure yet, but you can teach me! Click 'Teach Me'.") if self.poetic_mode else "I’m not sure yet, but you can teach me! Click 'Teach Me'."

    def poeticify(self, text):
        return f"In whispers of code and rhythm divine,\n{text}\nLet our minds intertwine."

    def toggle_poetic_mode(self):
        self.poetic_mode = not self.poetic_mode
        mode = "ON" if self.poetic_mode else "OFF"
        self.chat_log.insert(tk.END, f"🎭 Poetic Mode is now {mode}.\n\n")

    def switch_language(self):
        self.language = "sw" if self.language == "en" else "en"
        lang_name = "Swahili" if self.language == "sw" else "English"
        self.chat_log.insert(tk.END, f"🌍 Language switched to {lang_name}.\n\n")

    def open_teach_window(self):
        teach_win = tk.Toplevel(self.root)
        teach_win.title("Teach Me Something")
        teach_win.geometry("500x400")

        tk.Label(teach_win, text="Your Question:", font=("Arial", 12)).pack(pady=5)
        q_entry = tk.Entry(teach_win, width=50)
        q_entry.pack()

        tk.Label(teach_win, text="My Response:", font=("Arial", 12)).pack(pady=5)
        r_entry = tk.Entry(teach_win, width=50)
        r_entry.pack()

        def save_training():
            question = q_entry.get().strip().lower()
            response = r_entry.get().strip()

            if question and response:
                if question in self.knowledge:
                    self.knowledge[question].append(response)
                else:
                    self.knowledge[question] = [response]
                self.save_knowledge()
                messagebox.showinfo("Saved", "I’ve learned something new!")
                teach_win.destroy()
            else:
                messagebox.showerror("Error", "Both fields must be filled.")

        tk.Button(teach_win, text="Teach Me", command=save_training).pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = TitusAI(root)
    root.mainloop()
