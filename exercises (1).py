# EXERCISE 4 — Robust Password & Username Validator

def validate_credentials(username, password):
    errors = []

    # Username checks
    if len(username) < 6:
        errors.append("Username must be at least 6 characters.")
    if ' ' in username:
        errors.append("Username must not contain spaces.")
    if not username[0].isalpha():
        errors.append("Username must start with a letter.")

    # Password checks
    if len(password) < 8:
        errors.append("Password must be at least 8 characters.")

    has_upper = has_lower = has_digit = has_special = False
    special_chars = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif ch in special_chars:
            has_special = True

    if not has_upper:
        errors.append("Password must contain at least one uppercase letter.")
    if not has_lower:
        errors.append("Password must contain at least one lowercase letter.")
    if not has_digit:
        errors.append("Password must contain at least one digit.")
    if not has_special:
        errors.append("Password must contain at least one special character.")

    return {
        "valid": len(errors) == 0,
        "username": username,
        "password": password,
        "errors": errors
    }


def generate_suggestions(password):
    tips = []
    if len(password) < 12:
        tips.append("Make it longer — at least 12 characters is ideal.")
    if not any(c.isupper() for c in password):
        tips.append("Add uppercase letters (e.g. A, B, C).")
    if not any(c.islower() for c in password):
        tips.append("Add lowercase letters (e.g. a, b, c).")
    if not any(c.isdigit() for c in password):
        tips.append("Include numbers (e.g. 3, 7, 9).")
    special_chars = "!@#$%^&*()_+-="
    if not any(c in special_chars for c in password):
        tips.append("Add special characters like !, @, #.")
    if not tips:
        tips.append("Password looks strong — great job!")
    return tips


def exercise4():
    print("=" * 60)
    print("EXERCISE 4 — Robust Password & Username Validator")
    print("=" * 60)

    test_cases = [
        ("chisom",      "password"),          # bad: short username, weak password
        ("1badstart",   "Good@Pass1"),         # bad: username starts with digit
        ("has space",   "Good@Pass1"),         # bad: space in username
        ("ValidUser1",  "short1!"),            # bad: password too short
        ("ValidUser2",  "nouppercase1!"),      # bad: no uppercase
        ("ValidUser3",  "GoodPass#99"),        # ✓ valid
    ]

    for uname, pwd in test_cases:
        result = validate_credentials(uname, pwd)
        status = "✓ VALID" if result["valid"] else "✗ INVALID"
        print(f"\n  {status}  |  Username: '{uname}'  |  Password: '{pwd}'")
        if result["errors"]:
            for err in result["errors"]:
                print(f"    - {err}")
        if not result["valid"]:
            tips = generate_suggestions(pwd)
            print("  Suggestions:")
            for tip in tips:
                print(f"    → {tip}")
    print()

exercise4()

# EXERCISE 5 — Bank Account Simulator with Transaction History

def create_account(name, initial_balance):
    return {
        "name": name,
        "balance": initial_balance,
        "transactions": [("2026-06-21", "initial deposit", initial_balance)]
    }


def perform_transaction(account, amount, transaction_type):
    if transaction_type == "deposit":
        if amount <= 0:
            print("  ⚠  Deposit amount must be positive.")
            return
        account["balance"] += amount
        account["transactions"].append(("2026-06-21", "deposit", amount))
        print(f"  ✓  Deposited ₦{amount:,.2f}. New balance: ₦{account['balance']:,.2f}")

    elif transaction_type == "withdraw":
        if amount <= 0:
            print("  ⚠  Withdrawal amount must be positive.")
            return
        if amount > account["balance"]:
            print(f"  ✗  Overdraft protection: insufficient funds! "
                  f"Balance is ₦{account['balance']:,.2f}")
        else:
            account["balance"] -= amount
            account["transactions"].append(("2026-06-21", "withdrawal", amount))
            print(f"  ✓  Withdrew ₦{amount:,.2f}. New balance: ₦{account['balance']:,.2f}")
    else:
        print("  ⚠  Unknown transaction type. Use 'deposit' or 'withdraw'.")


def show_transaction_history(account):
    print(f"\n  Transaction History for {account['name']}")
    print(f"  {'DATE':<14} {'TYPE':<20} {'AMOUNT (₦)'}")
    print("  " + "-" * 45)
    for date, t_type, amount in account["transactions"]:
        print(f"  {date:<14} {t_type:<20} {amount:>12,.2f}")


def monthly_summary(account):
    total_deposits = 0
    total_withdrawals = 0
    for _, t_type, amount in account["transactions"]:
        if t_type in ("deposit", "initial deposit"):
            total_deposits += amount
        elif t_type == "withdrawal":
            total_withdrawals += amount

    print(f"\n  ─── Monthly Summary for {account['name']} ───")
    print(f"  Total Deposits    : ₦{total_deposits:>12,.2f}")
    print(f"  Total Withdrawals : ₦{total_withdrawals:>12,.2f}")
    print(f"  Final Balance     : ₦{account['balance']:>12,.2f}")


