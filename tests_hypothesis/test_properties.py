"""Лаб 13, Хэсэг B: Hypothesis (шинж чанарт суурилсан) тестүүд.
Хүлээлт нь calc.py-ийн толгойн спецификациас гарна, кодын одоогийн гаралтаас биш."""
import pytest
from hypothesis import example, given, strategies as st

import calc

GRADES = {"A", "B", "C", "D", "F"}
RANK = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

# total_score-ийн спекийн мужууд: ирц 0-10, лаб 0-40, сорил 0-10, шалгалт 0-30
RANGES = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}

valid_scores = st.fixed_dictionaries(
    {name: st.floats(min_value=lo, max_value=hi, allow_nan=False) for name, (lo, hi) in RANGES.items()}
)


# ---- letter_grade ----

# Төрөл: гаралтын олонлог
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADES


# Төрөл: алдааны гэрээ
@given(score=st.one_of(
    st.floats(max_value=-0.001, allow_nan=False),
    st.floats(min_value=100.001, allow_nan=False),
))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# Төрөл: монотон (оноо өсөхөд дүн буурахгүй)
@given(a=st.floats(min_value=0, max_value=100, allow_nan=False),
       b=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_is_monotonic(a, b):
    lo, hi = min(a, b), max(a, b)
    assert RANK[calc.letter_grade(lo)] <= RANK[calc.letter_grade(hi)]


# ---- gpa ----

# Төрөл: муж/инвариант
@given(scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False), min_size=1))
def test_gpa_within_0_and_4(scores):
    assert 0 <= calc.gpa(scores) <= 4


# Төрөл: метаморф (дарааллыг сольсон ч голч ижил)
@given(data=st.data(),
       scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False), min_size=1))
def test_gpa_ignores_order(data, scores):
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))


# Төрөл: алдааны гэрээ
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# ---- scholarship ----

# Төрөл: гаралтын олонлог
@given(gpa=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=0, max_value=40),
       violation=st.booleans())
def test_scholarship_result_in_allowed_set(gpa, credits, violation):
    assert calc.scholarship(gpa, credits, violation) in {0, 50, 70, 100}


# Төрөл: инвариант (зөрчилтэй бол үргэлж 0)
@given(gpa=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=0, max_value=40))
def test_scholarship_violation_is_always_zero(gpa, credits):
    assert calc.scholarship(gpa, credits, True) == 0


# Төрөл: монотон (голч өсөхөд тэтгэлэг буурахгүй)
@given(g1=st.floats(min_value=0, max_value=4, allow_nan=False),
       g2=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=0, max_value=40))
def test_scholarship_monotonic_in_gpa(g1, g2, credits):
    lo, hi = min(g1, g2), max(g1, g2)
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# Төрөл: алдааны гэрээ (голч мужаас гадуур)
@given(gpa=st.one_of(
    st.floats(max_value=-0.001, allow_nan=False),
    st.floats(min_value=4.001, allow_nan=False),
), credits=st.integers(min_value=0, max_value=40), violation=st.booleans())
def test_scholarship_gpa_out_of_range_raises(gpa, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, violation)


# Төрөл: алдааны гэрээ (кредит сөрөг)
@given(gpa=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=-1000, max_value=-1),
       violation=st.booleans())
def test_scholarship_negative_credits_raises(gpa, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, violation)


# ---- total_score ----

# Төрөл: муж/инвариант (мужид оролтоор үргэлж 0-100)
@given(args=valid_scores)
def test_total_score_within_0_and_100(args):
    assert 0 <= calc.total_score(**args) <= 100


# Төрөл: алдааны гэрээ, ТАЛБАР БҮРД: НЭГ талбарыг спекийн мужаас дээд талд нь гаргаж,
# бусдыг мужид нь үүсгэнэ.
@pytest.mark.parametrize("field", [
    "att",
    pytest.param("lab", marks=pytest.mark.xfail(
        strict=True,
        reason="Нуугдсан алдаа: calc.py:62 лабын дээд хязгаар 50 (спек 40), lab=41 ValueError өгөхгүй")),
    "quiz1", "quiz2", "exam",
])
# Hypothesis-ийн хумисан сөрөг жишээг тогтоов (lab=40+1.0=41.0, бусад талбар 0):
@example(base={"att": 0.0, "lab": 0.0, "quiz1": 0.0, "quiz2": 0.0, "exam": 0.0}, delta=1.0)
@given(base=valid_scores, delta=st.floats(min_value=0.001, max_value=20, allow_nan=False))
def test_total_score_field_above_max_raises(field, base, delta):
    lo, hi = RANGES[field]
    args = dict(base)
    args[field] = hi + delta
    with pytest.raises(ValueError):
        calc.total_score(**args)


# Мөн доод талд нь.
@pytest.mark.parametrize("field", list(RANGES))
@given(base=valid_scores, delta=st.floats(min_value=0.001, max_value=20, allow_nan=False))
def test_total_score_field_below_min_raises(field, base, delta):
    lo, hi = RANGES[field]
    args = dict(base)
    args[field] = lo - delta
    with pytest.raises(ValueError):
        calc.total_score(**args)
