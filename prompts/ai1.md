# AI 1

- **AI:** Claude (Anthropic), Claude Desktop апп
- **Загвар (дэлгэцэнд харагдсан):** Opus 5.5, Medium
- **Огноо, цаг:** 2026-12-15, ойролцоогоор 22:14 (+08:00). AI-ийн хариулт дэлгэцнээс «13 minutes ago» гэж харагдсан (дэлгэцийн зураг 22:27:54).
- **Орчин:** шинэ (хоосон) чат; AI-д компьютерт хандах эрх байсан.

## Мессежүүд

**Мессеж 1 (санамсаргүйгээр илгээсэн, зөвхөн терминалд зориулсан команд):**

```
cd ~/Documents/csa313/lab13-autogen && pbcopy < calc.py && echo "calc.py хуулагдлаа"
```

**Мессеж 2 (prompt):**

```
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий. Хариуд зөвхөн нэг файлын (test_calc.py) Python код өг, `import calc` ашигла.
```

## AI юу хийсэн (дэлгэцэнд харагдсан алхмууд)

- `~/Documents/csa313` хавтсыг жагсаах оролдлого `Failed`; дараа нь хавтсанд хандах эрх хүссэн.
- `calc.py`-г уншсан (`Read calc.py`). README, results/, өөр тестийн хавтсыг уншсан гэсэн алхам харагдаагүй.
- Өөрийн ажлын орчинд `test_calc.py` үүсгэж, тест ажиллуулсан (`Planning a quick test run in the workspace`, `Ran a command`).
- Хариулт нь код блокоор дуусч, код блокийн дараа тайлбар текст байгаагүй.

## Үр дүн

AI-ийн өгсөн код өөрчлөгдөөгүй байдлаар `tests_ai1/test_calc.py`-д хадгалагдсан (`git log`-д эхний commit `854ed0b`-аар харагдана). Ажиллуулалт: `results/pytest-ai1-before.txt`, `results/cov-ai1-before.json`.

## Iteration (coverage-driven)

- **Огноо, цаг:** 2026-12-15, ойролцоогоор 23:24 (+08:00) (дэлгэцийн зураг 23:29, «5 minutes ago»); ижил чат (Claude Desktop, Opus 5.5, Medium).
- **Мессеж:** «Би таны тестүүдийг coverage-тэй ажиллууллаа (pytest --cov=calc --cov-branch --cov-report=term-missing): calc.py Stmts 39, Miss 0, Branch 30, BrPart 0, Cover 100%, Missing багана хоосон. Хамрагдаагүй мөр байхгүй. Гэхдээ одоо байгаа тестүүд шалгаагүй байж болох нэмэлт тохиолдлуудыг (зааг, хослол, төрөл, алдааны зам) бодож, нэмэлт тестүүдийг ЗӨВХӨН нэг шинэ файл (test_calc_extra.py) болгож Python кодоор өг. `import calc` ашигла.»
- **Тайлбар:** AI 1-ийн хамралт iteration-аас өмнө 100%/100% байсан тул «Missing мөр» өгөх боломжгүй байсан; оронд нь Missing хоосон гэдгийг хэлж, нэмэлт тохиолдол бодохыг хүссэн.
- **AI юу хийсэн (дэлгэцэнд харагдсан):** `Created test_calc_extra.py`, `Ran a command`. tests_ai1/ эсвэл README-г уншсан алхам харагдаагүй. Хариулт код блокоор дууссан.
- **Үр дүн:** `tests_ai1/test_calc_extra.py` өөрчлөгдөөгүй хадгалагдсан. Ажиллуулалт: `results/pytest-ai1-after.txt`, `results/cov-ai1-after.json`.
