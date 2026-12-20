#FINAL PROJECT: PYTHON FUNDAMENTALS - INTERACTIVE MENU PROGRAM

print("Welcome to Interactive Menu Program!")

while True:
    name = input("Enter your name ---> ")
    if name:
        break
    print("Name cannot be empty. Please try again.")

print(f"Hello {name}! Nice to meet you.")

start_menu = False
while not start_menu:
    answer = input("\nWould you like to start the menu program? (yes/no): ")
    if answer in ("yes"):
        start_menu = True
    elif answer in ("no"):
        print("Okay, let's check again...")
    else:
        print("Please enter 'yes' or 'no'.")

# Menu loop

def clear_hint():
    # A little pause so the user can read program output.
    input("\nPress Enter to continue ---> ")


def get_menu_choice(prompt: str, valid_options: list[str]) -> str:
    # Continue until a valid option is entered.
    while True:
        choice = input(prompt)
        if choice in valid_options:
            return choice
        print("")


# ==========================================
# TOPIC 1: PRINT STATEMENTS
# ==========================================
def print_basic_demo():
    print("\n--- Basic Print & Formatting ---")
    name = "Rhom"
    print("Hello,", name,"! Welcome to Python Fundamentals.")
    score = 95.5
    print("Using comma separation:", name, "scored", score)
    print("Line 1\nLine 2\t(Tabbed)")


def print_sep_end_demo():
    print("\n--- Using 'sep' and 'end' Parameters ---")
    print("2026", "12", "20", sep="-")
    print("Loading", end="... ")
    print("Done!")
    print("Python", "is", "fun", sep=" | ", end=" !\n")


def submenu_print():
    while True:
        print("\n==== SUBMENU: PRINT STATEMENTS ====")
        print("1. Basic Print & F-Strings")
        print("2. Custom 'sep' and 'end' Parameters")
        print("0. Back to Main Menu")
        choice = get_menu_choice("Select an option: ", ["1", "2", "0"])
        if choice == "1":
            print_basic_demo()
        elif choice == "2":
            print_sep_end_demo()
        elif choice == "0":
            break


# ==========================================
# TOPIC 2: VARIABLES
# ==========================================
def variables_types_demo():
    print("\n--- Variables ---")
    student_name = "Rhom"        # str
    age = 19                     # int
    gwa = 92.25                  # float
    is_enrolled = True           # bool

    print(f"student_name = {student_name!r} | type: {type(student_name).__name__}")
    print(f"age          = {age} | type: {type(age).__name__}")
    print(f"gwa          = {gwa} | type: {type(gwa).__name__}")
    print(f"is_enrolled  = {is_enrolled} | type: {type(is_enrolled).__name__}")


def type_casting_demo():
    print("\n--- Type Casting Example ---")
    raw_input = input("Enter a whole number as text (e.g., 25): ")
    try:
        num = int(raw_input)
        as_float = float(num)
        print(f"Converted to int: {num} + 10 = {num + 10}")
        print(f"Converted to float: {as_float}")
    except ValueError:
        print(f"[Error] '{raw_input}' cannot be converted into an integer.")


def submenu_variables():
    while True:
        print("\n=========== SUBMENU: VARIABLES ==========")
        print("1. Inspect Common Data Types")
        print("2. Interactive Type Casting")
        print("0. Back to Main Menu")
        choice = get_menu_choice("Select an option: ", ["1", "2", "0"])
        if choice == "1":
            variables_types_demo()
        elif choice == "2":
            type_casting_demo()
        elif choice == "0":
            break


