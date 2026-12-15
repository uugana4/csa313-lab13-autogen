# Лаб 13: Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

- Овог нэр: А.Ууганбаяр
- Оюутны код: B242270014
- GitHub: uugana4

## Орчин

```
$ python3 --version
Python 3.14.4
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

`calc.py` (letter_grade, gpa, scholarship, total_score) нь лабын турш өөрчлөгдөөгүй (`git diff Starter HEAD -- calc.py` хоосон). Гурван аргыг ижил код дээр харьцуулна.

## A: Pynguin (хайлтад суурилсан)

```
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

| Хэмжилт | Үр дүн | Файл |
|---------|--------|------|
| Үүссэн тест | 27 (26 passed, 1 xfailed) | `results/pytest-pynguin.txt` |
| Line хамралт | 39/39 = 100.0% | `results/cov-pynguin.json` (covpct.py) |
| Branch хамралт | 30/30 = 100.0% | `results/cov-pynguin.json` (covpct.py) |

Хайлтын үед `Experienced timeout from test-case execution` анхааруулга 9 удаа гарсан (`results/pynguin-run.txt`).

**Үүссэн тестүүдийн ажиглалт** (`tests_pynguin/test_calc.py`):

- `test_26`: `scholarship(gpa_val=4, credits=4, has_violation=2094.52)` нь `== 0`, дараа нь `total_score(att=4, lab=0, quiz1=4, quiz2=4, exam=True)` нь `== 13` (4+0+4+4+1, `True` нь 1 гэж нэмэгдсэн), эцэст нь `scholarship(gpa_val=3.8, credits=13, has_violation=0)` нь `== 70`. Assertion нь кодын ОДООГИЙН гаралтыг тэмдэглэсэн regression assertion бөгөөд спекээс гаргасан хүлээлт биш. Оролтод `has_violation=2094.52` (float) зэрэг хүн бичихгүй утга орсон.
- `test_23`: өмнөх функцийн буцаасан утгуудыг дараагийн дуудалтын аргумент болгон гинжилсэн (`var_0`, `var_27`, `var_32`), `scholarship(gpa_val=3.8, credits=0, has_violation=0)` нь `== 50`. Тестийн нэр нь ч `test_0 ... test_26`, утгагүй.
- `test_4`: `gpa(scores=b"\x1b\xc6...")` (bytes) нь `pytest.raises(ValueError)`. Функцэд type hint байхгүй тул Pynguin төрлийг таамаглаж, `bytes`-ийн элементүүдийг тоо гэж өгч, тэдний нэг нь 100-аас их тул `ValueError` гарсныг тэмдэглэсэн.

Хүний бичсэн тестээс ялгаа: оролтын төрөл утгагүй (`False`, `()`, lambda, `bytes`, `set`), тестийн нэр утгагүй, зорилго нь «спекийн ямар заагийг шалгана» биш «ямар мөр, салааг ажиллуулна». Assertion нь зөвхөн одоогийн зан төлөвийг тогтооно.

**`xfail(strict=True)`-ийн жишээ (`test_24`):** Pynguin энэ тестэд өөрөө `@pytest.mark.xfail(strict=True)` тавьсан. `--runxfail`-ээр ажиллуулахад (`results/pynguin-xfail-test24.txt`) тест `calc.py:46`-д `TypeError: '<' not supported between instances of 'list' and 'int'` гэж унасан: `gpa_val` нь `list` байсан тул `gpa_val < 0` харьцуулалт тоо биш төрөл дээр бүтэлгүйтсэн. Спекийн алдааны гэрээ нь `ValueError` тул `TypeError` нь «хүлээгдэж буй» зан төлөв биш, Pynguin үүнийг тэмдэглэх зорилгоор xfail тавьсан. Энэ нь нуугдсан алдааг олсон гэсэн үг **биш**, зөвхөн төрлийн буруу оролтод код `ValueError`-оос өөр алдаа өгдөг гэдгийг л харуулна.

**Pynguin нуугдсан алдааг олсон уу?** Үгүй. `xfail`-ээс бусад бүх тест ногоон гарсан, `xfail` нь дээрх `TypeError` (оролтын төрлийн асуудал) учраас спекийн алдаа биш. Үүссэн assertion бүрийг спекээр шалгахад (жишээ нь `test_26`-ийн `== 13` ба `== 70`, `test_23`-ийн `== 50`, `test_0`-ийн `letter_grade(False) == "F"`) спекийг зөрчсөн зан төлөвийг «зөв» гэж тогтоосон assertion олдсонгүй. Гэхдээ ямар ч тест `total_score`-ийг амжилттай (`ValueError`-гүй) дуудахдаа `lab`-д 0-ээс өөр утга өгөөгүй, өөрөөр хэлбэл `lab`-ийн заагт ойрхон утга ашиглаагүй. Line ба Branch 100% нь бүх мөр, салаа ядаж нэг удаа ажилласан гэсэн үг боловч гаралтын утга спекэд таарч байгааг батлахгүй: Pynguin-ий assertion нь кодын одоогийн гаралт тул код буруу байсан ч буруу утгыг «зөв» гэж тэмдэглэх эрсдэлтэй.
