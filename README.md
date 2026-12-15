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

## B: Hypothesis (шинж чанарт суурилсан)

`tests_hypothesis/test_properties.py`: 14 тест функц, `total_score`-ийн хоёр нь 5 талбараар parametrize хийгдэх тул pytest нийт **22 тест** ажиллуулсан.

| Шинж чанар (тест) | Төрөл | Үр дүн |
|-------------------|-------|--------|
| `test_letter_grade_in_valid_set` | гаралтын олонлог | ногоон |
| `test_letter_grade_out_of_range_raises` | алдааны гэрээ | ногоон |
| `test_letter_grade_is_monotonic` | монотон | ногоон |
| `test_gpa_within_0_and_4` | муж/инвариант | ногоон |
| `test_gpa_ignores_order` | метаморф | ногоон |
| `test_gpa_empty_raises` | алдааны гэрээ | ногоон |
| `test_scholarship_result_in_allowed_set` | гаралтын олонлог | ногоон |
| `test_scholarship_violation_is_always_zero` | инвариант | ногоон |
| `test_scholarship_monotonic_in_gpa` | монотон | ногоон |
| `test_scholarship_gpa_out_of_range_raises` | алдааны гэрээ | ногоон |
| `test_scholarship_negative_credits_raises` | алдааны гэрээ | ногоон |
| `test_total_score_within_0_and_100` (мужид оролт) | муж/инвариант | ногоон |
| `test_total_score_field_above_max_raises[att, quiz1, quiz2, exam]` | алдааны гэрээ, талбар бүр | ногоон |
| `test_total_score_field_above_max_raises[lab]` | алдааны гэрээ, талбар бүр | **УЛААН** |
| `test_total_score_field_below_min_raises[5 талбар]` | алдааны гэрээ, талбар бүр | ногоон |

Төрөл: гаралтын олонлог, алдааны гэрээ, монотон, муж/инвариант, метаморф (5 өөр төрөл). `total_score`-ийн алдааны гэрээг талбар бүрт, дээд ба доод талд тусад нь шалгасан: нэг талбарыг спекийн мужаас гаргаж, бусдыг мужид нь үүсгэсэн.

`pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt`: **1 failed, 21 passed**. Унасан тест `test_total_score_field_above_max_raises[lab]`, Hypothesis-ийн хумисан сөрөг жишээ (`results/hypothesis-bug.txt`):

```
Failed: DID NOT RAISE <class 'ValueError'>
Failing test case: test_total_score_field_above_max_raises(
    field='lab',
    base={'att': 0.0, 'lab': 0.0, 'quiz1': 0.0, 'quiz2': 0.0, 'exam': 0.0},  # or any other generated value
    delta=1.0,
)
```

**Сөрөг жишээг спецификацитай тулгах:** `lab = 40 + 1.0 = 41.0`, бусад талбар 0. Спек: «лаб 0-40, гадуур бол ValueError». Харин `total_score` `ValueError` өгөөгүй, 41.0-г хүлээн авсан. Кодын `calc.py:62`-д `if lab < 0 or lab > 50:` гэж байгаа тул лабын дээд хязгаар 40 биш **50** болсон (алдааны мессеж нь «Лаб 0-40 хооронд» гэж 40-ийг хэлдэг ч нөхцөл нь 50). Үр дагавар: бүх талбар дээд мужид байхад нийлбэр 10+50+10+10+30 = 110 болж, «буцаах утга ҮРГЭЛЖ 0-100» гэсэн спекийг ч зөрчинө. Энэ нь нуугдсан алдаа мөн.

**Яагаад бусад шинж чанар алдааг олоогүй вэ:** `test_total_score_within_0_and_100` нь оролтыг спекийн мужид (лаб ≤ 40) үүсгэдэг тул нийлбэр 100-аас хэтрэхгүй, алдаа нуугдсан хэвээр. Алдаа зөвхөн «лабыг мужаас бага зэрэг хэтрүүлэхэд ValueError гарах ёстой» гэсэн алдааны гэрээг талбар бүрээр шалгахад л илэрсэн. Шинж ногоон байгаа нь алдаагүйн баталгаа биш.

## B2: Сөрөг жишээг тогтоох (`@example` + `xfail(strict=True)`)

Олдсон жишээ зөвхөн `.hypothesis/` (gitignore-д) хавтсанд хадгалагддаг тул багшийн clone дээр санамсаргүй үүсгэлт түүнийг дахин олохгүй байж болно. Иймд `test_total_score_field_above_max_raises` тестэд:

- `@example(base={"att": 0.0, "lab": 0.0, "quiz1": 0.0, "quiz2": 0.0, "exam": 0.0}, delta=1.0)`: хумисан сөрөг жишээг үргэлж ажиллуулна (`field` нь pytest-ийн parametrize тул `lab` дээр үүнийг `lab=41.0` болгоно, бусад талбарт хэвийн `ValueError` өгнө);
- `pytest.param("lab", marks=pytest.mark.xfail(strict=True, reason=...))`: зөвхөн `lab` параметрт `xfail(strict=True)` тавьсан. `strict=True` нь алдаа засагдвал (`XPASS`) тестийг улаан болгоно.

`calc.py` өөрчлөгдөөгүй. Нотолгоо (`results/total-score-overflow.txt`): `total_score(0,41,0,0,0)` нь `41`-г буцаасан (ValueError биш), `total_score(10,50,10,10,30)` нь `110` буцаасан, өөрөөр хэлбэл «буцаах утга ҮРГЭЛЖ 0-100» гэсэн спек ч зөрчигдсөн.

`pytest tests_hypothesis --cov=calc --cov-branch ...` (`results/pytest-hypothesis.txt`): **21 passed, 1 xfailed**. `python covpct.py results/cov-hypothesis.json`: **Line 39/39 = 100.0%, Branch 30/30 = 100.0%**.

Анхаарах: Hypothesis ба Pynguin хоёулаа Line 100% / Branch 100% хамралттай боловч алдааг зөвхөн Hypothesis олсон. Хамралт ижил байсан ч алдаа олдох эсэх нь тестийн assertion-ы чанараас (спекээс гаргасан алдааны гэрээ vs кодын одоогийн гаралт) хамаарна.
