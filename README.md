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

## C: AI-аар тест үүсгэлт

Хоёр өөр үйлдвэрийн AI-д **ижил prompt**-оор calc.py-ийн тестийг бичүүлсэн. Prompt, AI-ийн нэр, загвар, огноо, AI юу хийснийг `prompts/ai1.md`, `prompts/ai2.md` файлд бүртгэсэн.

| | AI 1 | AI 2 |
|---|---|---|
| AI | Claude (Anthropic), Claude Desktop апп | ChatGPT (OpenAI), chatgpt.com |
| Загвар | Opus 5.5 (Medium) | GPT-5.6 Luna |
| Calc.py хэрхэн очсон | AI компьютерт хандах эрхтэй, calc.py-г өөрөө уншсан | calc.py-г чат руу paste хийсэн |
| Тестийн хавтас | `tests_ai1/` | `tests_ai2/` |

Prompt: «Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий. Хариуд зөвхөн нэг файлын (test_calc.py) Python код өг, import calc ашигла.»

Тайлбар: AI 1-д prompt-оос өмнө санамсаргүйгээр нэг терминалын команд (`pbcopy ...`) мессежээр явсан. AI 2 «зөвхөн код өг» гэсэн заавраас гадуур код блокийн дараа ажиллуулах команд болон тайлбар нэмсэн. Хоёр AI-ийн өгсөн код өөрчлөгдөөгүйгээр эхлээд тусдаа commit болсон (raw), дараа нь xfail тэмдэглэгээг тусдаа commit-оор хийсэн.

### Анхны ажиллуулалт (iteration-аас өмнө)

| | Тест | Үр дүн (`results/pytest-aiN-before.txt`) | Line % | Branch % |
|---|---|---|---|---|
| AI 1 | 77 | 3 failed, 74 passed | 100.0 | 100.0 |
| AI 2 | 64 | 1 failed, 63 passed | 100.0 | 100.0 |

### Улаан тест бүрийн ангилал

Улаан тест бүрийг спецификацитай (calc.py docstring) тулгасан. Ангилал 1: AI-ийн хүлээлт спекийг зөрчсөн (hallucination), тест засна эсвэл устгана. Ангилал 2: КОД спекийг зөрчсөн (AI алдааг олсон), тестийг устгахгүй, `xfail(strict=True)` тэмдэглэнэ. Энэ ажиллуулалтад ангилал 1 (AI-ийн буруу таамаг) гарсангүй, бүх улаан тест кодын зөрчил байсан. Ангилал, xfail тэмдэглэгээг спекийн дагуу би шийдсэн, commit-уудад Claude Sonnet 5.5 co-author-аар бүртгэгдсэн (тусламж авсан).

**AI 1**

| Тест | Алдааны мөр | Хэн буруу | Хийсэн үйлдэл |
|---|---|---|---|
| test_total_score_field_above_max_raises (lab, 0.01 ба 1, 2 тохиолдол) | `DID NOT RAISE ValueError` | Код: calc.py:62 `lab > 50`, спек 0-40 | xfail(strict=True) |
| test_total_score_result_always_within_0_100 | `total_score(5.0, 50, 10, 10, 30) = 105.0` нь 100-аас их | Код: ижил мөр, спек «үр дүн үргэлж 0-100» | xfail(strict=True) |

Iteration-ын дараах шинэ улаан тестүүд (8 failed, `results/pytest-ai1-after.txt`):

| Тест | Алдааны мөр | Хэн буруу | Хийсэн үйлдэл |
|---|---|---|---|
| test_total_score_lab_above_40_raises (lab 40.01, 45, 49.99, 50; 4 тохиолдол) | `DID NOT RAISE` | Код: calc.py:62 | xfail(strict=True); lab 50.01 нь зөв ValueError өгдөг тул ногоон үлдсэн |
| test_total_score_lab_above_40_with_others_max_raises (lab 40.01, 45, 50; 3 тохиолдол) | `DID NOT RAISE` | Код: calc.py:62 | xfail(strict=True) |
| test_any_accepted_total_score_is_gradeable | `letter_grade(100.5)` нь calc.py:24 дээр ValueError | Код: total_score 100.5 буцаасан (calc.py:62 алдааны үр дагавар) | xfail(strict=True) |

