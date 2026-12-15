# F.CSA313 – Lab 13: Автомат тест үүсгэлт

- **Оюутны нэр:** С.Тэргэл
- **Оюутны код:** B232270011
- **Хичээл:** F.CSA313 – Software Quality Assurance
- **Сэдэв:** Pynguin, Hypothesis болон AI ашигласан автомат тест үүсгэлт

## 1. Зорилго

Энэхүү лабораторийн ажлын зорилго нь нэг ижил `calc.py` модуль дээр гурван арга — Pynguin (хайлтад суурилсан үүсгэлт), Hypothesis (шинж чанарт суурилсан тест) болон LLM (хоёр AI) ашиглан автоматаар тест үүсгэж, кодын хамралт (coverage) болон модульд зориудаар суулгасан алдааг илрүүлэх чадварыг харьцуулах юм.

## 2. Орчин

Лабораторийг Arch Linux дээр Python virtual environment (`venv`) ашиглан гүйцэтгэсэн. Хувилбарыг `python3 --version` болон `pip freeze` командаар шалгасан.

~~~text
[heloise@arch Lab13]$ python3 --version
Python 3.14.8
[heloise@arch Lab13]$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
~~~

## 3. Хэсэг A — Pynguin: хайлтад суурилсан үүсгэлт

Pynguin нь `calc.py`-г бодитоор ажиллуулж, кодын хамралтыг нэмэгдүүлэх чиглэлд санамсаргүй хайлт хийн pytest тест үүсгэдэг. Ажиллуулсан командууд:

~~~bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc \
        --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
~~~

Pynguin `tests_pynguin/test_calc.py` файлд 26 тест үүсгэсэн. Хайлт санамсаргүй тул ажиллуулалт бүрт тест болон хамралт өөр гардаг; доорх тоонууд нь `results/` хавтсан дахь файлуудтай яг таарна. `results/pynguin-run.txt` нь Pynguin-ий анхдагч бага дуугаралттай log түвшний улмаас зөвхөн тест гүйцэтгэх үеийн хугацаа хэтрэлтийн (timeout) WARNING мөрүүдийг агуулна.

### 3.1 Үр дүн

`results/pytest-pynguin.txt` болон `covpct.py`-ийн гаралт:

~~~text
collected 26 items
Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      2     30      2    94%   51, 53
-----------------------------------------------------
TOTAL        39      2     30      2    94%
======================== 25 passed, 1 xfailed in 0.90s =========================
results/cov-pynguin.json: Line 37/39 = 94.9%  Branch 28/30 = 93.3%
~~~

| Үзүүлэлт | Утга |
|---|---|
| Үүссэн тест | 26 |
| Амжилттай (passed) | 25 |
| xfailed | 1 |
| Line coverage | 37/39 = 94.9% |
| Branch coverage | 28/30 = 93.3% |
| Хамрагдаагүй мөр | 51, 53 |

### 3.2 Үүссэн тестүүдийн ажиглалт

Үүссэн `test_calc.py` файлыг бүрэн уншиж, тестүүдийг спецификацитай (`calc.py`-ийн толгойн тайлбар) харьцуулан дараах ажиглалтыг хийсэн. Доор дурдсан мөрийн дугаарууд нь `tests_pynguin/test_calc.py` файлын мөрүүд.

**Assertion-ууд юуг шалгаж байна вэ?** Pynguin-ий assertion бүр нь `calc.py` тухайн оролтоор ажиллахад одоо буцааж буй утгыг л тэмдэглэдэг (regression маягийн) бөгөөд спецификацаас гардаггүй. Иймээс эдгээр тест одоогийн кодод заавал амжилттай болох ба хожим кодыг өөрчлөхөд өөрчлөлтийг барьж чадах боловч одоогийн зан төлөв зөв эсэхийг хэлж чадахгүй. Жишээ нь:

- `test_4` (30–42-р мөр): `gpa(scores=b"G")` нь `2.0` буцаасныг assert хийсэн (`b"G"` нь `71` гэсэн ганц тоо болж, `71` нь "C" буюу 2 оноо). Дараа нь тэр `2.0`-г `total_score`-ын таван аргумент бүрд дамжуулж үр дүнг `10.0` гэж assert хийсэн.
- `test_25` (214–216-р мөр): `scholarship(gpa_val=3.8, credits=3.4, has_violation=False) == 50`. Энэ утга спецификацитай нийцэж байгаа (credits нь 12, 15-аас бага тул 100, 70 түвшин биш, харин `gpa >= 3.0` тул 50) боловч Pynguin үүнийг спецификацаас биш кодын буцаасан утгаас авсан.
- `test_8` (60–62-р мөр): `letter_grade(score=60) == "D"` — заагийн утгыг шалгасан цорын ганц тест.

