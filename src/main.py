from src.utils.data import data
from question_model import Question
from quiz_brain import QuizBrain
from src.utils.quiz_game_logo import logo
import sys
import html
import random


def get_data(data_source):
    """Parses raw data into a list of Question objects with shuffled choices."""
    questions_pool = []

    # Loop through each item in the dataset
    for item in data_source[0]['results']:
        # Decode HTML entities (e.g., &quot; -> ", &deg; -> °)
        question_text = html.unescape(item['question'])
        correct_answer = html.unescape(item['correct_answer'])
        incorrect_answers = [html.unescape(item) for item in item['incorrect_answers']]

        # Combine correct and incorrect answers, then shuffle their order
        choices = incorrect_answers + [correct_answer]
        random.shuffle(choices)
        new_question = Question(question_text, correct_answer, choices)

        # Create a Question object and add it to the pool
        questions_pool.append(new_question)
    return questions_pool

def get_next_question(question):
    """Loops through all questions in the QuizBrain instance."""
    while question.question_still_exists():
        question.next_question()

def play_quiz(data_source):
    """Runs the main game loop and handles the replay or quit."""
    while True:
        print(logo)

        questions_pool = get_data(data_source)
        question = QuizBrain(questions_pool)

        # Play through all questions
        get_next_question(question)

        print(f"You've completed the quiz! Final score: {question.score}/{question.question_number}")
        user_input = input("Do you want to continue? (y/n): ").strip().lower()
        if user_input != 'y':
            sys.exit()

if __name__ == '__main__':
   play_quiz(data)