AI 1 өөрөө NaN-ийн 3 тестийг (8 тохиолдол) `xfail(strict=False)` гэж тэмдэглэсэн байсан. Спек NaN-ийг нэр заан хэлээгүй ч «мужаас гадуур бол ValueError» гэсэн ерөнхий дүрмээр үүнийг кодын зөрчил гэж үзэж `strict=True` болгосон. Энэ нь ойлголтын шийдвэр, спек тодорхой биш.

**AI 2**

| Тест | Алдааны мөр | Хэн буруу | Хийсэн үйлдэл |
|---|---|---|---|
| test_total_score_lab_over_40_raises_error (lab 41) | `DID NOT RAISE ValueError` | Код: calc.py:62 | xfail(strict=True) |

Iteration-ын дараах шинэ улаан тестүүд (5 failed, `results/pytest-ai2-after.txt`):

| Тест | Алдааны мөр | Хэн буруу | Хийсэн үйлдэл |
|---|---|---|---|
| test_total_score_decimal_invalid_boundaries (lab 40.001) | `DID NOT RAISE` | Код: calc.py:62 | xfail(strict=True) |
| test_letter_grade_nan | `DID NOT RAISE` | Код: NaN дээр харьцуулалт False, ValueError гарахгүй (AI 1-тэй ижил дүгнэлт) | xfail(strict=True) |
| test_gpa_non_finite_values (оноо нь NaN) | `DID NOT RAISE` | Код (NaN) | xfail(strict=True) |
| test_scholarship_non_finite_gpa (gpa нь NaN) | `DID NOT RAISE` | Код (NaN) | xfail(strict=True) |
| test_total_score_non_finite_inputs (NaN) | `DID NOT RAISE` | Код (NaN) | xfail(strict=True) |

Эцсийн байдал: AI 1 нь 167 passed, 19 xfailed (`results/pytest-ai1-final.txt`). AI 2 нь 147 passed, 6 xfailed (`results/pytest-ai2-final.txt`).

### Coverage-driven iteration

Хоёр AI-д ижил мессеж илгээсэн: coverage ажиллуулсан, Missing багана хоосон, хамрагдаагүй мөр байхгүй гэж хэлээд, шалгаагүй байж болох нэмэлт тохиолдлуудыг (зааг, хослол, төрөл, алдааны зам) бодож `test_calc_extra.py` нэг файлаар өгөхийг хүссэн. Хоёр AI-ийн хамралт iteration-аас өмнө аль хэдийн 100% байсан тул «Missing мөр» өгөх боломжгүй байсан, иймээс энэ iteration хамралтыг биш, тестийн оролтын орон зайг өргөтгөсөн.

| | Line % өмнө | Line % дараа | Branch % өмнө | Branch % дараа | Нийт тест (эцсийн) |
|---|---|---|---|---|---|
| AI 1 | 100.0 | 100.0 | 100.0 | 100.0 | 186 (167 passed, 19 xfailed) |
| AI 2 | 100.0 | 100.0 | 100.0 | 100.0 | 153 (147 passed, 6 xfailed) |

Эх: `results/cov-ai1-before.json`, `results/cov-ai1-after.json`, `results/cov-ai2-before.json`, `results/cov-ai2-after.json` (covpct.py-аар). Хамралт нэмэгдээгүй, гэхдээ шинэ тестүүд нуугдсан алдааны шинэ илрэлүүдийг (lab 40.001 ба 40.01 хүртэл 50, 100.5 гэсэн нийлбэр) олсон.

### Нуугдсан алдааг AI олсон уу?

Тийм, хоёр AI хоёулаа олсон. AI 1 анхны ажиллуулалтаар (lab 0.01 ба 1 давсан тест болон нийлбэр 105 гарсан тест), AI 2 `total_score(10, 41, 10, 10, 30)`-д зориулсан тестээр олсон. AI 2-ийн ерөнхий «буруу оролт» тест зөвхөн lab 51-ийг шалгадаг тул 41-50 завсарт алдааг мэдэхгүй өнгөрсөн; алдааг тусгайлан бичсэн нэг тест илрүүлсэн.