# ==========================================
# TOPIC 3: OPERATORS
# ==========================================
def arithmetic_operators_demo():
    print("\n--- Arithmetic Operators ---")
    try:
        a = float(input("Enter first number (a): "))
        b = float(input("Enter second number (b): "))
    except ValueError:
        print("Invalid numeric values.")
        return

    print(a, "+", b, "=", a + b)
    print(a, "-", b, "=", a - b)
    print(a, "*", b, "=", a * b)
    if b != 0:
        print(a, "/", b, "=", a / b)
        print(a, "//", b, "=", a // b, "(Floor division)")
        print(a, "%", b, "=", a % b, "(Remainder / Modulo)")
    else:
        print("Division, floor division, and modulo skipped (cannot divide by zero).")
    print(a, "**", b, "=", a ** b, "(Exponentiation)")


def comparison_logical_demo():
    print("\n--- Comparison & Logical Operators ---")
    try:
        x = int(input("Enter an integer grade (0-100): "))
    except ValueError:
        print("Invalid integer input.")
        return

    passing = x >= 75
    honors = (x >= 90) and (x <= 100)
    out_of_range = (x < 0) or (x > 100)

    print("x >= 75 (Passing):", passing)
    print("90 <= x <= 100 (Honors):", honors)
    print("Out of 0-100 range:", out_of_range)


def submenu_operators():
    while True:
        print("\n=========== SUBMENU: OPERATORS ==========")
        print("1. Arithmetic Calculator")
        print("2. Comparison & Logical Checks")
        print("0. Back to Main Menu")
        choice = get_menu_choice("Select an option: ", ["1", "2", "0"])
        if choice == "1":
            arithmetic_operators_demo()
        elif choice == "2":
            comparison_logical_demo()
        elif choice == "0":
            break


# ==========================================
# TOPIC 4: CONDITIONALS
# ==========================================
def grade_evaluator():
    print("\n--- If / Elif / Else Grade Evaluator ---")
    try:
        grade = float(input("Enter numerical grade (0 - 100): "))
    except ValueError:
        print("Invalid number.")
        return

    if grade < 0 or grade > 100:
        print("Grade must be between 0 and 100.")
    elif grade >= 90:
        print("Rating: A (Excellent)")
    elif grade >= 80:
        print("Rating: B (Very Good)")
    elif grade >= 75:
        print("Rating: C (Passed)")
    else:
        print("Rating: F (Needs Improvement)")


def even_odd_checker():
    print("\n--- Even or Odd Checker ---")
    try:
        n = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid integer.")
        return

    status = "Even" if n % 2 == 0 else "Odd"
    print(f"The number {n} is {status}.")


def submenu_conditionals():
    while True:
        print("\n=========== SUBMENU: CONDITIONALS ==========")
        print("1. Grade Evaluator (if / elif / else)")
        print("2. Even or Odd Checker")
        print("0. Back to Main Menu")
        choice = get_menu_choice("Select an option: ", ["1", "2", "0"])
        if choice == "1":
            grade_evaluator()
        elif choice == "2":
            even_odd_checker()
        elif choice == "0":
            break


# ==========================================
# TOPIC 5: LOOPS
# ==========================================
def multiplication_table_for():
    print("\n--- For Loop: Multiplication Table ---")
    try:
        base = int(input("Enter a number for its multiplication table: "))
        limit = int(input("Multiply up to what number? (e.g., 10): "))
    except ValueError:
        print("Invalid integers.")
        return

    if limit < 1:
        print("Limit should be at least 1.")
        return

    for i in range(1, limit + 1):
        print(base, "x", i, "=", base * i)


def countdown_while():
    print("\n--- While Loop: Countdown ---")
    try:
        start = int(input("Enter starting countdown number (1-20): "))
    except ValueError:
        print("Invalid integer.")
        return

    if start < 1 or start > 20:
        print("Invalid. Choose a number between 1 and 20.")
        return

    while start > 0:
        print(start)
        start -= 1
    print("Blast off!")


def submenu_loops():
    while True:
        print("\n============ SUBMENU: LOOPS ===========")
        print("1. Multiplication Table ('for' loop)")
        print("2. Countdown Timer ('while' loop)")
        print("0. Back to Main Menu")
        choice = get_menu_choice("Select an option: ", ["1", "2", "0"])
        if choice == "1":
            multiplication_table_for()
        elif choice == "2":
            countdown_while()
        elif choice == "0":
            break


# ==========================================
# TOPIC 6: LISTS
# ==========================================
def list_manager_demo():
    print("\n--- Interactive List Operations ---")
    items = ["apple", "banana", "grapes"]
    while True:
        print("\nCurrent List:", items)
        print("a. Append an item")
        print("b. Remove an item by value")
        print("c. Sort list alphabetically")
        print("d. Done")
        action = input("Choose action (a/b/c/d): ").strip().lower()

        if action == "a":
            new_item = input("Enter item to add: ").strip()
            if new_item:
                items.append(new_item)
                print(f"Added '{new_item}'.")
            else:
                print("Item cannot be empty.")
        elif action == "b":
            rem_item = input("Enter exact item to remove: ").strip()
            if rem_item in items:
                items.remove(rem_item)
                print("Removed", rem_item,".")
            else:
                print(rem_item, "not found in list.")
        elif action == "c":
            items.sort()
            print("List sorted.")
        elif action == "d":
            break
        else:
            print("Invalid choice. Use a, b, c, or d.")


def list_stats_demo():
    print("\n--- List Indexing, Slicing & Statistics ---")
    nums = [12, 45, 7, 23, 89, 34]
    print("Numbers list:", nums)
    print("First item [0]:", nums[0], "| Last item [-1]:", nums[-1])
    print("Slice [1:4]:", nums[1:4])
    print("Count: {len(nums)} | Min: {min(nums)} | Max: {max(nums)} | Sum: {sum(nums)}")


def submenu_lists():
    while True:
        print("\n============ SUBMENU: LISTS ===========")
        print("1. Interactive List Manager (append/remove/sort)")
        print("2. Indexing, Slicing & Built-in List Functions")
        print("0. Back to Main Menu")
        choice = get_menu_choice("Select an option: ", ["1", "2", "0"])
        if choice == "1":
            list_manager_demo()
        elif choice == "2":
            list_stats_demo()
        elif choice == "0":
            break


# ==========================================
# TOPIC 7: FUNCTIONS
# ==========================================
def calculate_area(length: float, width: float) -> float:
    # Return the area of a rectangle.
    return length * width


def greet_me(name: str, greeting: str = "Hello") -> str:
    # Return a formatted greeting using a default parameter.
    return f"{greeting}", "{name}"

def functions_demo():
    print("\n--- Defining & Calling Functions ---")
    user_name = input("Enter your name: ")
    print("Hello", user_name,"!")
    print("Welcome back", user_name,"!")

    try:
        l = float(input("Enter rectangle length: "))
        w = float(input("Enter rectangle width: "))
        area = l * w
        print("Returned area from calculate_area ", area)
    except ValueError:
        print("Invalid numbers for length and width.")


def submenu_functions():
    while True:
        print("\n=========== SUBMENU: FUNCTIONS ==========")
        print("1. Parameters & Return Values")
        print("0. Back to Main Menu")
        choice = get_menu_choice("Select an option: ", ["1", "0"])
        if choice == "1":
            functions_demo()
        elif choice == "0":
            break

# ==========================================
# MAIN MENU
# ==========================================
def main_menu():
    while True:
        print("\n==========================================")
        print("\t\tMAIN MENU\t\t\t")
        print("==========================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit")
        print("==========================================")

        choice = get_menu_choice("Enter your choice (1-8): ", ["1", "2", "3", "4", "5", "6", "7", "8"])

        if choice == "1":
            submenu_print()
        elif choice == "2":
            submenu_variables()
        elif choice == "3":
            submenu_operators()
        elif choice == "4":
            submenu_conditionals()
        elif choice == "5":
            submenu_loops()
        elif choice == "6":
            submenu_lists()
        elif choice == "7":
            submenu_functions()
            clear_hint()
        elif choice == "8":
            print("\nThank you for using the Interactive Menu Program. Goodbye!")
            break

if __name__ == "__main__":
    main_menu()
