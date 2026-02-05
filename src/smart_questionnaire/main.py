#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from smart_questionnaire.crew import SmartQuestionnaire

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        "product_name": "iPhone 15 Pro",
        "price": "€1369.99",
        "purchase_date": "2025-07-01",
        "tags": ["smartphone", "apple", "electronics"],
        "max_questions": 3,
    }
    
    try:
        SmartQuestionnaire().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "product_name": "iPhone 15 Pro",
        "price": "€1369.99",
        "purchase_date": "2025-07-01",
        "tags": ["smartphone", "apple", "electronics"],
        "max_questions": 3,
    }
    try:
        SmartQuestionnaire().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        SmartQuestionnaire().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "product_name": "iPhone 15 Pro",
        "price": "€1369.99",
        "purchase_date": "2025-07-01",
        "tags": ["smartphone", "apple", "electronics"],
        "max_questions": 3,
    }
    
    try:
        SmartQuestionnaire().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
