"""calc модулийн нэмэлт тестүүд: нарийн зааг, хослол, төрөл, тусгай float, инвариант, интеграц.

100% мөр/салаа хамралт нь спецификацийг бүрэн шалгасан гэсэн үг биш тул
эдгээр тест нь docstring-ийн oracle-оос шууд гаргасан хүлээгдэж буй утгуудыг
илүү өргөн оролтын орон зайд тулгана.
"""

import copy
import itertools
import math

import pytest

import calc


# ------------------------------------------------------------ oracle (спекээс)

def oracle_letter(score):
    if not (0 <= score <= 100):
        raise ValueError
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def oracle_scholarship(gpa_val, credits, has_violation):
    if not (0 <= gpa_val <= 4) or not (credits >= 0):
        raise ValueError
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


TOTAL_MAX = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
FIELDS = list(TOTAL_MAX)


def _args(**overrides):
    base = dict.fromkeys(FIELDS, 0)
    base.update(overrides)
    return [base[f] for f in FIELDS]


# ======================================================== letter_grade — нэмэлт

@pytest.mark.parametrize("boundary", [60, 70, 80, 90])
def test_letter_grade_just_below_boundary_is_lower_grade(boundary):
    just_below = math.nextafter(boundary, 0)
    assert calc.letter_grade(just_below) == oracle_letter(just_below)
    assert calc.letter_grade(just_below) != calc.letter_grade(boundary)


@pytest.mark.parametrize("edge", [0, 100])
def test_letter_grade_just_outside_range_raises(edge):
    outside = math.nextafter(edge, -1 if edge == 0 else 200)
    with pytest.raises(ValueError):
        calc.letter_grade(outside)


def test_letter_grade_matches_oracle_on_fine_grid():
    for i in range(0, 10001):  # 0.00 .. 100.00, алхам 0.01
        s = i / 100
        assert calc.letter_grade(s) == oracle_letter(s), s


def test_letter_grade_is_monotonic():
    order = "FDCBA"
    ranks = [order.index(calc.letter_grade(s / 2)) for s in range(0, 201)]
    assert ranks == sorted(ranks)


@pytest.mark.parametrize("score", [0, 59, 60, 75, 90, 100])
def test_letter_grade_int_and_float_agree(score):
    assert calc.letter_grade(score) == calc.letter_grade(float(score))


@pytest.mark.parametrize("score", [math.inf, -math.inf])
def test_letter_grade_infinity_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.xfail(reason="NaN нь 0-100 мужид ороогүй тул ValueError хүлээгдэнэ; модуль шалгадаггүй", strict=True)
def test_letter_grade_nan_raises():
    with pytest.raises(ValueError):
        calc.letter_grade(math.nan)


@pytest.mark.parametrize("bad", ["90", None, [90]])
def test_letter_grade_wrong_type_raises(bad):
    with pytest.raises((TypeError, ValueError)):
        calc.letter_grade(bad)


# ================================================================= gpa — нэмэлт

@pytest.mark.parametrize(
    ("score", "points"),
    [(100, 4), (90, 4), (89.99, 3), (80, 3), (79.99, 2), (70, 2),
     (69.99, 1), (60, 1), (59.99, 0), (0, 0)],
)
def test_gpa_single_score_equals_points(score, points):
    assert calc.gpa([score]) == pytest.approx(points)


def test_gpa_order_independent():
    scores = [95, 85, 72, 61, 10]
    assert calc.gpa(scores) == pytest.approx(calc.gpa(list(reversed(scores))))


def test_gpa_accepts_tuple():
    assert calc.gpa((90, 80)) == pytest.approx(3.5)


def test_gpa_does_not_mutate_input():
    scores = [90, 80, 70]
    snapshot = copy.deepcopy(scores)
    calc.gpa(scores)
    assert scores == snapshot


def test_gpa_result_always_within_0_4():
    samples = [0, 59.99, 60, 69.99, 70, 79.99, 80, 89.99, 90, 100]
    for r in range(1, 4):
        for combo in itertools.combinations_with_replacement(samples, r):
            g = calc.gpa(list(combo))
            assert 0 <= g <= 4, combo


def test_gpa_large_list():
    assert calc.gpa([90] * 1000 + [0] * 1000) == pytest.approx(2.0)


@pytest.mark.parametrize("position", [0, 2, 4])
def test_gpa_single_invalid_anywhere_raises(position):
    scores = [90, 80, 70, 60, 50]
    scores[position] = 100.01
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize("empty", [(), []])
def test_gpa_empty_sequences_raise(empty):
    with pytest.raises(ValueError):
        calc.gpa(empty)


# ========================================================= scholarship — нэмэлт

GPA_POINTS = [0.0, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0]
CREDIT_POINTS = [0, 11, 11.99, 12, 14, 14.99, 15, 30]


@pytest.mark.parametrize("has_violation", [False, True])
def test_scholarship_matches_oracle_on_boundary_grid(has_violation):
    for g, c in itertools.product(GPA_POINTS, CREDIT_POINTS):
        assert calc.scholarship(g, c, has_violation) == oracle_scholarship(g, c, has_violation), (g, c)