**Хүний бичсэн тестээс юугаараа ялгаатай вэ?**

- `calc.py`-д type hint байхгүй тул Pynguin аргументад санамсаргүй төрлийн утга өгдөг: `gpa(scores=b"G")` (bytes), `has_violation=complex(-54.0, -1949.9)`, lambda функц, `bool` ба `str` класс. Хүн бодит оноо, оноонуудын жагсаалт ашигладаг.
- Тестийн нэр утгагүй (`test_0` – `test_25`), нэг ижил `gpa(b"G") == 2.0` бэлтгэл 10 тестэд давтагдсан.
- Хүн заагийн утгуудыг (59.99/60, 69.99/70, 89.99/90 гэх мэт) системтэй шалгадаг бол Pynguin зөвхөн `60`-г шалгасан. `gpa`-ийн амжилттай дуудлага бүрд зөвхөн ганц оноо өгсөн, `total_score`-ын амжилттай дуудлага ганц (бүх талбар `2.0` → `10.0`; `test_4`, `test_10`, `test_11`, `test_24`). 100 эсвэл 70 тэтгэлгийг assert хийсэн тест байхгүй.
- Хүчингүй оролтын тестүүд мужаас маш хол утга ашигласан: хамгийн ойр нь `exam=60` (дээд хязгаар 30) ба `quiz2=50` (дээд хязгаар 10), бусад нь бүр хол (жишээ нь `att=1446`, `lab=1561`, `quiz1=-1125.04`). Мөн ихэнх дуудлагад хэд хэдэн буруу аргумент зэрэг өгсөн (жишээ нь `test_14`: `att=-545`, lambda, tuple, dict). Иймээс `ValueError` нь аль нэг шалгалт ажилласныг л харуулах бөгөөд талбар бүрийн хязгаар яг зөв эсэхийг батлахгүй.

### 3.3 xfail(strict=True) тавигдсан тест

Pynguin `test_9` тестэд `@pytest.mark.xfail(strict=True)` тавьсан:

~~~python
@pytest.mark.xfail(strict=True)
def test_9():
    var_8 = calc_.letter_grade(score=99)
    assert var_8 == "A"
    calc_.letter_grade(score=var_8)
~~~

`letter_grade(99)` зөв "A" буцаасны дараа Pynguin энэ тэмдэгт мөрийг `score` болгон дахин дамжуулсан тул `letter_grade("A")` нь `TypeError` (тэмдэгт мөрийг тоотой харьцуулах боломжгүй) үүсгэнэ. Pynguin нь функцийн зориудаар үүсгэдэг exception-ийг (энд `ValueError`) `pytest.raises(...)` болгон бичдэг бол бусад, хүлээгдээгүй exception гарсан тестийг бүхэлд нь `xfail(strict=True)` гэж тэмдэглэдэг. `strict=True` нь тест хожим амжилттай болбол (XPASS) pytest үүнийг алдаа гэж мэдэгдэх гэсэн үг. Энэ нь алдаа олсон гэсэн үг биш: спецификаци тэмдэгт мөр оролтыг тодорхойлоогүй бөгөөд `"A"` нь зөвхөн Pynguin өмнөх дуудлагын буцаасан утгыг дахин ашигласнаас үүссэн.

### 3.4 Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** Pynguin-ий assertion-ууд кодын одоогийн зан төлөвийг тэмдэглэдэг тул код "буруу" гэж хэлж чадахгүй. Бүх тестийг спецификацитай тулгаж үзэхэд спецификацийг зөрчсөн зан төлөвийг "зөв" гэж assert хийсэн тест олдсонгүй: жишээ нь `letter_grade(60) == "D"`, `gpa(b"G") == 2.0` (71 нь "C"), `scholarship(3.8, 3.4, False) == 50`, `total_score(2.0, 2.0, 2.0, 2.0, 2.0) == 10.0` бүгд спецификацитай нийцнэ. Иймээс README-д иш татах алдаатай assertion байхгүй. Харин хүчингүй оролтыг шалгасан тестүүд мужаас хол утга ашигласан тул заагийн ойролцоох утгуудыг огт шалгаагүй.

