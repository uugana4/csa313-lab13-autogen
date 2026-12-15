#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.letter_grade(score=False)
    assert var_0 == "F"


def test_1():
    var_51 = calc_.gpa(scores=[False])
    assert var_51 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_2():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    var_27 = calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=3, exam=var_0)
    assert var_27 == 3


def test_3():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x1b\xc6\xac\xf4\xda\xdbQz")


def test_5():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    var_27 = calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=3, exam=var_0)
    assert var_27 == 3
    var_29 = lambda *args, **kwargs: []
    var_33 = calc_.scholarship(gpa_val=var_27, credits=2, has_violation=())
    assert var_33 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_33, lab=var_29, quiz1=var_29, quiz2={-3339.94, False}, exam=var_29
        )


def test_6():
    var_0 = calc_.letter_grade(score=80)
    assert var_0 == "B"


def test_7():
    var_0 = calc_.letter_grade(score=4)
    assert var_0 == "F"
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_8():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-2339.48)


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1453.53, credits=-3023.21, has_violation=1457)


def test_10():
    var_51 = bool
    var_52 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=2068.61, credits=var_51, has_violation=var_52)


def test_11():
    var_0 = calc_.scholarship(
        gpa_val=True,
        credits=100,
        has_violation={"Оноо 0-100 хооронд байх ёстой: ": 2440},
    )
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-3422)


def test_12():
    var_0 = lambda *args, **kwargs: 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1411.41,
            lab=var_0,
            quiz1=lambda *args, **kwargs: 2121,
            quiz2="D,Шалгалт 0-30 хооронд",
            exam=var_0,
        )


def test_13():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=-104, exam=True)


def test_14():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.4,
            lab=-471,
            quiz1=[],
            quiz2="cNhE*_#.\x0c``?2^1uk",
            exam=["s8\\=lk", 1, True],
        )


def test_15():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=False, credits=-3945.83, has_violation=complex(-1149.0, -1593.09)
        )


def test_16():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=2094.16, exam=2103)


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"_9\xbc?\x08^d")


def test_18():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b">F\xe9(\xaez\x19\x0c\x1d\x141\x0f\x90\x836")


def test_19():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=0, quiz1=583.08, quiz2=var_0, exam=var_0)


def test_20():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=3,
            quiz1=-12.54,
            quiz2=b'\x1c\xf2\xe9W(\xf5\xa3X"\x88J+N<\xdf)W\xeb',
            exam="#eit:",
        )


def test_21():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=1676.49, quiz1={}, quiz2={-156}, exam=var_0)


def test_22():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    var_27 = calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=3, exam=var_0)
    assert var_27 == 3
    var_33 = calc_.scholarship(gpa_val=var_27, credits=2, has_violation=())
    assert var_33 == 50


def test_23():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    var_27 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_27 == 0
    var_32 = calc_.total_score(
        att=var_0, lab=var_27, quiz1=var_27, quiz2=var_0, exam=var_27
    )
    var_36 = calc_.scholarship(gpa_val=3.8, credits=var_32, has_violation=var_27)
    assert var_36 == 50


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    var_27 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_27 == 0
    var_32 = 1017
    var_36 = calc_.scholarship(gpa_val=3.8, credits=var_32, has_violation=var_27)
    assert var_36 == 100
    var_39 = hash
    calc_.scholarship(
        gpa_val=[
            5154.04,
            'B-\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n-Сорил 0-10 хооронд-B',
        ],
        credits=var_39,
        has_violation=var_0,
    )


def test_25():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=1192.78)


def test_26():
    var_0 = 4
    var_209 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=2094.52)
    assert var_209 == 0
    var_210 = calc_.total_score(
        att=var_0, lab=var_209, quiz1=var_0, quiz2=var_0, exam=True
    )
    assert var_210 == 13
    var_211 = calc_.scholarship(gpa_val=3.8, credits=var_210, has_violation=var_209)
    assert var_211 == 70
