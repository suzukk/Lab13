import pytest
import calc


# 1. Letter grade - Boundary testing
@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (59, "F"),
    (60, "D"),
    (69, "D"),
    (70, "C"),
    (79, "C"),
    (80, "B"),
    (89, "B"),
    (90, "A"),
    (100, "A"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 2. GPA testing
def test_gpa_average():
    assert calc.gpa([90, 80, 70, 60]) == 2.5


def test_gpa_single():
    assert calc.gpa([95]) == 4.0


def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


# 3. Scholarship testing
@pytest.mark.parametrize("gpa, credits, violation, expected", [
    (3.8, 15, False, 100),
    (3.4, 12, False, 70),
    (3.0, 10, False, 50),
    (2.9, 10, False, 0),
    (4.0, 20, True, 0),
])
def test_scholarship(gpa, credits, violation, expected):
    assert calc.scholarship(gpa, credits, violation) == expected


@pytest.mark.parametrize("gpa, credits", [
    (-1, 10),
    (5, 10),
    (3, -1),
])
def test_scholarship_invalid(gpa, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, False)


# 4. Total score testing
def test_total_score_maximum():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_minimum():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


@pytest.mark.parametrize("att, lab, q1, q2, exam", [
    (-1, 20, 5, 5, 20),
    (11, 20, 5, 5, 20),
    (5, -1, 5, 5, 20),
    (5, 20, -1, 5, 20),
    (5, 20, 5, 11, 20),
    (5, 20, 5, 5, 31),
])
def test_total_score_invalid(att, lab, q1, q2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, q1, q2, exam)


# Hidden bug: lab maximum should be 40, but code accepts 50
@pytest.mark.parametrize("lab", [41, 50])
@pytest.mark.xfail(
    strict=True,
    reason="Hidden bug: lab score above 40 is incorrectly accepted"
)
def test_total_score_lab_above_limit(lab):
    with pytest.raises(ValueError):
        calc.total_score(5, lab, 5, 5, 20)


# AI 1 iteration: additional edge cases

@pytest.mark.parametrize("gpa, credits, expected", [
    (3.8, 14, 70),
    (3.79, 15, 70),
    (3.4, 11, 50),
    (3.39, 12, 50),
    (2.99, 20, 0),
])
def test_scholarship_threshold_edges(gpa, credits, expected):
    assert calc.scholarship(gpa, credits, False) == expected


@pytest.mark.parametrize("att, lab, q1, q2, exam", [
    (10, 40, 0, 0, 0),
    (0, 40, 10, 10, 30),
    (10, 0, 10, 10, 30),
    (10, 40, 10, 10, 0),
])
def test_total_score_component_boundaries(att, lab, q1, q2, exam):
    assert calc.total_score(att, lab, q1, q2, exam) == (
        att + lab + q1 + q2 + exam
    )
