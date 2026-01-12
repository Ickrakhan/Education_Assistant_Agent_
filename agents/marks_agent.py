def marks_agent(text):
    numbers = [int(n) for n in text.split() if n.isdigit()]

    if len(numbers) >= 2:
        obtained = numbers[0]
        total = numbers[1]
        percentage = (obtained / total) * 100
        return f"Percentage: {percentage:.2f}%"

    return "Please provide marks like: 420 out of 600"
