MIN_SCORE = 0
MAX_SCORE = 100
PASS_SCORE = 60
ADMISSION_SCORE = 70


def validate_score(score):
    if type(score) is not int:
        raise TypeError("бал має бути цілим числом.")
    if score < MIN_SCORE or score > MAX_SCORE:
        raise ValueError(f"бал має бути між {MIN_SCORE} та {MAX_SCORE}.")
    return score


def parse_score(text):
    try:
        score = int(text)
    except ValueError:
        raise ValueError("бал має бути цілим числом, а не текстом.")
    return validate_score(score)


def worksheet_score(score):
    score = validate_score(score)
    if score >= PASS_SCORE:
        return "зараховано"
    return "не зараховано"


def average_score(scores):
    if not scores:
        raise ValueError("список балів не може бути порожнім.")
    total = sum(validate_score(score) for score in scores)
    return total / len(scores)


def is_admitted(scores):
    if not scores:
        return "не допущено"
    if average_score(scores) >= ADMISSION_SCORE:
        return "допущено"
    return "не допущено"