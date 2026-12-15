"""calc модулийн pytest тестүүд — docstring дахь спецификацид (oracle) тулгуурласан."""

import itertools

import pytest

import calc


# ---------------------------------------------------------------- letter_grade

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (100, "A"), (90, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"),
    ],
    ids=lambda v: str(v),
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ------------------------------------------------------------------------- gpa

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([95], 4.0),
        ([0], 0.0),
        ([90, 80], 3.5),
        ([90, 80, 70, 60, 50], 2.0),
        ([89.99, 79.99, 69.99, 59.99], 1.5),
        ([100, 100, 100], 4.0),
    ],
)
def test_gpa_values(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[90, -1], [101], [50, 100.5]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ----------------------------------------------------------------- scholarship

@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        # 100%
        (3.8, 15, 100),
        (4.0, 30, 100),
        # 100%-ийн зааг давахгүй -> 70%
        (3.79, 15, 70),
        (3.8, 14, 70),
        (3.4, 12, 70),
        # 70%-ийн зааг давахгүй -> 50%
        (3.39, 12, 50),
        (3.4, 11, 50),
        (3.8, 11, 50),
        (3.0, 0, 50),
        # 0%
        (2.99, 100, 0),
        (0.0, 0, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(("gpa_val", "credits"), [(4.0, 30), (3.8, 15), (3.4, 12), (3.0, 0)])
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(-0.01, 15), (4.01, 15), (5, 20), (3.5, -1)],
)
@pytest.mark.parametrize("has_violation", [False, True])
def test_scholarship_invalid_input_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# ----------------------------------------------------------------- total_score

MAXES = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
FIELDS = list(MAXES)


def _args(**overrides):
    base = dict.fromkeys(FIELDS, 0)
    base.update(overrides)
    return [base[f] for f in FIELDS]


def test_total_score_min_and_max():
    assert calc.total_score(*_args()) == 0
    assert calc.total_score(*MAXES.values()) == 100


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((5, 20, 5, 5, 15), 50),
        ((10, 35.5, 8, 9.5, 27), 90),
        ((0, 40, 0, 0, 0), 40),
    ],
)
def test_total_score_sum(args, expected):
    assert calc.total_score(*args) == pytest.approx(expected)


@pytest.mark.parametrize("field", FIELDS)
def test_total_score_field_upper_bound_accepted(field):
    assert calc.total_score(*_args(**{field: MAXES[field]})) == MAXES[field]


# КОД спекийг зөрчсөн (calc.py:62: lab > 50, спек 40): AI алдаа олсон тул xfail(strict=True), тестийг устгаагүй
_LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="КОД спекийг зөрчсөн: calc.py:62 lab > 50 (спек 40), lab=40.01 ValueError өгөхгүй",
)


@pytest.mark.parametrize("field", [pytest.param(f, marks=_LAB_BUG) if f == "lab" else f for f in FIELDS])
@pytest.mark.parametrize("delta", [0.01, 1])
def test_total_score_field_above_max_raises(field, delta):
    with pytest.raises(ValueError):
        calc.total_score(*_args(**{field: MAXES[field] + delta}))


@pytest.mark.parametrize("field", FIELDS)
@pytest.mark.parametrize("value", [-0.01, -1])
def test_total_score_field_negative_raises(field, value):
    with pytest.raises(ValueError):
        calc.total_score(*_args(**{field: value}))


def _boundary_values(mx):
    return [-1, 0, mx / 2, mx, mx + 1, mx + 10]


@pytest.mark.xfail(
    strict=True,
    reason="КОД спекийг зөрчсөн: total_score(5.0, 50, 10, 10, 30) = 105.0 > 100 (calc.py:62)",
)
def test_total_score_result_always_within_0_100():
    """Инвариант: амжилттай буцсан бол үр дүн үргэлж 0-100 хооронд."""
    grid = itertools.product(*(_boundary_values(MAXES[f]) for f in FIELDS))
    for args in grid:
        try:
            result = calc.total_score(*args)
        except ValueError:
            continue
        assert 0 <= result <= 100, f"total_score{args} = {result}"