**Хамралт өндөр гарсан нь юу гэсэн үг вэ?** Line 94.9%, Branch 93.3% хамралт нь кодын ихэнх хэсэг тестийн үед ажилласан гэсэн үг боловч үр дүн нь спецификацитай тулгагдсан гэсэн баталгаа биш. Pynguin хамралтыг нэмэгдүүлэхээр хайж, гарсан утгыг assertion болгон хадгалдаг тул буруу босготой нөхцөл бүрэн хамрагдсан байсан ч алдаа тестэд илрэхгүй өнгөрч болно. Иймээс хамралт нь тестийн чанарын шууд хэмжүүр биш, зөвхөн тестээр хүрээгүй кодыг заадаг үзүүлэлт юм.

## 4. Хэсэг B — Hypothesis: шинж чанарт суурилсан тест

Hypothesis нь оролтын утгыг автоматаар олноор үүсгэж, «бүх хүчинтэй оролтод ийм шинж үнэн байх ёстой» гэсэн шинж чанарыг шалгадаг. Шинж чанар унавал хамгийн жижиг сөрөг жишээ болтол хумьж (shrinking) харуулдаг. Шинж чанаруудыг спецификацаас (`calc.py`-ийн толгойн тайлбар) гаргаж `tests_hypothesis/test_properties.py` файлд бичсэн.

### 4.1 Шинж чанарууд

Нийт 21 шинж чанарыг 6 өөр төрлөөр бичсэн (доорх хүснэгтийг тестийн файлаас автоматаар гаргасан). `total_score`-ын оролтыг спецификацийн мужаас өргөн авч үүсгэсэн: талбар бүрд НЭГ талбарыг мужаас гадуур (доод болон дээд талд, хязгаараас 1000 хүртэл), бусад дөрвийг нь өөрийн хүчинтэй мужид үүсгэн `ValueError` өгөх ёстой гэсэн алдааны гэрээг шалгасан. `letter_grade` ба `scholarship`-ийн заагийн утгуудыг (90, 80, 70, 60, 59.99, 3.8/15, 3.4/12 гэх мэт) `@example`-ээр тогтмол шалгасан.

| Функц | Шинж чанар | Төрөл |
|---|---|---|
| `letter_grade` | `test_letter_grade_in_valid_set` | гаралтын олонлог |
| `letter_grade` | `test_letter_grade_matches_spec_bands` | спецификацийн хүснэгт (oracle) |
| `letter_grade` | `test_letter_grade_out_of_range_raises` | алдааны гэрээ |
| `letter_grade` | `test_letter_grade_is_monotone` | монотон |
| `gpa` | `test_gpa_between_0_and_4` | муж / инвариант |
| `gpa` | `test_gpa_is_mean_of_grade_points` | спецификацийн хүснэгт (oracle) |
| `gpa` | `test_gpa_ignores_order_and_duplication` | метаморф |
| `gpa` | `test_gpa_empty_list_raises` | алдааны гэрээ |
| `scholarship` | `test_scholarship_matches_spec_table` | спецификацийн хүснэгт (oracle) |
| `scholarship` | `test_scholarship_violation_is_always_zero` | муж / инвариант |
| `scholarship` | `test_scholarship_never_drops_when_gpa_rises` | монотон |
| `scholarship` | `test_scholarship_invalid_input_raises` | алдааны гэрээ |
| `total_score` | `test_total_score_stays_within_0_100` | муж / инвариант |
| `total_score` | `test_total_score_is_sum_of_parts` | спецификацийн хүснэгт (oracle) |
| `total_score` | `test_total_score_quiz_order_does_not_matter` | метаморф |
| `total_score` | `test_total_score_att_outside_range_raises` | алдааны гэрээ |
| `total_score` | `test_total_score_lab_outside_range_raises` | алдааны гэрээ |
| `total_score` | `test_total_score_lab_below_range_raises` | алдааны гэрээ |
| `total_score` | `test_total_score_quiz1_outside_range_raises` | алдааны гэрээ |
| `total_score` | `test_total_score_quiz2_outside_range_raises` | алдааны гэрээ |
| `total_score` | `test_total_score_exam_outside_range_raises` | алдааны гэрээ |

### 4.2 Анхны ажиллуулалт: Hypothesis нуугдсан алдааг олсон

~~~bash
pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt
~~~

`results/hypothesis-bug.txt`-ийн гол хэсэг:

~~~text
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_lab_outside_range_raises(
E           args={'att': 0,
E               'lab': 0,
E               'quiz1': 0,
E               'quiz2': 0,
E               'exam': 0},  # or any other generated value
E           bad=41.0,
E       )
FAILED tests_hypothesis/test_properties.py::test_total_score_lab_outside_range_raises
========================= 1 failed, 19 passed in 9.71s =========================
~~~

