import random  # standard library, used to shuffle quizzes, questions and options

# SETTINGS
# ANSI colour codes for coloured text 
GREEN = "\033[92m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

MAX_QUESTIONS = 20
MAX_OPTIONS = 4


# INPUT FUNCTIONS
# Purpose: validate user input so invalid entries never crash the game
def ask_int(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        try:
            value = int(input(prompt))   # convert text to an integer
            if low <= value <= high:
                return value
        except ValueError:               # catch non-numeric input
            pass
        print(f"Please enter a whole number between {low} and {high}.")


def ask_text(prompt):
    """Keep asking until the user types non-empty text."""
    while True:
        text = input(prompt).strip()
        if text != "":
            return text
        print("This cannot be empty.")


#  QUIZ CREATION 
# Purpose: collect custom questions, options, and the correct answer from the user
def create_quiz(title, n_questions, n_options):
    """Return a quiz as a dictionary: {'title': ..., 'questions': [...]}."""
    questions = []
    for i in range(1, n_questions + 1):
        print(f"\n{title} - question {i}/{n_questions}")
        text = ask_text("Question: ")
        options = []
        for j in range(1, n_options + 1):
            options.append(ask_text(f"  Option {j}: "))
        correct = ask_int(f"  Number of the correct option (1-{n_options}): ", 1, n_options)
        # store correct answer as a 0-based index so shuffling options remains accurate
        questions.append({"text": text, "options": options, "correct": correct - 1})
    return {"title": title, "questions": questions}


def ask_quiz_size(label):
    """Ask how many questions and options a quiz should have."""
    n_q = ask_int(f"Number of questions for {label} (1-{MAX_QUESTIONS}): ", 1, MAX_QUESTIONS)
    n_o = ask_int(f"Number of options per question for {label} (2-{MAX_OPTIONS}): ", 2, MAX_OPTIONS)
    return n_q, n_o


def build_demo_session():
    """Return a pre-loaded list of two quizzes for quick testing and play-throughs."""
    return [
        {
            "title": "Python Basics",
            "questions": [
                {
                    "text": "Which keyword is used to define a function in Python?",
                    "options": ["func", "def", "define", "function"],
                    "correct": 1
                },
                {
                    "text": "What data type does input() always return?",
                    "options": ["int", "bool", "str", "list"],
                    "correct": 2
                }
            ]
        },
        {
            "title": "General Knowledge",
            "questions": [
                {
                    "text": "Which planet is known as the Red Planet?",
                    "options": ["Venus", "Mars", "Jupiter"],
                    "correct": 1
                },
                {
                    "text": "What is the capital city of Italy?",
                    "options": ["Milan", "Naples", "Rome"],
                    "correct": 2
                }
            ]
        }
    ]


# PLAYING A QUIZ & SESSION 
# Purpose: run individual quizzes and manage the win/lose session rules
def run_quiz(quiz):
    """Play one quiz with shuffled questions and options, and return the score."""
    questions = quiz["questions"][:]     # shallow copy to keep original list intact
    random.shuffle(questions)
    score = 0

    print(f"\n{BOLD}=== {quiz['title']} ==={RESET}")
    for number, q in enumerate(questions, 1):
        order = list(range(len(q["options"])))
        random.shuffle(order)

        print(f"\nQ{number}/{len(questions)}: {q['text']}")
        for position, original_index in enumerate(order, 1):
            print(f"  {position}. {q['options'][original_index]}")

        choice = ask_int("Your answer: ", 1, len(order))

        if order[choice - 1] == q["correct"]:
            print(f"{GREEN}Correct!{RESET}")
            score += 1
        else:
            print(f"{RED}Wrong!{RESET} The right answer was: {q['options'][q['correct']]}")
    return score


def show_result(score, total):
    """Print the number of right/wrong answers and percentage grade."""
    print(f"\n{GREEN}Correct: {score}{RESET} | {RED}Wrong: {total - score}{RESET} "
          f"| Score: {score / total * 100:.0f}%")


def play_session(quizzes, pass_mark):
    """Run all quizzes in random order; fail immediately if any quiz is below pass_mark."""
    session_quizzes = quizzes[:]         # copy list before shuffling
    random.shuffle(session_quizzes)
    results = []

    for quiz in session_quizzes:
        score = run_quiz(quiz)
        total = len(quiz["questions"])
        percent = score / total * 100
        show_result(score, total)

        if percent >= pass_mark:
            print(f"{GREEN}Quiz passed! (Needed {pass_mark}%){RESET}")
            results.append((quiz["title"], percent))
        else:
            print(f"\n{RED}{BOLD}GAME OVER!{RESET} You scored {percent:.0f}% on '{quiz['title']}', "
                  f"but needed at least {pass_mark}%.")
            return  # exit the session immediately on failure

    print(f"\n{GREEN}{BOLD}=== CONGRATULATIONS! SESSION WON ==={RESET}")
    for title, percent in results:
        print(f"- {title}: {percent:.0f}%")


# GAME MODES & MAIN MENU
def custom_session_mode():
    """Let the user create multiple quizzes and play them as a session."""
    n_quizzes = ask_int("How many quizzes in the session (1-20)? ", 1, 20)
    pass_mark = ask_int("Minimum grade (%) needed to pass each quiz (1-100): ", 1, 100)

    quizzes = []
    for i in range(1, n_quizzes + 1):
        print(f"\n--- Creating quiz {i} of {n_quizzes} ---")
        title = ask_text("Quiz title: ")
        n_q, n_o = ask_quiz_size(f"'{title}'")
        quizzes.append(create_quiz(title, n_q, n_o))

    play_session(quizzes, pass_mark)


def demo_session_mode():
    """Run the built-in 2-quiz demo session with a 50% passing grade."""
    print("\nStarting Quick Demo Session (2 quizzes, 50% minimum grade per quiz)...")
    quizzes = build_demo_session()
    play_session(quizzes, pass_mark=50)


def main():
    """Display the main menu loop until the user exits."""
    print(f"{BOLD}Dynamic Quiz Session Game{RESET}")
    while True:
        print("\n1. Create Custom Quiz Session\n2. Play Quick Demo Session\n3. Exit")
        choice = ask_int("Choose an option: ", 1, 3)
        if choice == 1:
            custom_session_mode()
        elif choice == 2:
            demo_session_mode()
        else:
            print("Goodbye!")
            break


main()
