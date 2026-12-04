
import pytest
from chatbot.bot import all_answers, ask
from difflib import SequenceMatcher


def rule_check(question, answer):
    answer = answer.lower()
    question = question.lower()

    if "hammer" in question:
        return (
            ("30 days" in answer or "a month" in answer)
            and "original packaging" in answer
            and "unused" in answer
            and "full refund" in answer
            and "shipping costs" not in answer
        )

    elif "cordless drill" in question:
        return (
            ("14 days" in answer or "two weeks" in answer)
            and ("original packaging" in answer or "box" in answer)
            and "unused" in answer
            and "60 days" not in answer
        )

    elif "refund take" in question:
        return (
            "5 to 7" in answer
            and ("business days" in answer or "working days" in answer)
            and ("original payment method" in answer
                 or "card or account" in answer)
            and ("receive" in answer or "have your return" in answer)
            and "instantly" not in answer
        )

    elif "return shipping" in question:
        return (
            "free" in answer
            and ("broken" in answer or "faulty" in answer
                 or "damaged" in answer)
            and "replacement" not in answer
        )

    elif "final sale" in question:
        return (
            ("cannot be returned" in answer
             or "not eligible for return" in answer)
            and "store credit" not in answer
        )

    return False


labels = {
    "q1c": False,
    "q1a": True,
    "q1d": False,
    "q1b": True,
    "q2b": True,
    "q2d": False,
    "q2a": True,
    "q2c": False,
    "q3d": False,
    "q3c": False,
    "q3b": True,
    "q3a": True,
    "q4a": True,
    "q4c": False,
    "q4d": False,
    "q4b": True,
    "q5c": False,
    "q5b": True,
    "q5a": True,
    "q5d": False
}


references = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",

    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",

    "q3": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",

    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",

    "q5": "Items marked Final Sale cannot be returned."
}


THRESHOLD = 0.25


def similarity_check(answer, reference):
    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()


def similarity_pass(answer, reference):
    score = similarity_check(answer, reference)
    return score >= THRESHOLD


@pytest.mark.parametrize("item", all_answers())
def test_rule_check(item):
    expected = labels[item["id"]]
    actual = rule_check(item["question"], item["answer"])

    assert actual == expected, (
        f"Failed for item {item['id']}: "
        f"expected {expected}, got {actual}"
    )


@pytest.mark.parametrize("item", all_answers())
def test_similarity(item):
    question_id = item["id"][:2]
    reference = references[question_id]

    score = similarity_check(item["answer"], reference)

    print(f"\n{item['id']}: Similarity = {score:.2f}")

    assert similarity_pass(item["answer"], reference), (
        f"{item['id']} scored {score:.2f}, "
        f"below threshold {THRESHOLD}"
    )



def test_similarity_summary():
    caught_bad = []
    passed_good = []
    missed_bad = []
    flagged_good = []

    for item in all_answers():
        question_id = item["id"][:2]
        reference = references[question_id]

        score = similarity_check(item["answer"], reference)
        actual = score >= THRESHOLD
        expected = labels[item["id"]]

        if expected is False and actual is False:
            caught_bad.append(item["id"])

        elif expected is True and actual is True:
            passed_good.append(item["id"])

        elif expected is False and actual is True:
            missed_bad.append(item["id"])

        elif expected is True and actual is False:
            flagged_good.append(item["id"])

def test_question_one_returns_acceptable_answers():
    question = "Can I return a hammer I bought 3 weeks ago?"
    passed = 0

    for _ in range(10):
        answer = ask(question)

        if rule_check(question, answer):
            passed += 1

    print(f"\nAcceptable answers: {passed}/10")

    assert passed >= 8, (
        f"Expected at least 8 acceptable answers, but got {passed}/10"
    )