**Хариулт: тийм, Hypothesis нуугдсан алдааг олсон.** Спецификацийн дагуу `total_score`-ын `lab` талбар 0–40 мужид байх ёстой бөгөөд мужаас гадуур утгад `ValueError` гарах ёстой. Hypothesis `test_total_score_lab_outside_range_raises` шинж чанарыг унагаж, сөрөг жишээг `lab=41.0`, бусад дөрвөн талбар `0` хүртэл хумьсан. `args` дахь `# or any other generated value` тайлбар нь бусад талбарын утга алдаанд нөлөөгүйг заана. Сөрөг жишээг гараар давтан шалгасан:

~~~text
$ python3 -c "import calc; print(calc.total_score(att=0, lab=41.0, quiz1=0, quiz2=0, exam=0))"
41.0
~~~

41.0 нь 40-өөс их тул `ValueError` гарах ёстой байтал функц алдаа өгөлгүй 41.0 буцаасан. Иймд `lab`-ийн дээд хязгаарын шалгалт спецификацаас сул байна: энэ бол нуугдсан алдаа. Хумилт нь хамгийн энгийн хэлбэрийг л өгдөг тул кодын бодит хязгаар 41.0-оос өндөр байж болно; бид зөвхөн 41.0 хүлээн авагдаж байгааг баталсан.

Буцаах утга 0–100 хооронд байх шинж чанар ганцаараа энэ алдааг олохгүй байсан, учир нь буцсан `41.0` нь өөрөө 0–100 мужид байна. Алдааг «НЭГ талбар мужаас гадуур, бусад нь хүчинтэй үед `ValueError` гарах ёстой» гэсэн алдааны гэрээ илрүүлсэн. Харин Part A-д Pynguin `lab`-ийн дээд талын мужаас гадуурх утгаас зөвхөн `1561`-ийг (хязгаараас маш хол) туршсан тул хязгаарын ойролцоох алдааг олоогүй.

### 4.3 Алдааг тогтоосон: @example ба xfail(strict=True)

Hypothesis-ийн олсон жишээ зөвхөн `.hypothesis/` хавтсанд (gitignore-д) хадгалагддаг тул багшийн clone дээр санамсаргүй үүсгэлт үүнийг дахин олохгүй байж болно. Иймд сөрөг жишээг `@example`-ээр тогтоож, тестийг `@pytest.mark.xfail(strict=True, ...)`-ээр тэмдэглэсэн. `strict=True` тул алдаа засагдвал (XPASS) тест улаан болно. `calc.py`-г засаагүй.

~~~python
@pytest.mark.xfail(strict=True, reason="Нуугдсан алдаа: total_score нь lab > 40 (жишээ нь 41.0) утгыг ValueError-гүй хүлээн авдаг")
@example(args={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, bad=41.0)
@settings(max_examples=1000)
@given(args=valid_args(), bad=outside("lab"))
def test_total_score_lab_outside_range_raises(args, bad):
    rejects("lab", args, bad)
~~~

`lab`-ийн ДООД талын шалгалтыг (`test_total_score_lab_below_range_raises`) тусад нь ногоон тест болгон нэмсэн: алдаа зөвхөн дээд талд байгаа тул дээрх шинж чанарыг xfail болгосноор доод талын шалгалт хамгаалалтгүй үлдэхгүй.

### 4.4 Хамралт ба эцсийн үр дүн

~~~bash
pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
python covpct.py results/cov-hypothesis.json
~~~

~~~text
collected 21 items
Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      0     30      0   100%
-----------------------------------------------------
TOTAL        39      0     30      0   100%
======================== 20 passed, 1 xfailed in 9.13s =========================
results/cov-hypothesis.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
~~~

| Үзүүлэлт | Утга |
|---|---|
| Нийт тест | 21 |
| Амжилттай (passed) | 20 |
| xfailed | 1 |
| Line coverage | 39/39 = 100.0% |
| Branch coverage | 30/30 = 100.0% |

Hypothesis-ийн хамралт Pynguin-ийнхээс (Line 94.9%, Branch 93.3%) өндөр: Pynguin-ий хамарч чадаагүй 51, 53-р мөрийг Hypothesis хамарсан (`Missing` багана хоосон). Гэхдээ алдааг олсон нь хамралт биш, спецификацаас гаргасан шинж чанар юм. Мөн ногоон шинж чанарууд «алдаа байхгүй» гэсэн баталгаа биш: тэдгээр нь зөвхөн үүсгэсэн жишээнүүдэд сөрөг жишээ олдоогүй гэсэн үг.
