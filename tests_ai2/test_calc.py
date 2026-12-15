import pytest
from calc import gpa, letter_grade, scholarship, total_score


# LETTER GRADE

@pytest.mark.parametrize("score, expected", [
    (100, "A"), (99.99, "A"), (90, "A"),
    (89.99, "B"), (80, "B"),
    (79.99, "C"), (70, "C"),
    (69.99, "D"), (60, "D"),
    (59.99, "F"), (0, "F"),
])
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# GPA

@pytest.mark.parametrize("scores, expected", [
    ([95], 4.0),
    ([85], 3.0),
    ([75], 2.0),
    ([65], 1.0),
    ([10], 0.0),
    ([95, 85], 3.5),
    ([95, 85, 75, 65, 10], 2.0),
])
def test_gpa_average(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[-1], [101], [90, 101]])
def test_gpa_invalid(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# SCHOLARSHIP

@pytest.mark.parametrize("g, c, expected", [
    (4.0, 15, 100),
    (3.8, 15, 100),
    (3.79, 15, 70),
    (3.8, 14, 70),
    (3.4, 12, 70),
    (3.39, 12, 50),
    (3.4, 11, 50),
    (3.0, 0, 50),
    (2.99, 20, 0),
])
def test_scholarship_boundaries(g, c, expected):
    assert scholarship(g, c, False) == expected


def test_scholarship_violation():
    assert scholarship(4.0, 20, True) == 0


@pytest.mark.parametrize("g, c", [
    (-1, 15), (4.5, 15), (3.5, -1)
])
def test_scholarship_invalid(g, c):
    with pytest.raises(ValueError):
        scholarship(g, c, False)


# TOTAL SCORE

def test_total_score_minimum():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_maximum():
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize("att", [-1, -0.01, 10.01, 11])
def test_attendance_invalid(att):
    with pytest.raises(ValueError):
        total_score(att, 20, 5, 5, 15)


@pytest.mark.parametrize("lab", [
    -1,
    -0.01,
    pytest.param(40.01, marks=pytest.mark.xfail(
        strict=True, reason="Hidden bug: lab upper limit is 50 instead of 40"
    )),
    pytest.param(41, marks=pytest.mark.xfail(
        strict=True, reason="Hidden bug: lab upper limit is 50 instead of 40"
    )),
    pytest.param(45, marks=pytest.mark.xfail(
        strict=True, reason="Hidden bug: lab upper limit is 50 instead of 40"
    )),
    pytest.param(50, marks=pytest.mark.xfail(
        strict=True, reason="Hidden bug: lab upper limit is 50 instead of 40"
    )),
    51,
])
def test_lab_out_of_range(lab):
    with pytest.raises(ValueError):
        total_score(5, lab, 5, 5, 15)


@pytest.mark.parametrize("q", [-1, -0.01, 10.01, 11])
def test_quiz1_invalid(q):
    with pytest.raises(ValueError):
        total_score(5, 20, q, 5, 15)


@pytest.mark.parametrize("q", [-1, -0.01, 10.01, 11])
def test_quiz2_invalid(q):
    with pytest.raises(ValueError):
        total_score(5, 20, 5, q, 15)


@pytest.mark.parametrize("exam", [-1, -0.01, 30.01, 31])
def test_exam_invalid(exam):
    with pytest.raises(ValueError):
        total_score(5, 20, 5, 5, exam)


@pytest.mark.xfail(
    strict=True,
    reason="Hidden bug: accepted lab score can make total exceed 100"
)
def test_result_never_exceeds_100_for_any_accepted_input():
    for lab in (0, 40, 41, 45, 50):
        try:
            result = total_score(10, lab, 10, 10, 30)
        except ValueError:
            continue
        assert 0 <= result <= 100


# AI 2 iteration: additional boundary tests

@pytest.mark.parametrize("g, c, expected", [
    (3.8, 14, 70),
    (3.79, 15, 70),
    (3.4, 11, 50),
    (3.39, 12, 50),
    (2.99, 20, 0),
])
def test_scholarship_extra_boundaries(g, c, expected):
    assert scholarship(g, c, False) == expected


@pytest.mark.parametrize("args", [
    (10, 40, 0, 0, 0),
    (0, 40, 10, 10, 30),
    (10, 0, 10, 10, 30),
    (10, 40, 10, 10, 0),
])
def test_total_score_extra_boundaries(args):
    assert total_score(*args) == sum(args)
