from agents.marks_agent import marks_agent # Import the marks agent for percentage calculation
from agents.subject_agent import subject_agent # Import the subject agent for explanations and fallback answers
from agents.assignment_agent import assignment_agent # Import the assignment agent for generating assignment questions


def router_agent(text): # Router function decides which agent should handle the user query
    text_lower = text.lower()

    # Marks calculation
    if "percentage" in text_lower or "out of" in text_lower:
        return marks_agent(text)

    # Assignment generation
    elif "assignment" in text_lower or "questions" in text_lower:
        return assignment_agent(text)

    # EVERYTHING ELSE goes to subject agent
    else:
        return subject_agent(text)
