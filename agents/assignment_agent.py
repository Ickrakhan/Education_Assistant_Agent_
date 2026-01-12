def assignment_agent(text):
    if "python" in text.lower() and "loop" in text.lower():
        return (
            "1. Explain for and while loops.\n"
            "2. Write a program to print numbers from 1 to 10.\n"
            "3. Find sum of first N numbers using loop.\n"
            "4. Print even numbers using loop.\n"
            "5. Explain nested loops."
        )

    return "Please mention subject and topic."
