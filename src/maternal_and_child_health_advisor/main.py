#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from maternal_and_child_health_advisor.crew import MaternalAndChildHealthAdvisor

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew with default inputs.
    """
    inputs = {
        'topic': 'AI LLMs',
        'current_year': str(datetime.now().year)
    }
    
    try:
        MaternalAndChildHealthAdvisor().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def run_with_inputs(user_inputs):
    """
    Run the crew with personalized user inputs for maternal and child health.
    
    Args:
        user_inputs (dict): Dictionary containing user family information and preferences
    """
    # Prepare inputs for the crew based on user selections
    crew_inputs = {
        'family_name': user_inputs.get('family_name', 'Family'),
        'family_size': user_inputs.get('family_size', 4),
        'is_pregnant': user_inputs.get('is_pregnant', False),
        'pregnancy_week': user_inputs.get('pregnancy_week'),
        'is_first_pregnancy': user_inputs.get('is_first_pregnancy', False),
        'children_under_5': user_inputs.get('children_under_5', 0),
        'children_ages': user_inputs.get('children_ages', []),
        'health_concerns': user_inputs.get('health_concerns', []),
        'location_type': user_inputs.get('location_type', 'Semi-urban'),
        'state': user_inputs.get('state', 'Lagos'),
        'lga': user_inputs.get('lga', ''),
        'transport_access': user_inputs.get('transport_access', 'Limited transport options'),
        'healthcare_access': user_inputs.get('healthcare_access', 'PHC within 30 minutes'),
        'income_level': user_inputs.get('income_level', 'Low income'),
        'insurance_coverage': user_inputs.get('insurance_coverage', False),
        'current_year': str(datetime.now().year),
        'topic': 'Maternal and Child Health in Nigeria',
        'context': f"Family {user_inputs.get('family_name', 'Family')} in {user_inputs.get('state', 'Nigeria')} with {user_inputs.get('children_under_5', 0)} children under 5"
    }
    
    try:
        MaternalAndChildHealthAdvisor().crew().kickoff(inputs=crew_inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        MaternalAndChildHealthAdvisor().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        MaternalAndChildHealthAdvisor().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }
    
    try:
        MaternalAndChildHealthAdvisor().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
