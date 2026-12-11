#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_18 = calc_.letter_grade(score=35.29)
    assert var_18 == "F"


def test_1():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)


def test_2():
    var_0 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=False)
    assert var_0 == 50


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"E\xa5h\xf2h>\x0e0/\xe8\xbcj\xd9")


def test_4():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_35 = calc_.total_score(
        att=var_31, lab=var_31, quiz1=var_31, quiz2=var_31, exam=var_31
    )
    assert var_35 == pytest.approx(10.0, abs=0.01, rel=0.01)
    var_37 = calc_.scholarship(
        gpa_val=var_31, credits=var_31, has_violation=complex(-54.0, -1949.9)
    )
    assert var_37 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_35, credits=[-1, 658], has_violation=var_37)


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1337.09)


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_7():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-1433, has_violation=(True,))


def test_8():
    var_18 = calc_.letter_grade(score=60)
    assert var_18 == "D"


@pytest.mark.xfail(strict=True)
def test_9():
    var_8 = calc_.letter_grade(score=99)
    assert var_8 == "A"
    calc_.letter_grade(score=var_8)


def test_10():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_35 = calc_.total_score(
        att=var_31, lab=var_31, quiz1=var_31, quiz2=var_31, exam=var_31
    )
    assert var_35 == pytest.approx(10.0, abs=0.01, rel=0.01)


def test_11():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_35 = calc_.total_score(
        att=var_31, lab=var_31, quiz1=var_31, quiz2=var_31, exam=var_31
    )
    assert var_35 == pytest.approx(10.0, abs=0.01, rel=0.01)
    var_37 = calc_.scholarship(
        gpa_val=var_31, credits=var_31, has_violation=complex(-54.0, -1949.9)
    )
    assert var_37 == 0


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-69, credits="D.A", has_violation=list)


def test_13():
    var_0 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=False)
    assert var_0 == 50
    var_35 = lambda *args, **kwargs: -1507
    var_38 = calc_.letter_grade(score=False)
    assert var_38 == "F"
    var_40 = calc_.letter_grade(score=var_0)
    assert var_40 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(att=1446, lab=var_35, quiz1=bool, quiz2=var_0, exam=str)


def test_14():
    var_35 = lambda *args, **kwargs: -1507
    with pytest.raises(ValueError):
        calc_.total_score(att=-545, lab=var_35, quiz1=(), quiz2=var_35, exam={})


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"H\x03V[\xa1\x82I\xb1\xe0\xccy&;")


def test_16():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_36 = calc_.scholarship(gpa_val=var_31, credits=var_31, has_violation=set())
    assert var_36 == 0


def test_17():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_31,
            lab=var_31,
            quiz1=-1125.04,
            quiz2=calc_.letter_grade,
            exam=b"\xda\t\xd3\x1a\x86\xb0\x13\x02X\xcbI\xee\xc0g}\x1e\x8c\xef\x7f",
        )


def test_18():
    var_31 = calc_.gpa(scores=b"\x1e")
    assert var_31 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_31, lab=var_31, quiz1=var_31, quiz2=var_31, exam=60)


def test_19():
    var_31 = calc_.gpa(scores=[3.0])
    assert var_31 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_31,
            lab=-892.74,
            quiz1=var_31,
            quiz2={-267, 628.0, 296.44},
            exam=complex(-565.250417, 1568.9),
        )


def test_20():
    var_0 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=False)
    assert var_0 == 50
    var_43 = set()
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=1, quiz1=False, quiz2=var_0, exam=var_43)


def test_21():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_42 = str
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_31,
            lab=1561,
            quiz1=b"\x9d\xa3\x04\xbd\x88\xa9\xa1",
            quiz2=(),
            exam=var_42,
        )


def test_22():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_36 = calc_.scholarship(gpa_val=var_31, credits=var_31, has_violation=set())
    assert var_36 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_31, quiz1=var_36, quiz2=var_36, exam=-96)


def test_23():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_31, lab=var_31, quiz1=var_31, quiz2=-478, exam=bool)


def test_24():
    var_31 = calc_.gpa(scores=b"G")
    assert var_31 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_35 = calc_.total_score(
        att=var_31, lab=var_31, quiz1=var_31, quiz2=var_31, exam=var_31
    )
    assert var_35 == pytest.approx(10.0, abs=0.01, rel=0.01)
    var_43 = complex
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_31, lab=False, quiz1=1554.71, quiz2=var_43, exam=var_43
        )


def test_25():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=3.4, has_violation=False)
    assert var_0 == 50
