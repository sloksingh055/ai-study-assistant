"""AI Study Assistant — a rule-based CLI chatbot with flashcard quizzes.
Built by Slok Singh (Team Gladiatior). No API keys required.
"""
import json
import random
from pathlib import Path
TIPS = [
    "Use the Pomodoro technique: 25 minutes focus, 5 minutes break 🍅",
    "Teach what you learn to someone else — it locks it in memory.",
    "Revise with flashcards a little every day, not all at once.",
    "Sleep well before an exam; memory consolidates overnight 😴",
    "Write summaries in your own words after each chapter.",
]
RESPONSES = {
    "hello": "Hello! Ready to study? Type 'quiz' or ask for a 'tip'.",
    "hi": "Hi there! Type 'help' to see what I can do.",
    "motivate": "You have got this, Gladiatior! Small steps every day ⚔️",
    "exam": "For exams: revise actively, practise past questions, sleep well.",
    "python": "Python tip: practise a little daily and build small projects.",
    "ml": "ML basics: data, features, model, training, evaluation. Start small!",
}
def load_flashcards():
    path = Path(__file__).with_name("flashcards.json")
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return [{"question": "What does AI stand for?", "answer": "Artificial Intelligence"}]
def run_quiz(cards):
    cards = cards[:]
    random.shuffle(cards)
    score = 0
    print(f"\n🃏 Flashcard quiz — {len(cards)} questions. Type your answer!\n")
    for i, card in enumerate(cards, 1):
        answer = input(f"Q{i}. {card['question']} ").strip().lower()
        if answer == card["answer"].strip().lower():
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Not quite. Answer: {card['answer']}")
    print(f"\n🎯 You scored {score}/{len(cards)}")
    if score == len(cards):
        print("🏆 Perfect score, Gladiatior!")
    elif score >= len(cards) / 2:
        print("💪 Good effort — keep revising!")
    else:
        print("📚 Keep practising, you will get there!")
def main():
    cards = load_flashcards()
    print("🤖 AI Study Assistant — type 'help', 'quiz', 'tip' or 'bye'")
    while True:
        text = input("You: ").strip().lower()
        if text in ("bye", "exit", "quit"):
            print("Assistant: Goodbye and happy studying! 👋")
            break
        elif text == "quiz":
            run_quiz(cards)
        elif text == "tip":
            print("Assistant:", random.choice(TIPS))
        elif text == "help":
            print("Assistant: Commands: quiz, tip, motivate, exam, python, ml, bye")
        elif text in RESPONSES:
            print("Assistant:", RESPONSES[text])
        elif "thank" in text:
            print("Assistant: You are welcome! 😊")
        else:
            print("Assistant: Interesting! Try 'quiz', 'tip' or 'help'.")
if __name__ == "__main__":
    main()