Үүнийг зөвхөн спецификаци өгсөн учраас олох боломжтой болсон. docstring нь «lab 0-40» гэдгийг хэлж өгсөн тул AI хүлээгдэж буй утгыг (41 бол ValueError) кодоос биш спекээс гаргасан, ө.х. спек нь oracle болсон. Кодоос л унших AI код `> 50` гэж хэлж байгааг «зөв» гэж хүлээн зөвшөөрөх байсан, яг Pynguin шиг: код юу хийж байгааг тэр чигээр нь баталгаа болгодог.

## Харьцуулалт

Эцсийн (iteration-ын дараах) тоонууд. Line % ба Branch % нь `results/` дахь JSON-оос covpct.py-аар гаргасан.

| Арга | Тест | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|---|
| Pynguin | 27 (26 passed, 1 xfailed) | 100.0 | 100.0 | Үгүй |
| Hypothesis | 22 (21 passed, 1 xfailed) | 100.0 | 100.0 | Тийм (lab=41) |
| AI 1 (Claude Opus 5.5) | 186 (167 passed, 19 xfailed) | 100.0 | 100.0 | Тийм |
| AI 2 (ChatGPT GPT-5.6 Luna) | 153 (147 passed, 6 xfailed) | 100.0 | 100.0 | Тийм |

Эх файлууд: `results/cov-pynguin.json`, `results/cov-hypothesis.json`, `results/cov-ai1-after.json`, `results/cov-ai2-after.json`.

## Дүгнэлт

Pynguin спек шаарддаггүй, 27 тестээр хурдан 100%/100% хамралт авч, кодын одоогийн зан төлвийг regression тест болгон тогтоодог ч түүнд oracle байхгүй тул энэ хамралттай байхад ч нуугдсан алдааг олсонгүй. Hypothesis спекээс гаргасан шинж чанарыг (property) шалгадаг тул нуугдсан алдааг олж, shrinking-ээр хамгийн богино эсрэг жишээг (lab=41) өгсөн, гэхдээ property-г хүн бичих ёстой. AI-ууд docstring-ийн спекийг уншиж олон зааг, алдааны замыг хурдан бичсэн бөгөөд хоёулаа алдааг олсон. Гэхдээ AI-ийн тест бүрийн хүлээлтийг спекээр шалгах шаардлагатай, учир нь NaN шиг спек тодорхой хэлээгүй тохиолдолд ангиллыг хүн шийдэх хэрэгтэй болсон. Энэ ажиллуулалтад AI-ийн буруу таамаг (hallucination) гарсангүй, гэхдээ нэг жижиг модуль дээрх энэ үр дүнг ерөнхийд нь хэрэгжүүлж болохгүй. Өндөр хамралт нь алдаа олсон гэсэн үг биш: дөрвөн аргын хамралт бүгд 100%/100% байсан ч Pynguin алдааг алдсан. Лаб 9-ийн хамралт нь мөр, салаа ажилласан эсэхийг хэмждэг, харин үр дүн зөв эсэхийг oracle шийддэг. Лаб 11-ийн mutation testing яг энэ зөрүүг хэмждэг: заагийн утгыг өөрчилсөн mutant-ыг зөвхөн яг заагийн оролт (энд lab=41) л устгадаг. Тиймээс тестийн хүчийг хамралтаар биш, спектэй тулгасан oracle болон mutation score-оор хэмжих нь зөв. Спекгүй хуучин код дээр Pynguin-ийг regression суурь болгож, инвариант тодорхой функц дээр Hypothesis-ийг, спекийн docstring-тэй бизнес логик дээр AI-ийг хурдан эхлэхэд ашиглаж болох ч AI-ийн улаан тест бүрийг спекээр ангилах ёстой. Хамгийн найдвартай нь тэдгээрийг хослуулж, mutation testing-ээр шалгах явдал юм.