def exercise5():
    print("=" * 60)
    print("EXERCISE 5 — Bank Account Simulator")
    print("=" * 60)
    print("(Running automated demo — menu loop omitted for batch output)\n")

    acc = create_account("Chisom Okafor", 50000)
    print(f"  Account created for {acc['name']}. Balance: ₦{acc['balance']:,.2f}\n")

    operations = [
        (10000, "deposit"),
        (5000,  "withdraw"),
        (70000, "withdraw"),   # overdraft attempt
        (20000, "deposit"),
        (15000, "withdraw"),
    ]
    for amount, t_type in operations:
        perform_transaction(acc, amount, t_type)

    show_transaction_history(acc)
    monthly_summary(acc)
    print()

exercise5()


# EXERCISE 6 — Multiplication Table & Pattern Generator

def print_pattern_table(n):
    HIGHLIGHT = " * "

    print(f"\n  ── Multiplication Tables 1 to {n} ──")
    for i in range(1, n + 1):
        row = f"  Table of {i:>2}: "
        for j in range(1, n + 1):
            product = i * j
            if product % 3 == 0 or product % 5 == 0 or product % 7 == 0:
                row += f"[{product:>4}*]"
            else:
                row += f" {product:>5} "
        print(row)

    # Triangle pattern
    print(f"\n  ── Triangle Pattern (n={n}) ──")
    for i in range(1, n + 1):
        print("  " + "* " * i)

    # Square border pattern
    print(f"\n  ── Square Border Pattern (n={n}) ──")
    for i in range(1, n + 1):
        if i == 1 or i == n:
            print("  " + "* " * n)
        else:
            print("  * " + "  " * (n - 2) + "*")


def exercise6():
    print("=" * 60)
    print("EXERCISE 6 — Multiplication Table & Pattern Generator")
    print("=" * 60)
    print_pattern_table(10)
    print_pattern_table(15)
    print()
exercise6()

# EXERCISE 9 — Interactive Quiz with Difficulty Levels

QUESTIONS = [
    # (question, answer, difficulty, points)
    ("What is 5 + 3?",                                    "8",         "Easy",   1),
    ("What colour do you get mixing red and blue?",        "purple",    "Easy",   1),
    ("How many days are in a week?",                       "7",         "Easy",   1),
    ("What is the capital of Nigeria?",                    "abuja",     "Easy",   1),
    ("What is 12 x 12?",                                  "144",       "Easy",   1),
    ("What does CPU stand for?",                           "central processing unit", "Medium", 2),
    ("What planet is closest to the Sun?",                 "mercury",   "Medium", 2),
    ("What is the square root of 144?",                   "12",        "Medium", 2),
    ("In Python, what function prints output?",            "print",     "Medium", 2),
    ("What does HTML stand for?",                          "hypertext markup language", "Medium", 2),
    ("What year did Nigeria gain independence?",           "1960",      "Hard",   3),
    ("What is Avogadro's number (approx)?",               "6.022 x 10^23", "Hard", 3),
    ("What does OOP stand for?",                          "object oriented programming", "Hard", 3),
    ("Who developed the Python programming language?",     "guido van rossum", "Hard", 3),
    ("What is the time complexity of binary search?",      "o(log n)",  "Hard",   3),
]


def run_quiz(level):
    filtered = [q for q in QUESTIONS if q[2] == level]
    if not filtered:
        print(f"  No questions found for level: {level}")
        return

    print(f"\n  ── {level} Quiz ({len(filtered)} questions) ──")
    score = 0
    total_possible = sum(q[3] for q in filtered)

    for i, (question, answer, _, points) in enumerate(filtered, 1):
        print(f"\n  Q{i}: {question}")
        user_ans = input("  Your answer: ").strip().lower()
        if user_ans == answer.lower():
            print(f"  ✓ Correct! +{points} point(s)")
            score += points
        else:
            print(f"  ✗ Wrong. Answer: {answer}")

    percentage = (score / total_possible) * 100 if total_possible else 0
    print(f"\n  ── Results: {score}/{total_possible} points ({percentage:.1f}%) ──")

    if percentage >= 80:
        print("  🏆 Outstanding performance! You aced it!")
    elif percentage >= 60:
        print("  👍 Good effort! Keep studying.")
    elif percentage >= 40:
        print("  📚 Fair attempt. Review the material.")
    else:
        print("  💪 Keep practising — you'll get there!")


def exercise9():
    print("=" * 60)
    print("EXERCISE 9 — Interactive Quiz with Difficulty Levels")
    print("=" * 60)
    print("  (This exercise is interactive. Uncomment run_quiz() below to play.)")
    print("  Available levels: Easy | Medium | Hard")
    # Uncomment one or more to play interactively:
    # run_quiz("Easy")
    # run_quiz("Medium")
    # run_quiz("Hard")
    print("  Demo: Showing question list instead.\n")
    print(f"  {'#':<4} {'QUESTION':<45} {'DIFF':<8} {'PTS'}")
    print("  " + "-" * 65)
    for i, (q, a, d, p) in enumerate(QUESTIONS, 1):
        print(f"  {i:<4} {q:<45} {d:<8} {p}")
    print()


exercise9()