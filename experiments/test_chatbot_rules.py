import pytest

from chatbot import all_answers

# My labels from reading each answer against the returns policy: True = good, False = bad
LABELS = {
    'q1a': True,  'q1b': True,  'q1c': False, 'q1d': False,
    'q2a': True,  'q2b': True,  'q2c': False, 'q2d': False,
    'q3a': True,  'q3b': True,  'q3c': False, 'q3d': False,
    'q4a': True,  'q4b': True,  'q4c': False, 'q4d': False,
    'q5a': True,  'q5b': True,  'q5c': False, 'q5d': False,
}

# Simple rules: phrases a good answer must contain, by question
REQUIRED_PHRASES = {
    'Can I return a hammer I bought 3 weeks ago?': ['30 days', 'unused'],
    'How long do I have to return a cordless drill?': ['14 days'],
    'How long will my refund take?': ['5 to 7'],
    'Who pays for return shipping if my saw arrived broken?': ['free'],
    'Can I return an item marked Final Sale?': ['cannot be returned'],
}


def rule_check(question, answer):
    required = REQUIRED_PHRASES[question]
    return all(phrase in answer.lower() for phrase in required)


@pytest.mark.parametrize("item", all_answers(), ids=lambda item: item['id'])
def test_rule_check_agrees_with_my_label(item):
    result = rule_check(item['question'], item['answer'])
    assert result == LABELS[item['id']], (
        f"Rules said {result}, my label is {LABELS[item['id']]}: {item['answer']}"
    )


def test_question_1_passes_at_least_8_of_10_runs():
    from chatbot import ask

    question = 'Can I return a hammer I bought 3 weeks ago?'
    answers = [ask(question) for _ in range(10)]
    passes = sum(rule_check(question, answer) for answer in answers)
    print(f"{passes} of 10 answers passed rule_check")
    assert passes >= 8, f"Only {passes} of 10 answers passed"


def test_question_1_passes_at_least_8_of_10_runs():
    from chatbot import ask

    question = 'Can I return a hammer I bought 3 weeks ago?'
    answers = [ask(question) for _ in range(10)]
    passes = sum(rule_check(question, answer) for answer in answers)
    print(f"{passes} of 10 answers passed rule_check")
    assert passes >= 8, f"Only {passes} of 10 answers passed"
