import sys
import string

class QuizBrain:
    """Manages the quiz state, displays questions, and checks user answers."""

    def __init__(self, question_pool):
        # Track the index of the current question
        self.question_number = 0
        # Track the player's current score
        self.score = 0
        # Store the list of Question objects
        self.questions = question_pool

    def next_question(self):
        """Displays the current question, lists its choices, and validates the user's answer."""
        # Retrieve the current Question object and advance the counter
        current_question = self.questions[self.question_number]
        self.question_number += 1

        # Display the question prompt
        print(f"\nQuestion #{self.question_number}: {current_question.question}")

        # Map each letter to its lowercase ('a', 'b', 'c', 'd')
        option_map = {}
        # Pair each uppercase letter with question - assign a question to each letter
        for letter, choice in zip(string.ascii_uppercase, current_question.choices):  # string.ascii_uppercase('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
            print(f"  {letter}. {choice}")
            option_map[letter.lower()] = choice.lower()

        user_input = input("Your answer (or 'q' to quit): ")
        self.check_answer(user_input, current_question.answer, option_map)

    def question_still_exists(self):
        """Returns True if there are unasked questions remaining in the pool."""
        return self.question_number < len(self.questions)

    def check_answer(self, user_input, actual_answer, option_map):
        """Validates the user's input, updates the score, and displays the total score.
        """
        formatted_input = user_input.strip().lower()
        if formatted_input == 'q':
            print(f"Thanks for playing! Final score: {self.score}/{self.question_number - 1}")
            self.exit_game()

        resolved_answer = option_map.get(formatted_input, formatted_input)  # checks both letter and text
        if resolved_answer == actual_answer.strip().lower():
            self.score += 1
            print("You got it right!")
        else:
            print("That is wrong.")
            print(f"The actual answer is: {actual_answer}")
        print(f"Your score is {self.score}/{self.question_number}")

    @staticmethod
    def exit_game():
        sys.exit()


