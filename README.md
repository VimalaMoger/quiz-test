# Trivia Game

**Multiple-Choice Questions Quiz**

![Trivia Game Logo](asset/quiz_logo.png)

## How It Works

- **`Question` Class:** Defines the `question`, `answer`, and `choices` attributes in the `__init__()` method to represent a single trivia item.
- **Data Loading:** Iterates through the data file to extract each question, correct answer, and list of choices into `Question` objects.
- **Question Pool:** Stores all `Question` objects in a `question_pool` list, which serves questions to the user one at a time.
- **`QuizBrain` Class:** Manages the core game logic, including displaying the next question, checking if unasked questions remain, validating user answers, and tracking the score.
- **Entry Point:** Starts the game by invoking `play_quiz()` from `main.py`.