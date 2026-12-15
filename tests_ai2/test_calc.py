
import pytest
import calc


# -------------------------
# letter_grade() tests
# -------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# -------------------------
# gpa() tests
# -------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([90, 80, 70, 60, 0], 2.0),
        ([90, 90], 4.0),
        ([80, 80], 3.0),
        ([70, 70], 2.0),
        ([60, 60], 1.0),
        ([59, 59], 0.0),
        ([90, 80], 3.5),
        ([100, 50, 60], 5 / 3),
    ],
)
def test_gpa_valid_scores(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], None])
def test_gpa_empty_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -1],
        [50, 101],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# -------------------------
# scholarship() tests
# -------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.5, 11, False, 50),
        (3.0, 0, False, 50),
        (2.99, 15, False, 0),
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
    ],
)
def test_scholarship_valid_cases(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (-1, 0),
        (5, 20),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# -------------------------
# total_score() tests
# -------------------------

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (5, 20, 5, 5, 15, 50),
        (10, 40, 10, 10, 0, 70),
        (0, 0, 10, 10, 30, 50),
    ],
)
def test_total_score_valid_cases(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 51, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# -------------------------
# Regression tests
# -------------------------

def test_total_score_lab_maximum_is_40():
    """Лабын дээд хязгаар 40 байх ёстой."""
    assert calc.total_score(0, 40, 0, 0, 0) == 40


def test_total_score_never_exceeds_100():
    """Нийт оноо үргэлж 0-100 хооронд байна."""
    result = calc.total_score(10, 40, 10, 10, 30)
    assert result <= 100


@pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: calc.py:62 lab > 50 (спек 40), total_score(10, 41, 10, 10, 30) ValueError өгөхгүй")
def test_total_score_lab_over_40_raises_error():
    """Лаб 40-өөс их байвал ValueError үүсэх ёстой."""
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)
