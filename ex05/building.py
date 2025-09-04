import sys

def sanitize_user_input() -> str:
    """get the argument and check if the argument is given"""
    if len(sys.argv) == 1:
        return input("No string given. Please provide me a string: ")
    elif len(sys.argv) != 2:
        raise AssertionError("Exactly one argument must be provided.")
    else:
        return sys.argv[1]

def traverse_input(user_input: str) -> dict:
    """Traverse the input string and count character types"""
    punctuation_marks = set("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")

    stats = {
        "total_characters": 0,
        "upper_characters": 0,
        "lower_characters": 0,
        "punctuation_marks": 0,
        "digits": 0,
        "spaces": 0,
    }

    for c in user_input:
        stats["total_characters"] += 1
        if c.isupper():
            stats["upper_characters"] += 1
        if c.islower():
            stats["lower_characters"] += 1
        if c.isdigit():
            stats["digits"] += 1
        if c.isspace():
            stats["spaces"] += 1
        if c in punctuation_marks:
            stats["punctuation_marks"] += 1

    return stats

def main():
    userInput = sanitize_user_input()
    stats = traverse_input(userInput)
    print(stats)

if __name__ == "__main__":
    main()