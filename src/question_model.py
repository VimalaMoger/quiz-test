
class Question:
    """Represents a single trivia question along with its correct answer and choices."""

    def __init__(self, question, answer, choices = None):
        # Store the question text
        self.question = question
        # Store the correct answer string
        self.answer = answer
        # Store the list of possible choices (defaults to an empty list if none provided)
        self.choices = choices or []
