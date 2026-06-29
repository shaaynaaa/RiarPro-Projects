questions = [
    {
        "text": "What does the len() function return in Python?",
        "options": ["A. The largest item in a list", "B. The number of items in an object", "C. The last element of a list", "D. The memory size of an object"],
        "answer": "B"
    },
    {
        "text": "Which keyword is used to create a loop that runs while a condition is True?",
        "options": ["A. for", "B. loop", "C. while", "D. repeat"],
        "answer": "C"
    },
    {
        "text": "What will print(f'Score: {2 + 3}') output?",
        "options": ["A. Score: {2 + 3}", "B. Score: 2 + 3", "C. Score: 5", "D. SyntaxError"],
        "answer": "C"
    },
    {
        "text": "How do you add an item to the end of a list called items?",
        "options": ["A. items.add('x')", "B. items.append('x')", "C. items.insert('x')", "D. items.push('x')"],
        "answer": "B"
    },
    {
        "text": "What is the starting index of a list in Python?",
        "options": ["A. 1", "B. -1", "C. 0", "D. It depends on the list"],
        "answer": "C"
    }
]

score = 0
i = 0

print("Welcome to the Python Quiz Bot!")
print("Answer each question with A, B, C, or D.\n")

while i < len(questions):
    q = questions[i]
    print(f"Q{i + 1}: {q['text']}")
    for option in q["options"]:
        print(f"  {option}")

    answer = input("Your answer: ").strip().upper()

    if answer == q["answer"]:
        score += 1
        print(f"✓ Correct! Score: {score}/{i + 1}\n")
    else:
        print(f"✗ Wrong! The correct answer was {q['answer']}. Score: {score}/{i + 1}\n")

    i += 1

print(f"Quiz complete! Final score: {score}/5 ({score / 5 * 100:.0f}%)")

if score == 5:
    print("Perfect score!")
elif score >= 3:
    print("Great work!")
else:
    print("Keep practising!")