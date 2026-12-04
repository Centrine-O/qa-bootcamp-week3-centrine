from difflib import SequenceMatcher

import pytest

from chatbot import all_answers
from test_chatbot_rules import LABELS

# Reference answer for each question: the matching line of the returns policy
REFERENCES = {
    'Can I return a hammer I bought 3 weeks ago?':
        'Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.',
    'How long do I have to return a cordless drill?':
        'Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.',
    'How long will my refund take?':
        'Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.',
    'Who pays for return shipping if my saw arrived broken?':
        'Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.',
    'Can I return an item marked Final Sale?':
        'Items marked Final Sale cannot be returned.',
}

THRESHOLD = 0.65


def similarity(question, answer):
    reference = REFERENCES[question]
    return SequenceMatcher(None, answer.lower(), reference.lower()).ratio()


@pytest.mark.parametrize("item", all_answers(), ids=lambda item: item['id'])
def test_similarity_agrees_with_my_label(item):
    score = similarity(item['question'], item['answer'])
    passed = score >= THRESHOLD
    assert passed == LABELS[item['id']], (
        f"Score {score:.2f}, passed={passed}, my label is {LABELS[item['id']]}"
    )
