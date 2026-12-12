import pytest
from hypothesis import example, given, settings, strategies as st

import calc

# Бүх шинж чанарт: 300 жишээ, хугацааны хязгааргүй (deadline=None)
settings.register_profile("lab13", max_examples=300, deadline=None)
settings.load_profile("lab13")

POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
BANDS = [("A", 90, 100), ("B", 80, 89.99), ("C", 70, 79.99), ("D", 60, 69.99), ("F", 0, 59.99)]
RANGES = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}


def expected_letter(score):
    """Спецификацийн дагуух үнэлгээ (oracle)."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def two_decimals():
    """0.00 – 100.00 хүртэлх 2 оронтой оноо (спецификацийн хүснэгттэй яг нийцнэ)."""
    return st.integers(min_value=0, max_value=10000).map(lambda n: n / 100)


def inside(lo, hi):
    return st.one_of(st.integers(min_value=lo, max_value=hi),
                     st.floats(min_value=lo, max_value=hi, allow_nan=False))


def valid_args():
    """total_score-ын 5 талбар БҮГД өөрийн хүчинтэй мужид."""
    return st.fixed_dictionaries({k: inside(lo, hi) for k, (lo, hi) in RANGES.items()})


def outside(field):
    """Нэг талбарын мужаас ГАДУУРХ утга: доод БА дээд талд, өргөн мужтай."""
    lo, hi = RANGES[field]
    below = st.floats(min_value=lo - 1000, max_value=lo, exclude_max=True, allow_nan=False)
    above = st.floats(min_value=hi, max_value=hi + 1000, exclude_min=True, allow_nan=False)
    return st.one_of(below, above)


gpa_values = st.one_of(st.floats(min_value=0, max_value=4, allow_nan=False),
                       st.sampled_from([0, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4]))
credit_values = st.one_of(st.integers(min_value=0, max_value=40),
                          st.floats(min_value=0, max_value=40, allow_nan=False),
                          st.sampled_from([11.99, 12, 14.99, 15]))


# ---------------------------- letter_grade ----------------------------

# Төрөл: гаралтын олонлог
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# Төрөл: спецификацийн хүснэгт (oracle)
@example(case=("A", 90))
@example(case=("B", 80))
@example(case=("C", 70))
@example(case=("D", 60))
@example(case=("D", 69.99))
@example(case=("F", 59.99))
@given(case=st.sampled_from(BANDS).flatmap(
    lambda b: st.tuples(st.just(b[0]), st.floats(min_value=b[1], max_value=b[2], allow_nan=False))))
def test_letter_grade_matches_spec_bands(case):
    letter, score = case
    assert calc.letter_grade(score) == letter


# Төрөл: алдааны гэрээ
@given(bad=st.one_of(
    st.floats(min_value=-1000, max_value=0, exclude_max=True, allow_nan=False),
    st.floats(min_value=100, max_value=1100, exclude_min=True, allow_nan=False)))
def test_letter_grade_out_of_range_raises(bad):
    with pytest.raises(ValueError):
        calc.letter_grade(bad)


# Төрөл: монотон
@given(a=st.floats(min_value=0, max_value=100, allow_nan=False),
       b=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_is_monotone(a, b):
    low, high = sorted((a, b))
    assert POINTS[calc.letter_grade(low)] <= POINTS[calc.letter_grade(high)]


# ------------------------------- gpa ---------------------------------

# Төрөл: муж / инвариант
@given(scores=st.lists(two_decimals(), min_size=1, max_size=30))
def test_gpa_between_0_and_4(scores):
    assert 0 <= calc.gpa(scores) <= 4


# Төрөл: спецификацийн хүснэгт (oracle)
@given(scores=st.lists(two_decimals(), min_size=1, max_size=30))
def test_gpa_is_mean_of_grade_points(scores):
    expected = sum(POINTS[expected_letter(s)] for s in scores) / len(scores)
    assert calc.gpa(scores) == pytest.approx(expected)


# Төрөл: метаморф
@given(scores=st.lists(two_decimals(), min_size=1, max_size=30))
def test_gpa_ignores_order_and_duplication(scores):
    assert calc.gpa(list(reversed(scores))) == pytest.approx(calc.gpa(scores))
    assert calc.gpa(scores + scores) == pytest.approx(calc.gpa(scores))


# Төрөл: алдааны гэрээ
def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# ---------------------------- scholarship -----------------------------

def expected_scholarship(g, c, violation):
    if violation:
        return 0
    if g >= 3.8 and c >= 15:
        return 100
    if g >= 3.4 and c >= 12:
        return 70
    if g >= 3.0:
        return 50
    return 0


# Төрөл: спецификацийн хүснэгт (oracle)
@settings(max_examples=1000)
@example(g=3.8, c=15, violation=False)
@example(g=3.79, c=15, violation=False)
@example(g=3.8, c=14.99, violation=False)
@example(g=3.4, c=12, violation=False)
@example(g=3.39, c=12, violation=False)
@example(g=3.4, c=11.99, violation=False)
@example(g=3.0, c=0, violation=False)
@example(g=2.99, c=40, violation=False)
@given(g=gpa_values, c=credit_values, violation=st.booleans())
def test_scholarship_matches_spec_table(g, c, violation):
    assert calc.scholarship(g, c, violation) == expected_scholarship(g, c, violation)


# Төрөл: муж / инвариант
@given(g=gpa_values, c=credit_values)
def test_scholarship_violation_is_always_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


# Төрөл: монотон
@given(a=gpa_values, b=gpa_values, c=credit_values)
def test_scholarship_never_drops_when_gpa_rises(a, b, c):
    low, high = sorted((a, b))
    assert calc.scholarship(low, c, False) <= calc.scholarship(high, c, False)


# Төрөл: алдааны гэрээ
@st.composite
def invalid_scholarship_args(draw):
    g, c = draw(gpa_values), draw(credit_values)
    kind = draw(st.sampled_from(["gpa_low", "gpa_high", "credits_negative"]))
    if kind == "gpa_low":
        g = draw(st.floats(min_value=-1000, max_value=0, exclude_max=True, allow_nan=False))
    elif kind == "gpa_high":
        g = draw(st.floats(min_value=4, max_value=1004, exclude_min=True, allow_nan=False))
    else:
        c = draw(st.floats(min_value=-1000, max_value=0, exclude_max=True, allow_nan=False))
    return g, c


@given(case=invalid_scholarship_args())
def test_scholarship_invalid_input_raises(case):
    g, c = case
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# ---------------------------- total_score -----------------------------

# Төрөл: муж / инвариант
@given(args=valid_args())
def test_total_score_stays_within_0_100(args):
    assert 0 <= calc.total_score(**args) <= 100


# Төрөл: спецификацийн хүснэгт (oracle)
@given(args=valid_args())
def test_total_score_is_sum_of_parts(args):
    assert calc.total_score(**args) == pytest.approx(sum(args.values()))


# Төрөл: метаморф
@given(args=valid_args())
def test_total_score_quiz_order_does_not_matter(args):
    swapped = {**args, "quiz1": args["quiz2"], "quiz2": args["quiz1"]}
    assert calc.total_score(**swapped) == pytest.approx(calc.total_score(**args))


# Төрөл: алдааны гэрээ (талбар бүрд: НЭГ талбар мужаас гадуур, бусад нь мужид)
def rejects(field, args, bad):
    with pytest.raises(ValueError):
        calc.total_score(**{**args, field: bad})


@settings(max_examples=1000)
@given(args=valid_args(), bad=outside("att"))
def test_total_score_att_outside_range_raises(args, bad):
    rejects("att", args, bad)


@pytest.mark.xfail(strict=True, reason="Нуугдсан алдаа: total_score нь lab > 40 (жишээ нь 41.0) утгыг ValueError-гүй хүлээн авдаг")
@example(args={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, bad=41.0)
@settings(max_examples=1000)
@given(args=valid_args(), bad=outside("lab"))
def test_total_score_lab_outside_range_raises(args, bad):
    rejects("lab", args, bad)


# Төрөл: алдааны гэрээ — lab-ийн ДООД тал (алдаа зөвхөн дээд талд байгаа тул ногоон хэвээр)
@settings(max_examples=1000)
@given(args=valid_args(),
       bad=st.floats(min_value=-1000, max_value=0, exclude_max=True, allow_nan=False))
def test_total_score_lab_below_range_raises(args, bad):
    rejects("lab", args, bad)


@settings(max_examples=1000)
@given(args=valid_args(), bad=outside("quiz1"))
def test_total_score_quiz1_outside_range_raises(args, bad):
    rejects("quiz1", args, bad)


@settings(max_examples=1000)
@given(args=valid_args(), bad=outside("quiz2"))
def test_total_score_quiz2_outside_range_raises(args, bad):
    rejects("quiz2", args, bad)


@settings(max_examples=1000)
@given(args=valid_args(), bad=outside("exam"))
def test_total_score_exam_outside_range_raises(args, bad):
    rejects("exam", args, bad)
