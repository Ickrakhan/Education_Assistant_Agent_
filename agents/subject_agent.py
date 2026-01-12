def subject_agent(text):
    text_lower = text.lower()

    if "machine learning" in text_lower:
        return (
            "Machine Learning is a branch of Artificial Intelligence "
            "that enables systems to learn from data and improve performance "
            "without being explicitly programmed."
        )

    if "python" in text_lower:
        return (
            "Python is a high-level programming language known for its "
            "simplicity, readability, and wide use in data science and AI."
        )

    if "loop" in text_lower:
        return (
            "Loops are used in programming to repeat a block of code. "
            "Common types include for loops and while loops."
        )

    # 🔥 FINAL FALLBACK (MOST IMPORTANT)
    return (
        f"'{text}' is an academic-related query. "
        "This assistant provides concise explanations, calculations, "
        "and assignment support to help students understand concepts better."
    )
