import pytest
import calc

_NAN_BUG = pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: NaN 0-100/0-4 мужид ороогүй ч ValueError өгөхгүй (харьцуулалт False буцаадаг)")
_LAB_BUG = pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: calc.py:62 lab > 50 (спек 40), lab=40.001 ValueError өгөхгүй")


# ==========================================
# 1. LETTER_GRADE - Additional boundary tests
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0.0, "F"),
        (59.999, "F"),
        (60.0, "D"),
        (69.999, "D"),
        (70.0, "C"),
        (79.999, "C"),
        (80.0, "B"),
        (89.999, "B"),
        (90.0, "A"),
        (99.999, "A"),
        (100.0, "A"),
    ],
)
def test_letter_grade_decimal_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [
        -0.0001,
        100.0001,
        -100,
        200,
    ],
)
def test_letter_grade_outside_boundaries(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "score",
    [
        float("inf"),
        float("-inf"),
    ],
)
def test_letter_grade_infinity(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@_NAN_BUG
def test_letter_grade_nan():
    # NaN нь < болон > харьцуулалтад False буцаадаг.
    # Спецификацийн дагуу ValueError хүлээнэ.
    with pytest.raises(ValueError):
        calc.letter_grade(float("nan"))


# ==========================================
# 2. GPA - Additional combinations
# ==========================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
        ([90, 80, 70, 60, 59], 2.0),
        ([90, 90, 80, 80], 3.5),
        ([60, 70, 80, 90], 2.5),
        ([59.99, 60, 69.99, 70], 1.0),
        ([89.99, 90, 79.99, 80], 3.0),
    ],
)
def test_gpa_additional_combinations(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    "scores",
    [
        [float("inf")],
        [float("-inf")],
        pytest.param([float("nan")], marks=_NAN_BUG),
    ],
)
def test_gpa_non_finite_values(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


def test_gpa_single_score():
    assert calc.gpa([85]) == 3.0


def test_gpa_large_number_of_scores():
    scores = [90] * 1000
    assert calc.gpa(scores) == 4.0


# ==========================================
# 3. SCHOLARSHIP - Threshold combinations
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 14, False, 70),
        (3.8, 15, False, 100),
        (3.4, 11, False, 50),
        (3.4, 12, False, 70),
        (3.0, 0, False, 50),
        (2.999, 100, False, 0),
        (4.0, 0, False, 50),
        (3.99, 15, False, 100),
        (3.79, 12, False, 70),
        (3.39, 15, False, 50),
        (0, 0, False, 0),
        (4.0, 100, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_threshold_combinations(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.0001, 15),
        (4.0001, 15),
        (0, -0.0001),
        (4.1, -1),
    ],
)
def test_scholarship_invalid_boundary_values(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_violation_overrides_all_conditions():
    assert calc.scholarship(4.0, 30, True) == 0


# ==========================================
# 4. TOTAL_SCORE - Additional combinations
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (10, 40, 10, 10, 30, 100),
        (0, 0, 0, 0, 0, 0),
        (10, 40, 0, 0, 0, 50),
        (0, 0, 10, 10, 30, 50),
        (5, 20, 5, 5, 15, 50),
        (1, 1, 1, 1, 1, 5),
        (9.99, 39.99, 9.99, 9.99, 29.99, 99.95),
        (0, 40, 10, 10, 30, 90),
    ],
)
def test_total_score_additional_combinations(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-0.001, 0, 0, 0, 0),
        (10.001, 0, 0, 0, 0),
        (0, -0.001, 0, 0, 0),
        pytest.param(0, 40.001, 0, 0, 0, marks=_LAB_BUG),
        (0, 0, -0.001, 0, 0),
        (0, 0, 10.001, 0, 0),
        (0, 0, 0, -0.001, 0),
        (0, 0, 0, 10.001, 0),
        (0, 0, 0, 0, -0.001),
        (0, 0, 0, 0, 30.001),
    ],
)
def test_total_score_decimal_invalid_boundaries(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# 5. TYPE TESTS
# ==========================================

@pytest.mark.parametrize(
    "score",
    ["90", None, [], {}],
)
def test_letter_grade_invalid_types(score):
    with pytest.raises((TypeError, ValueError)):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "scores",
    [
        ["90", 80],
        [None],
        [{}],
        [[90]],
    ],
)
def test_gpa_invalid_element_types(scores):
    with pytest.raises((TypeError, ValueError, KeyError)):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        ("3.8", 15),
        (3.8, "15"),
        (None, 15),
        (3.8, None),
    ],
)
def test_scholarship_invalid_types(gpa_val, credits):
    with pytest.raises((TypeError, ValueError)):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        ("10", 40, 10, 10, 30),
        (10, "40", 10, 10, 30),
        (10, 40, None, 10, 30),
        (10, 40, 10, [], 30),
        (10, 40, 10, 10, "30"),
    ],
)
def test_total_score_invalid_types(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises((TypeError, ValueError)):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# 6. NON-FINITE INPUTS
# ==========================================

@pytest.mark.parametrize(
    "value",
    [
        float("inf"),
        float("-inf"),
        pytest.param(float("nan"), marks=_NAN_BUG),
    ],
)
def test_scholarship_non_finite_gpa(value):
    with pytest.raises(ValueError):
        calc.scholarship(value, 15, False)


@pytest.mark.parametrize(
    "value",
    [
        float("inf"),
        float("-inf"),
        pytest.param(float("nan"), marks=_NAN_BUG),
    ],
)
def test_total_score_non_finite_inputs(value):
    with pytest.raises(ValueError):
        calc.total_score(value, 0, 0, 0, 0)