def test_scholarship_monotonic_in_gpa_and_credits():
    for c in CREDIT_POINTS:
        vals = [calc.scholarship(g, c, False) for g in GPA_POINTS]
        assert vals == sorted(vals), c
    for g in GPA_POINTS:
        vals = [calc.scholarship(g, c, False) for c in CREDIT_POINTS]
        assert vals == sorted(vals), g


def test_scholarship_return_values_are_from_allowed_set():
    for g, c, v in itertools.product(GPA_POINTS, CREDIT_POINTS, [False, True]):
        assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(0, 0), (4, 0), (0, 1000)],
)
def test_scholarship_extreme_valid_inputs_do_not_raise(gpa_val, credits):
    calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (math.nextafter(0, -1), 15),
        (math.nextafter(4, 5), 15),
        (3.5, math.nextafter(0, -1)),
        (math.inf, 15),
        (-math.inf, 15),
        (3.5, -math.inf),
        (-1, -1),
    ],
)
def test_scholarship_out_of_range_edges_raise(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.xfail(reason="NaN нь gpa 0-4 мужид ороогүй тул ValueError хүлээгдэнэ; модуль шалгадаггүй", strict=True)
@pytest.mark.parametrize(("gpa_val", "credits"), [(math.nan, 15), (3.5, math.nan)])
def test_scholarship_nan_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ========================================================= total_score — нэмэлт

@pytest.mark.parametrize("field", FIELDS)
def test_total_score_just_below_max_accepted(field):
    value = TOTAL_MAX[field] - 0.01
    assert calc.total_score(*_args(**{field: value})) == pytest.approx(value)


_LAB_BUG = pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: calc.py:62 lab > 50 (спек 40), lab 40-өөс их ч ValueError өгөхгүй")


@pytest.mark.parametrize(
    "lab",
    [pytest.param(v, marks=_LAB_BUG) for v in (40.01, 45, 49.99, 50)] + [50.01],
)
def test_total_score_lab_above_40_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(*_args(lab=lab))


@pytest.mark.parametrize("lab", [pytest.param(v, marks=_LAB_BUG) for v in (40.01, 45, 50)])
def test_total_score_lab_above_40_with_others_max_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(10, lab, 10, 10, 30)


@pytest.mark.parametrize(("f1", "f2"), list(itertools.combinations(FIELDS, 2)))
def test_total_score_two_fields_out_of_range_raises(f1, f2):
    with pytest.raises(ValueError):
        calc.total_score(*_args(**{f1: TOTAL_MAX[f1] + 1, f2: -1}))


def test_total_score_equals_sum_on_valid_grid():
    grids = [[0, TOTAL_MAX[f] / 2, TOTAL_MAX[f]] for f in FIELDS]
    for args in itertools.product(*grids):
        result = calc.total_score(*args)
        assert result == pytest.approx(sum(args))
        assert 0 <= result <= 100


def test_total_score_all_max_except_one_zero():
    for f in FIELDS:
        args = dict(TOTAL_MAX)
        args[f] = 0
        assert calc.total_score(*args.values()) == 100 - TOTAL_MAX[f]


@pytest.mark.parametrize("field", FIELDS)
@pytest.mark.parametrize("value", [math.inf, -math.inf])
def test_total_score_infinity_raises(field, value):
    with pytest.raises(ValueError):
        calc.total_score(*_args(**{field: value}))


@pytest.mark.xfail(reason="NaN нь зөвшөөрөгдөх мужид ороогүй тул ValueError хүлээгдэнэ; модуль шалгадаггүй", strict=True)
@pytest.mark.parametrize("field", FIELDS)
def test_total_score_nan_raises(field):
    with pytest.raises(ValueError):
        calc.total_score(*_args(**{field: math.nan}))


@pytest.mark.parametrize("bad", ["5", None])
@pytest.mark.parametrize("field", FIELDS)
def test_total_score_wrong_type_raises(field, bad):
    with pytest.raises((TypeError, ValueError)):
        calc.total_score(*_args(**{field: bad}))


# ============================================================ интеграцийн тест

@pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: total_score нь 100-аас их (100.5) утга буцаасан, letter_grade ValueError (calc.py:62 -> calc.py:24)")
def test_any_accepted_total_score_is_gradeable():
    """total_score хүлээн авсан бүх оролтын үр дүнг letter_grade алдаагүй үнэлэх ёстой."""
    grids = [[0, TOTAL_MAX[f], TOTAL_MAX[f] + 0.5, TOTAL_MAX[f] + 10] for f in FIELDS]
    for args in itertools.product(*grids):
        try:
            total = calc.total_score(*args)
        except ValueError:
            continue
        calc.letter_grade(total)  # ValueError гарвал тест унана


def test_full_pipeline_top_student():
    totals = [calc.total_score(10, 40, 10, 10, 30), calc.total_score(9, 38, 9, 10, 28)]
    g = calc.gpa(totals)
    assert g == pytest.approx(4.0)
    assert calc.scholarship(g, 15, False) == 100
    assert calc.scholarship(g, 15, True) == 0


def test_full_pipeline_mid_student():
    totals = [calc.total_score(8, 30, 7, 8, 22), calc.total_score(10, 40, 10, 10, 30)]  # 75 (C), 100 (A)
    g = calc.gpa(totals)
    assert g == pytest.approx(3.0)
    assert calc.scholarship(g, 12, False) == 50
