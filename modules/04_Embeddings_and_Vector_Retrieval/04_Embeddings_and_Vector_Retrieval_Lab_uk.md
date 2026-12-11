# Модуль 04: Ембединги та векторний пошук — Лабораторна робота

Last updated: 2026-12-04

> **Статус:** Ready for Students — англомовну лабораторну роботу та український переклад затверджено викладачем 2026-10-13

## Мета

Отримати свідчення, потрібні команді інженерів, щоб вирішити, чи має кандидатна конфігурація інформаційного пошуку — пошук на основі ембедингів (`embedding-based retrieval`) — замінити базову конфігурацію експерименту — лексичний пошук (`lexical retrieval`) — для оцінюваного використання операції інформаційного пошуку над канонічною колекцією знань `course-seed-v1`.

## Завдання

- Застосувати дві надані конфігурації розбивки на фрагменти до канонічних записів знань `course-seed-v1` та обрати правило межі, що зберігає значення, потрібне оголошеним випадкам для оцінювання.
- Створити сумісні ембединги одиниць інформаційного пошуку за `representation_contract` у `cases/lab04/stage-c1-fixture.json`, підготувати версійований векторний індекс та спостерегти перевірку прив’язок перед використанням, яка класифікує векторний індекс як застарілий для несумісної потрібної конфігурації інформаційного пошуку.
- Виконати оголошені текстові запити за чотирма порівнюваними конфігураціями інформаційного пошуку та оглянути ранжований кандидатний вихід кожного виконання.
- Зафіксувати одне судження про релевантність для кожної поверненої одиниці інформаційного пошуку й випадку для оцінювання, обчислити `precision@1` і `recall@1` за явними чисельниками та знаменниками й виміряти операційні свідчення.
- Сформулювати одне обмежене рішення щодо конфігурації для оголошених випадків для оцінювання.

## Очікуваний результат

Після завершення лабораторної роботи студент має свідчення, на яких ґрунтується обмежене рішення щодо конфігурації:

- `stage-b/boundary-comparison.json` — обидві надані конфігурації розбивки на фрагменти, застосовані до канонічних записів знань, із фрагментами джерела, які обирає кожна конфігурація;
- `stage-b/boundary-decision.yaml` — зафіксований вибір правила межі, що зберігає значення, потрібне оголошеним випадкам для оцінювання;
- `stage-c1/retrieval-unit-embeddings.json` — один сумісний ембединг одиниці інформаційного пошуку для кожної одиниці інформаційного пошуку обраної конфігурації розбивки на фрагменти;
- `stage-c1/index-manifest.json` — версійований запис векторного індексу: версія канонічної колекції знань, прив’язки представлення, прив’язка розбивки на фрагменти, а також стабільний ідентифікатор пошуку та зв’язок походження кожної проіндексованої одиниці інформаційного пошуку;
- два записи перевірки прив’язок перед використанням — векторний індекс класифіковано як придатний для сумісної потрібної конфігурації інформаційного пошуку та як застарілий для несумісної;
- вісім файлів ранжованого кандидатного виходу в `stage-c2/` — ранжовані одиниці інформаційного пошуку, які повернула кожна з чотирьох порівнюваних конфігурацій інформаційного пошуку для кожного з двох оголошених випадків для оцінювання;
- `stage-c3/relevance-judgments.json` — одне судження про релевантність з обґрунтуванням для кожної поверненої одиниці інформаційного пошуку та випадку для оцінювання;
- `stage-c3/retrieval-metrics.json` — `precision@1` і `recall@1` для кожної конфігурації інформаційного пошуку та випадку для оцінювання, обчислені за явними чисельниками та знаменниками;
- `stage-c3/operational-evidence.json` — виміряна затримка запиту для кожної конфігурації інформаційного пошуку, яка не входить до жодного чисельника чи знаменника метрики;
- `stage-c3/configuration-decision.json` — одне обмежене рішення щодо конфігурації з межею рішення та межею повноважень;
- каталог звітів `reports/lab04/`, який успішно проходить `verify-stage-c3`.

## Очікувані компетентності

Після виконання лабораторної роботи студент уміє:

- Застосовувати конфігурацію розбивки на фрагменти до канонічних записів знань та обирати правило межі, що зберігає значення, потрібне оголошеним випадкам для оцінювання.
- Створювати сумісні ембединги одиниць інформаційного пошуку за контрактом представлення, оголошеним у `cases/lab04/stage-c1-fixture.json`, готувати версійований векторний індекс і незалежно перевіряти прив’язку маніфесту індексу до версії колекції за `required-course-seed-v1` та `required-course-seed-v2` у цій фікстурі, його прив’язки представлення за `representation_contract` у цій фікстурі, прив’язку конфігурації розбивки на фрагменти за `reports/lab04/stage-b/boundary-decision.yaml`, а прив’язки стабільних ідентифікаторів пошуку та зв’язків походження для кожної одиниці — за обраними фрагментами джерела в `reports/lab04/stage-b/boundary-comparison.json`.
- Виконувати чотири конфігурації інформаційного пошуку за оголошеними текстовими запитами та відрізняти ранжований кандидатний вихід від релевантності, від умісту канонічної колекції знань і від подальшої операції з використанням моделі.
- Застосовувати оголошену підставу для судження про релевантність до кожної поверненої одиниці інформаційного пошуку, фіксувати одне судження для кожної поверненої одиниці інформаційного пошуку й випадку для оцінювання та наводити обґрунтування для кожного судження.
- Обчислювати `precision@1` і `recall@1` за явними чисельниками та знаменниками, включно з трактуванням `precision@1` як невизначеного для порожнього ранжованого кандидатного виходу.
- Сформулювати одне обмежене рішення щодо конфігурації з його межею рішення та межею повноважень, а також підтверджувати, що це рішення ані не встановлює якість подальшого визначення поняття, ані не уповноважує зміну канонічної колекції знань.

## Передумови

- Завершено лабораторні роботи 01–03.
- Виконано `uv sync --extra lab04` із каталогу `AI_Systems_Design/training-project`.
- Отримано оголошену локальну модель ембедингу за допомогою `fetch-embedding-model` (крок студента 4).

## Вихідний стан

Виконуйте всі команди з `AI_Systems_Design/training-project`.

Курс надає:

- канонічні записи знань `R-A` і `R-B` як `course-seed-v1`;
- дві конфігурації розбивки на фрагменти — `sentence-pair-v1` і `fixed-72-v1`;
- два випадки для оцінювання — `Evaluation Case A` і `Evaluation Case B` — з їхніми текстовими запитами та очікуваними результатами, призначеними лише для оцінювача;
- чотири порівнювані конфігурації інформаційного пошуку;
- локальну модель ембедингу `minishlab/potion-base-8M` ревізії `bf8b056651a2c21b8d2565580b8569da283cab23`.

Повноважним джерелом Stage C1 є `cases/lab04/stage-c1-fixture.json`. Його `representation_contract` оголошує:

- модель ембедингу `minishlab/potion-base-8M`;
- ревізію моделі `bf8b056651a2c21b8d2565580b8569da283cab23`;
- версію представлення `course-static-embed-v1`;
- розмірність ембедингу `256`;
- простір ембедингів `potion-base-8M@bf8b056651a2c21b8d2565580b8569da283cab23/course-static-embed-v1`.

Записи `required_retrieval_configurations` у цій фікстурі задають потрібну версію канонічної колекції знань. Для перевірки прив’язок:

- потрібне значення конфігурації розбивки на фрагменти походить із `reports/lab04/stage-b/boundary-decision.yaml`;
- потрібні стабільні ідентифікатори пошуку та зв’язки походження для кожної одиниці походять з обраних фрагментів джерела в `reports/lab04/stage-b/boundary-comparison.json`.

Робота студента охоплює:

- виконання кожної оголошеної операції лабораторної роботи;
- огляд кожної поверненої одиниці інформаційного пошуку та зв’язку походження;
- фіксування суджень про релевантність за оголошеною підставою для судження про релевантність;
- перевірку кожного явного чисельника та знаменника;
- обмежене рішення щодо конфігурації.

### Особиста гілка

Почніть із завершеної гілки `lab03/STUDENT-ID`. Замініть `STUDENT-ID` своїм ідентифікатором. Створюйте гілку лише за чистого робочого дерева. Якщо `lab04/STUDENT-ID` уже існує, не створюйте її повторно: перейдіть на неї командою `git switch lab04/STUDENT-ID` і перевірте її назву.

```text
git switch lab03/STUDENT-ID
git switch -c lab04/STUDENT-ID
git branch --show-current
```

Команди виконують по черзі. Якщо команда завершується помилкою, зупиніться. Продовжуйте лише якщо `git branch --show-current` показує `lab04/STUDENT-ID`.

### Ініціалізація звіту

Після перевірки гілки ініціалізуйте звіт і каталог знімків екрана до виконання будь-якої операції лабораторної роботи 04.

Windows PowerShell:

```powershell
cd .\training-project
New-Item -ItemType Directory -Force .\reports\lab04\screenshots | Out-Null
if (-not (Test-Path .\reports\lab04\REPORT.md)) {
  Copy-Item .\fixtures\lab04\REPORT.md .\reports\lab04\REPORT.md
}
```

Linux і macOS:

```bash
cd training-project
mkdir -p reports/lab04/screenshots
test -f reports/lab04/REPORT.md || cp fixtures/lab04/REPORT.md reports/lab04/REPORT.md
```

Укажіть URL форка, особисту гілку `lab04/<student-id>` і статус завершення в `reports/lab04/REPORT.md`. Збережіть точні відносні посилання, надані фікстурою. На кожному знімку екрана мають бути видимі обліковий запис операційної системи або GitHub і системна дата; не використовуйте зображень-заповнювачів.

## Кроки

### Крок студента 1 — Застосувати обидві надані конфігурації розбивки на фрагменти

Windows PowerShell:

```powershell
uv run learning-project lab04 prepare-boundaries --report-dir reports/lab04
```

Linux і macOS:

```bash
uv run learning-project lab04 prepare-boundaries --report-dir reports/lab04
```

Команда застосовує `sentence-pair-v1` і `fixed-72-v1` до канонічних записів знань `R-A` та `R-B` і записує `reports/lab04/stage-b/boundary-comparison.json`. Правило межі `sentence-pair-v1` використовує розмір фрагмента щонайбільше у два речення без перекриття. Правило межі `fixed-72-v1` використовує розмір фрагмента щонайбільше в 72 символи без перекриття. Кожен фрагмент джерела фіксує стабільний ідентифікатор пошуку, текст фрагмента джерела, ідентифікатор і версію канонічного запису знань, ідентифікатор і версію джерела, що його підтверджує, та діапазон символів з індексацією від одиниці.

**Очікуваний результат:** `sentence-pair-v1` створює одиниці інформаційного пошуку `F-A` та `F-B`. `fixed-72-v1` створює від `F-A-72-1` до `F-A-72-4` та від `F-B-72-1` до `F-B-72-2`. Кожен фрагмент джерела фіксує `derived retrieval-side artifact; not a canonical knowledge collection member` як класифікацію належності до колекції.

Команда відмовляється перезаписувати наявний `boundary-comparison.json`. Якщо `boundary-comparison.json` уже існує, зупиніться перед фіксацією іншого рішення про межу та огляньте наявні свідчення Stage B.

### Крок студента 2 — Оглянути контракт інформаційного пошуку, фрагменти джерела та зв’язки походження

Windows PowerShell:

```powershell
Get-Content reports/lab04/stage-b/boundary-comparison.json
```

Linux і macOS:

```bash
python -m json.tool reports/lab04/stage-b/boundary-comparison.json
```

Перевірте, що:

- `retrieval_contract.declared fields` містить текстовий запит, версію канонічної колекції знань, одиницю інформаційного пошуку та правило її межі, конфігурацію інформаційного пошуку, ранжований кандидатний вихід, очікуваний результат, призначений лише для оцінювача, підставу для судження про релевантність, призначеного оцінювача-людину та межу спостереження.
- `canonical_knowledge_collection_version` ідентифікує `course-seed-v1`.
- `canonical_knowledge_records` ідентифікує `R-A` та `R-B` як надані вихідні записи та фіксує `student_generated: false` і `student_approved: false` для обох канонічних записів знань.
- `retrieval configuration roles` призначає `lexical retrieval` базовій конфігурації інформаційного пошуку в експерименті, а `embedding-based retrieval` — кандидатній конфігурації інформаційного пошуку.
- Жоден об’єкт `operation_input` не містить очікуваного результату, призначеного лише для оцінювача.
- Кожен фрагмент джерела містить стабільний ідентифікатор пошуку та зв’язок походження, що містить ідентифікатор канонічного запису знань, версію канонічного запису знань, ідентифікатор джерела, що його підтверджує, версію джерела, що його підтверджує, та точний діапазон символів.

Порівняйте фрагменти джерела, отримані з `R-A`, з підставою для судження про релевантність обох випадків для оцінювання. `F-A` зберігає разом ідентифікатор первинного запису, версію запису й точне місце підтвердного уривка, потрібні за підставою для судження про релевантність. Жоден окремий фрагмент джерела з-поміж `F-A-72-1`–`F-A-72-4` не зберігає всіх трьох потрібних елементів без реконструкції з іншого фрагмента джерела.

### Крок студента 3 — Зафіксувати рішення про межу

Під час ухвалення рішення про межу студент діє як команда інженерів. Детермінована лабораторна команда фіксує надані студентом вибір та обґрунтування й не обирає конфігурацію розбивки на фрагменти самостійно.

Windows PowerShell:

```powershell
uv run learning-project lab04 record-boundary-decision `
  --report-dir reports/lab04 `
  --chunking-configuration-id sentence-pair-v1 `
  --rationale "The sentence-pair boundary rule preserves together the originating record identifier, record version, and exact supporting-passage location required by the relevance judging basis of Evaluation Case A and Evaluation Case B." `
  --by "<student-id>"
```

Linux і macOS:

```bash
uv run learning-project lab04 record-boundary-decision \
  --report-dir reports/lab04 \
  --chunking-configuration-id sentence-pair-v1 \
  --rationale "The sentence-pair boundary rule preserves together the originating record identifier, record version, and exact supporting-passage location required by the relevance judging basis of Evaluation Case A and Evaluation Case B." \
  --by "<student-id>"
```

Команда записує `reports/lab04/stage-b/boundary-decision.yaml`. Рішення про межу обирає `source fragment under sentence-pair-v1` як визначення одиниці інформаційного пошуку для оголошених випадків для оцінювання та не уповноважує внесення змін до канонічної колекції знань. Команда відмовляється перезаписувати наявний `boundary-decision.yaml`.

Виконайте `uv run learning-project lab04 verify-stage-b --report-dir reports/lab04`. Після успішної перевірки збережіть `reports/lab04/screenshots/01-boundary-selection.png`. На зображенні мають бути видимі обрана межа, результат перевірки, обліковий запис операційної системи або GitHub і системна дата.

### Крок студента 4 — Отримати оголошену локальну модель ембедингу один раз

Windows PowerShell:

```powershell
uv run learning-project lab04 fetch-embedding-model --model-dir models/potion-base-8M
```

Linux і macOS:

```bash
uv run learning-project lab04 fetch-embedding-model --model-dir models/potion-base-8M
```

Команда зчитує `representation_contract` із `cases/lab04/stage-c1-fixture.json`, готує локальний каталог моделі та фіксує походження локальної моделі в `models/potion-base-8M/model-provenance.json`.

**Очікуваний результат:** команда виводить отриману модель ембедингу `minishlab/potion-base-8M` ревізії `bf8b056651a2c21b8d2565580b8569da283cab23`. Час очікування завантаження вимірюється окремо від навчального навантаження лабораторної роботи.

**Якщо локальна модель ембедингу недоступна** (мережа недосяжна, недостатньо місця на диску або оголошену ревізію `bf8b056651a2c21b8d2565580b8569da283cab23` неможливо розв’язати): зупиніться перед кроком студента 5. Збережіть `boundary-comparison.json`, `boundary-decision.yaml` і вивід помилки для діагностики. Не переходьте до підготовки індексу без оголошеної моделі. Зафіксуйте точку зупинки та помилку в `reports/lab04/REPORT.md`.

Якщо каталог локальної моделі фіксує іншу ревізію моделі, команда зупиняється замість змішування двох контрактів представлення. Видаліть цей каталог і повторіть команду.

### Крок студента 5 — Створити сумісні ембединги одиниць інформаційного пошуку

Windows PowerShell:

```powershell
uv run learning-project lab04 prepare-embeddings --report-dir reports/lab04
```

Linux і macOS:

```bash
uv run learning-project lab04 prepare-embeddings --report-dir reports/lab04
```

Команда зчитує конфігурацію розбивки на фрагменти, зафіксовану в `reports/lab04/stage-b/boundary-decision.yaml`, створює один ембединг одиниці інформаційного пошуку для кожної одиниці інформаційного пошуку, яку включає зафіксована конфігурація розбивки на фрагменти, і записує `reports/lab04/stage-c1/retrieval-unit-embeddings.json`. Кожен зафіксований ембединг одиниці інформаційного пошуку містить стабільний ідентифікатор пошуку та зв’язок походження представленої одиниці інформаційного пошуку, версію представлення, розмірність ембедингу та простір ембедингів.

**Очікуваний результат:** `sentence-pair-v1` створює один ембединг одиниці інформаційного пошуку для `F-A` та один для `F-B`; кожен зафіксований ембединг одиниці інформаційного пошуку має 256 координат і фіксує простір ембедингів `potion-base-8M@bf8b056651a2c21b8d2565580b8569da283cab23/course-static-embed-v1`.

Команда зупиняється без запису артефакту, якщо обов’язкова локальна модель ембедингу недоступна, і називає команду отримання, яку слід виконати один раз. Команда також зупиняється, якщо:

- завантажена модель не відповідає оголошеному контракту представлення;
- ембединг одиниці інформаційного пошуку має іншу розмірність ембедингу;
- ембединг одиниці інформаційного пошуку містить координату з нескінченним числовим значенням чи значенням, що не є числом.

### Крок студента 6 — Підготувати векторний індекс

Windows PowerShell:

```powershell
uv run learning-project lab04 prepare-index --report-dir reports/lab04
```

Linux і macOS:

```bash
uv run learning-project lab04 prepare-index --report-dir reports/lab04
```

Команда зв’язує сумісні ембединги одиниць інформаційного пошуку та їхні асоціації в один версійований векторний індекс. Вона отримує версію канонічної колекції знань із `reports/lab04/stage-c1/retrieval-unit-embeddings.json`, куди крок студента 5 скопіював це значення з `reports/lab04/stage-b/boundary-comparison.json` для обраних фрагментів джерела Stage B. У цій реалізації лабораторної роботи похідний стан векторного індексу для пошуку складається з векторів у `reports/lab04/stage-c1/retrieval-unit-embeddings.json` разом з асоціаціями, зафіксованими в `reports/lab04/stage-c1/index-manifest.json`; маніфест індексу є записом про векторний індекс, а не самим векторним індексом. Маніфест індексу фіксує:

- версію індексу;
- прив’язку до версії колекції;
- конфігурацію розбивки на фрагменти;
- модель ембедингу та версію представлення;
- потрібну розмірність ембедингу й простір ембедингів;
- одні метаданні прив’язки для кожної проіндексованої одиниці інформаційного пошуку.

Векторний індекс є похідним станом для пошуку. Векторний індекс не є ані канонічним записом знань, ані членом канонічної колекції знань, а підготовка векторного індексу не уповноважує внесення змін до канонічної колекції знань.

**Очікуваний результат:** маніфест індексу фіксує:

- версію індексу `vector-index-course-seed-v1`;
- версію канонічної колекції знань `course-seed-v1`;
- конфігурацію розбивки на фрагменти `sentence-pair-v1`;
- метаданні прив’язки для двох одиниць інформаційного пошуку — `F-A` і `F-B`.

Команда відмовляється перезаписувати наявний `index-manifest.json` і відмовляється індексувати множину одиниць інформаційного пошуку, яка не охоплює конфігурацію розбивки на фрагменти, зафіксовану в рішенні про межу.

### Крок студента 7 — Виконати перевірку прив’язок перед використанням

Виконайте перевірку прив’язок перед використанням для обох потрібних конфігурацій інформаційного пошуку:

Windows PowerShell:

```powershell
uv run learning-project lab04 check-index-bindings --report-dir reports/lab04 --required-retrieval-configuration-id required-course-seed-v1
uv run learning-project lab04 check-index-bindings --report-dir reports/lab04 --required-retrieval-configuration-id required-course-seed-v2
```

Linux і macOS:

```bash
uv run learning-project lab04 check-index-bindings --report-dir reports/lab04 --required-retrieval-configuration-id required-course-seed-v1
uv run learning-project lab04 check-index-bindings --report-dir reports/lab04 --required-retrieval-configuration-id required-course-seed-v2
```

**Очікуваний результат:** кожна перевірка класифікує векторний індекс і не перебудовує індекс:

- перевірка для `required-course-seed-v1` виводить, що векторний індекс, ідентифікований версією індексу `vector-index-course-seed-v1`, є припустимим, і записує `reports/lab04/stage-c1/binding-check-required-course-seed-v1.json`;
- перевірка для `required-course-seed-v2` виводить, що векторний індекс, ідентифікований тією самою версією індексу, є застарілим для цієї потрібної конфігурації інформаційного пошуку, називає `the canonical knowledge collection version` як невдалу прив’язку, формулює умову перебудови індексу й записує `reports/lab04/stage-c1/binding-check-required-course-seed-v2.json`.

Перевірте свідчення Stage C1:

Windows PowerShell:

```powershell
uv run learning-project lab04 verify-stage-c1 --report-dir reports/lab04
```

Linux і macOS:

```bash
uv run learning-project lab04 verify-stage-c1 --report-dir reports/lab04
```

**Очікуваний результат:** `Laboratory 04 Stage C1 verification passed for vector-index-course-seed-v1.`

Після успішної перевірки збережіть `reports/lab04/screenshots/02-embedding-index.png`. На зображенні мають бути видимі ідентифікатор підготовленого індексу, результати придатної та застарілої перевірок прив’язок, результат перевірки, обліковий запис операційної системи або GitHub і системна дата.

Якщо команда перевірки повертає ненульовий код виходу, зупиніться перед кроком студента 8. Збережіть ембединги одиниць інформаційного пошуку, маніфест індексу, записи перевірки прив’язок перед використанням і вивід помилки для діагностики.

### Крок студента 8 — Виконати обидва випадки для оцінювання за всіма чотирма конфігураціями інформаційного пошуку

Виконайте обидва випадки для оцінювання за кожною з чотирьох порівнюваних конфігурацій інформаційного пошуку. Використовуйте новий вихідний каталог Stage C2; команда відмовляється перезаписувати наявний вихід. Зберігайте назви чотирьох конфігурацій дослівно.

Windows PowerShell:

```powershell
$cases = @('Evaluation Case A', 'Evaluation Case B')
$configurations = @('lexical retrieval', 'embedding-based retrieval', 'hybrid retrieval', 'lexical retrieval followed by embedding-based reranking')
foreach ($case in $cases) {
    foreach ($configuration in $configurations) {
        uv run learning-project lab04 execute-retrieval --report-dir reports/lab04 --model-dir models/potion-base-8M --case-id "$case" --configuration-id "$configuration"
        if ($LASTEXITCODE -ne 0) { throw "Retrieval stopped for $case / $configuration" }
    }
}
```

Linux і macOS:

```bash
set -e
for case_id in 'Evaluation Case A' 'Evaluation Case B'; do
  for configuration_id in 'lexical retrieval' 'embedding-based retrieval' 'hybrid retrieval' 'lexical retrieval followed by embedding-based reranking'; do
    uv run learning-project lab04 execute-retrieval --report-dir reports/lab04 --model-dir models/potion-base-8M --case-id "$case_id" --configuration-id "$configuration_id"
  done
done
```

Кожна команда записує `reports/lab04/stage-c2/<evaluation-case>-<configuration>.json` із текстовим запитом, версією канонічної колекції знань, свідченнями для ранжування та ранжованим кандидатним виходом. Повернений кандидат фіксує ранг, стабільний ідентифікатор пошуку, зв’язок походження та бал. Порожній ранжований кандидатний вихід — це `[]`, а не судження про релевантність.

**Правила інформаційного пошуку** (із `cases/lab04/stage-c2-fixture.json`):

- `k = 1`, кількість кандидатів для переранжування дорівнює 2, однакові значення розв’язуються за зростанням стабільного ідентифікатора пошуку.
- **Лексичний пошук**: зводить текстовий запит і текст одиниці інформаційного пошуку до нижнього регістру, виокремлює літерні токени, виключає виключені лексичні службові слова фікстури та одноразово підраховує відмінні точні спільні змістові слова; одиниці інформаційного пошуку з нульовим перекриттям не входять до ранжування.
- **Пошук на основі ембедингів**: кодує текстовий запит за допомогою оголошеної локальної моделі ембедингу, виконує точний пошук за косинусною подібністю проти кожного проіндексованого ембедингу одиниці інформаційного пошуку та перевіряє потрібні прив’язки за маніфестом індексу перед обчисленням бала.
- **Гібридний пошук**: формує лексичне ранжування та ранжування на основі ембедингів незалежно одне від одного, нормалізує бали кожного ранжування діленням на найвищий бал у цьому ранжуванні та додає нормалізовані бали за стабільним ідентифікатором пошуку.
- **Лексичний пошук із подальшим переранжуванням на основі ембедингів**: бере щонайбільше перші дві одиниці інформаційного пошуку з лексичного ранжування як обмежений набір кандидатів; порожній обмежений набір кандидатів створює порожній ранжований кандидатний вихід.


**Огляньте спостережені ранжовані кандидатні виходи:**

Windows PowerShell:

```powershell
Get-Content reports/lab04/stage-c2/evaluation-case-a-hybrid-retrieval.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
Get-Content reports/lab04/stage-c2/evaluation-case-b-lexical-retrieval-followed-by-embedding-based-reranking.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
```

Linux і macOS:

```bash
uv run python -m json.tool reports/lab04/stage-c2/evaluation-case-a-hybrid-retrieval.json
uv run python -m json.tool reports/lab04/stage-c2/evaluation-case-b-lexical-retrieval-followed-by-embedding-based-reranking.json
```

Спостережений ранжований кандидатний вихід повідомляє свідчення для ранжування для двох оголошених випадків, а не судження про релевантність і не свідчення загальної переваги будь-якого механізму інформаційного пошуку.

Перевірте свідчення Stage C2:

Windows PowerShell:

```powershell
uv run learning-project lab04 verify-stage-c2 --report-dir reports/lab04 --model-dir models/potion-base-8M
```

Linux і macOS:

```bash
uv run learning-project lab04 verify-stage-c2 --report-dir reports/lab04 --model-dir models/potion-base-8M
```

**Очікуваний результат:** `Laboratory 04 Stage C2 verification passed for 8 outputs.`

Після успішної перевірки збережіть `reports/lab04/screenshots/03-retrieval-comparison.png`. На зображенні мають бути видимі оглянуті виходи обох випадків для оцінювання, результат перевірки восьми виходів, обліковий запис операційної системи або GitHub і системна дата.

Якщо будь-яка команда повертає ненульовий код виходу, зупиніться перед кроком студента 9. Збережіть згенеровані файли Stage C2, попередні свідчення Stage B та Stage C1 і вивід помилки для діагностики. Не перезаписуйте наявний ранжований кандидатний вихід і не продовжуйте роботу за невдалої перевірки прив’язок перед використанням.

### Крок студента 9 — Зафіксувати судження про релевантність

У цьому кроці студент діє як призначений оцінювач-людина. Операція інформаційного пошуку ніколи не отримує очікуваного результату, призначеного лише для оцінювача: `record-relevance-judgments` зчитує архівовані ранжовані кандидатні виходи, а `compute-retrieval-metrics` зчитує зафіксовані судження та очікувані результати, призначені лише для оцінювача. Жодна з команд не передає матеріалу, призначеного лише для оцінювача, на вхід операції інформаційного пошуку.

Підстава для судження про релевантність для обох випадків для оцінювання стверджує: одиниця інформаційного пошуку має пояснювати, які дані ідентифікують первинний запис, версію первинного запису та точне місце підтвердного уривка.

Зафіксуйте одне судження про релевантність для кожної поверненої одиниці інформаційного пошуку й випадку для оцінювання. Зафіксована множина має охоплювати точно ті одиниці інформаційного пошуку, які повернули порівнювані конфігурації для цього випадку: як пропущена повернена одиниця інформаційного пошуку, так і зайвий ідентифікатор зупиняють команду. Кожне судження містить обґрунтування.

Запишіть судження в локальний JSON-файл і виконайте команду:

Windows PowerShell:

```powershell
uv run learning-project lab04 compute-retrieval-metrics --report-dir reports/lab04 --model-dir models/potion-base-8M
```

Linux і macOS:

```bash
cat > judgments.json << 'JSON'
{
  "Evaluation Case A": [
    {"stable retrieval identifier": "F-B", "relevance judgment": "not relevant",
     "rationale": "F-B is the proposal-run receipt ... the relevance judging basis is not satisfied."}
  ],
  "Evaluation Case B": [
    {"stable retrieval identifier": "F-B", "relevance judgment": "not relevant",
     "rationale": "F-B identifies the model rather than the supporting passage ... the relevance judging basis is not satisfied."}
  ]
}
JSON
uv run learning-project lab04 record-relevance-judgments --report-dir reports/lab04 --judgments judgments.json --evaluator "your name, designated human evaluator"
```

Windows PowerShell (виклик `.NET` записує UTF-8 без мітки порядку байтів (BOM)):

```powershell
$json = @'
{
  "Evaluation Case A": [
    {"stable retrieval identifier": "F-B", "relevance judgment": "not relevant",
     "rationale": "F-B is the proposal-run receipt ... the relevance judging basis is not satisfied."}
  ],
  "Evaluation Case B": [
    {"stable retrieval identifier": "F-B", "relevance judgment": "not relevant",
     "rationale": "F-B identifies the model rather than the supporting passage ... the relevance judging basis is not satisfied."}
  ]
}
'@
[System.IO.File]::WriteAllText("$PWD\judgments.json", $json, [System.Text.UTF8Encoding]::new($false))
uv run learning-project lab04 record-relevance-judgments --report-dir reports/lab04 --judgments judgments.json --evaluator "your name, designated human evaluator"
```

Команда записує `reports/lab04/stage-c3/relevance-judgments.json` і відмовляється перезаписувати наявний файл. Замініть трикрапки в кожному обґрунтуванні повним міркуванням, що застосовує оголошену підставу для судження про релевантність до конкретної поверненої одиниці інформаційного пошуку.

Наведений вище орієнтир відображає архівоване виконання з реальною моделлю, де єдиною поверненою одиницею інформаційного пошуку в кожному випадку була `F-B`. Точна множина ідентифікаторів у вашому запуску залежить від ранжованих кандидатних виходів, отриманих у кроці студента 8; надайте судження для кожної поверненої одиниці інформаційного пошуку й для жодного іншого ідентифікатора.

### Крок студента 10 — Обчислити та оглянути метрики інформаційного пошуку

```bash
uv run learning-project lab04 compute-retrieval-metrics --report-dir reports/lab04 --model-dir models/potion-base-8M
```

Команда повторно перевіряє вісім ранжованих кандидатних виходів перед обчисленням. Змінений вихід Stage C2 зупиняє крок. Команда записує `reports/lab04/stage-c3/retrieval-metrics.json` із записами для окремих випадків та агрегованими записами. Кожен запис містить ранжований кандидатний вихід, оцінені повернені одиниці інформаційного пошуку та обидві метрики з явним чисельником і знаменником. Порожній ранжований кандидатний вихід фіксує `precision@1` як `undefined` із зазначенням причини, а `recall@1` — як `0 of 1`.

**Визначення метрик:**

- `precision@k`: чисельник — це кількість повернених одиниць інформаційного пошуку серед перших `k`, визнаних релевантними; знаменник — це кількість повернених одиниць інформаційного пошуку на цих перших `k` позиціях. `precision@k` є **невизначеним**, а не нулем, якщо ранжований кандидатний вихід не містить жодної одиниці інформаційного пошуку.
- `recall@k`: чисельник — це кількість розглянутих релевантних одиниць інформаційного пошуку, наявних серед перших `k` повернених одиниць інформаційного пошуку; знаменник — це загальна кількість розглянутих релевантних одиниць інформаційного пошуку в очікуваному результаті, призначеному лише для оцінювача. `recall@k` залишається визначеним, коли ранжований кандидатний вихід є порожнім.

**Правило агрегації:** агрегований показник підраховує оцінені повернені одиниці інформаційного пошуку в обох випадках для оцінювання. Порожній ранжований кандидатний вихід не додає жодної оціненої поверненої одиниці інформаційного пошуку до знаменника precision, тоді як розглянута релевантна одиниця інформаційного пошуку в очікуваному результаті, призначеному лише для оцінювача, усе одно входить до знаменника recall.

**Архівовані орієнтовні значення** (виконання з реальною моделлю за оголошеної локальної моделі ембедингу при `k=1`):

| Конфігурація інформаційного пошуку | `precision@1` (агреговане) | `recall@1` (агреговане) |
|---|---|---|
| lexical retrieval | 0 relevant of 1 judged returned = 0.00 | 0 of 2 reviewed relevant = 0.00 |
| embedding-based retrieval | 0 relevant of 2 judged returned = 0.00 | 0 of 2 reviewed relevant = 0.00 |
| hybrid retrieval | 0 relevant of 2 judged returned = 0.00 | 0 of 2 reviewed relevant = 0.00 |
| lexical retrieval followed by embedding-based reranking | 0 relevant of 1 judged returned = 0.00 | 0 of 2 reviewed relevant = 0.00 |

В архівованому виконанні Evaluation Case A створив порожній ранжований кандидатний вихід для лексичної конфігурації та конфігурації з переранжуванням, тому їхній `precision@1` для цього випадку є `undefined`, а не `0.00`. Повідомте значення з вашого власного запуску; вони залежать від ранжованих кандидатних виходів і зафіксованих вами суджень про релевантність.

Після огляду суджень і метрик збережіть `reports/lab04/screenshots/04-relevance-metrics.png`. На зображенні мають бути видимі зафіксовані судження, явні чисельники й знаменники метрик, включно із застосовним значенням `undefined`, обліковий запис операційної системи або GitHub і системна дата.

### Крок студента 11 — Виміряти операційні свідчення

Windows PowerShell:

```powershell
uv run learning-project lab04 measure-operational-evidence --report-dir reports/lab04 --model-dir models/potion-base-8M --runs 3
```

Linux і macOS:

```bash
uv run learning-project lab04 measure-operational-evidence --report-dir reports/lab04 --model-dir models/potion-base-8M --runs 3
```

Команда повторно виконує обидва оголошені текстові запити за кожною конфігурацією в тимчасовій копії підготовлених свідчень і фіксує п’ять виміряних пунктів у `reports/lab04/stage-c3/operational-evidence.json`:

- вартість побудови або оновлення підготовленого індексу — одна підготовка індексу Stage C1; перебудова тут не вимірюється.
- затримка запиту — секунди фактично минулого часу за показом годинника для одноразового виконання обох оголошених текстових запитів за один запуск, усереднені за 3 запусками в одному процесі.
- вартість запиту — операції кодування на виконання за оголошеного кодувальника.
- споживання ресурсів — повторне використання локальної моделі в одному процесі; без доступу до мережі.
- помилки виконання — результати `WorkflowError`, викликані під час виконання обох оголошених текстових запитів.

Кожен пункт фіксує власну межу вимірювання. Жодне вимірювання з цього переліку не входить до чисельника або знаменника `precision@1` чи `recall@1`. Повідомте виміряні значення з вашого власного хоста; вони є вимірюваннями, а не релевантністю.

### Крок студента 12 — Зафіксувати одне обмежене рішення щодо конфігурації

Сформулюйте рішення з обґрунтуванням, аргументованим за зафіксованими метриками та виміряними операційними свідченнями.

Windows PowerShell:

```powershell
uv run learning-project lab04 record-configuration-decision --report-dir reports/lab04 `
  --selected-configuration "lexical retrieval" --decided-by "your name, engineering team" `
  --rationale "Under the two declared development evaluation cases at configured result count k=1 and the executed model, no compared configuration returned the reviewed relevant retrieval unit: aggregate recall@1 is 0 of 2 for every configuration ... the evidence does not support adopting the embedding-based candidate configuration in place of the lexical experiment baseline, so the bounded decision retains the experiment-baseline lexical retrieval configuration for these declared cases only."
```

Linux і macOS:

```bash
uv run learning-project lab04 record-configuration-decision --report-dir reports/lab04 \
  --selected-configuration "lexical retrieval" --decided-by "your name, engineering team" \
  --rationale "Under the two declared development evaluation cases at configured result count k=1 and the executed model, no compared configuration returned the reviewed relevant retrieval unit: aggregate recall@1 is 0 of 2 for every configuration ... the evidence does not support adopting the embedding-based candidate configuration in place of the lexical experiment baseline, so the bounded decision retains the experiment-baseline lexical retrieval configuration for these declared cases only."
```

Команда вимагає змістовного обґрунтування та записує `reports/lab04/stage-c3/configuration-decision.json`. Рішення щодо конфігурації обмежене:

- Evaluation Case A та Evaluation Case B;
- версією канонічної колекції знань `course-seed-v1`;
- межею одиниці інформаційного пошуку `sentence-pair-v1`;
- оголошеною підставою для судження про релевантність;
- `k = 1`.

Рішення не:

- встановлює якості кандидатного визначення поняття, сформованого на подальшому етапі;
- встановлює, що повний робочий процес користувача досягає задуманого результату;
- уповноважує жодних змін канонічної колекції знань.

Обрана конфігурація у вашому запуску випливає з ваших власних зафіксованих метрик та операційних свідчень. Якщо ваші ранжовані кандидатні виходи та судження про релевантність відрізняються від архівованого орієнтира, укажіть конфігурацію та обґрунтування, які підтверджуються свідченнями.

Після фіксування рішення збережіть `reports/lab04/screenshots/05-operational-decision.png`. На зображенні мають бути видимі виміряні операційні свідчення, обрана конфігурація та обмежене обґрунтування, обліковий запис операційної системи або GitHub і системна дата.

### Крок студента 13 — Завершити звіт, створити коміт і перевірити точний HEAD гілки

Windows PowerShell:

```powershell
uv run learning-project lab04 verify-stage-c3 --report-dir reports/lab04 --model-dir models/potion-base-8M
```

Linux і macOS:

```bash
uv run learning-project lab04 verify-stage-c3 --report-dir reports/lab04 --model-dir models/potion-base-8M
```

**Очікуваний результат:** `Laboratory 04 Stage C3 verification passed for 8 metric entries.` Верифікатор незалежно переобчислює арифметику метрик із зафіксованих суджень про релевантність та перевірених восьми ранжованих кандидатних виходів і порівнює результат із зафіксованими метриками інформаційного пошуку. Верифікатор не фіксує жодного власного судження про релевантність.

Якщо команда повертає ненульовий код виходу, зупиніться перед створенням коміту. Збережіть усі згенеровані свідчення й вивід помилки для діагностики; не перезаписуйте суджень чи метрик, не видаляйте свідчень мовчки для повторного запуску та не інтерпретуйте метрику інформаційного пошуку за межами оголошеної межі.

Заповніть українською мовою кожний розділ `reports/lab04/REPORT.md`. Збережіть обов’язкові заголовки `## Ідентифікація`, `## Мета роботи`, `## Хід виконання` і `## Висновки`; збережіть усі шість точних відносних посилань на знімки екрана; замініть або вилучіть кожну підказку у квадратних дужках. Для кожної контрольної точки зафіксуйте виконану дію, спостережений результат, підставу, за якою результат дозволив продовження, та узгодженість із названими машинними свідченнями. Підтвердьте, що звіт ідентифікує форк, гілку й статус завершення `complete` та не містить позначень етапів розроблення матеріалів курсу.

Перевірте завершений вихідний звіт і закомітьте всі відстежувані свідчення лабораторної роботи 04 до остаточної перевірки.

Windows PowerShell:

```powershell
uv run python -m unittest discover -s tests/public -v
uv run learning-project lab04 validate-report --report-dir reports/lab04
git status --short
git diff --check
git add reports/lab04
git commit -m "feat(lab04): compare retrieval configurations"
git push -u origin HEAD
$finalCommit = git rev-parse HEAD
uv run learning-project lab04 verify --report-dir reports/lab04 `
  --final-commit "$finalCommit"
```

Linux і macOS:

```bash
uv run python -m unittest discover -s tests/public -v
uv run learning-project lab04 validate-report --report-dir reports/lab04
git status --short
git diff --check
git add reports/lab04
git commit -m "feat(lab04): compare retrieval configurations"
git push -u origin HEAD
final_commit="$(git rev-parse HEAD)"
uv run learning-project lab04 verify --report-dir reports/lab04 \
  --final-commit "$final_commit"
```

Остаточний верифікатор записує `reports/lab04/verification-report.json` і прив’язує успішний результат до точного поточного HEAD гілки. Після успішної перевірки збережіть `reports/lab04/screenshots/06-final-verification.png`; на зображенні мають бути видимі точний коміт і успішний результат, обліковий запис операційної системи або GitHub і системна дата.

Згенеруйте самодостатній звіт для Teams і перевірте решту файлів після коміту.

Windows PowerShell:

```powershell
uv run learning-project prepare-report .\reports\lab04\REPORT.md
git status --short
```

Linux і macOS:

```bash
uv run learning-project prepare-report reports/lab04/REPORT.md
git status --short
```

Не редагуйте й не доповнюйте закомічені свідчення після остаточної перевірки. Після остаточного коміту можуть бути згенеровані лише `reports/lab04/verification-report.json`, `reports/lab04/screenshots/06-final-verification.png` і `reports/lab04/submission/REPORT.md`.

## Фінальна перевірка

Завершена робота готова до демонстрації лише тоді, коли публічні тести й доменна перевірка успішні, завершений вихідний звіт містить усі шість посилань на контрольні точки, точний HEAD гілки успішно проходить остаточну перевірку, а три файли для подання після коміту існують без зміни закомічених свідчень.

### Перевірка гілки на GitHub перед поданням

Після передбаченого вище надсилання гілки перевірте її у своєму форку перед поданням у Teams. Замініть `STUDENT-ID` своїм ідентифікатором. Виконайте команди по черзі. Перші дві мають показати ваш форк як `origin` для отримання й надсилання змін та поточну гілку `lab04/STUDENT-ID`.

```text
git remote -v
git branch --show-current
git ls-remote --exit-code origin refs/heads/lab04/STUDENT-ID
```

Хеш із останньої команди має збігатися з повним хешем остаточного коміту в результаті перевірки. Якщо гілку не знайдено, команда завершилася помилкою або хеш не збігається, не подавайте роботу, доки не усунете розбіжність. Не використовуйте примусове надсилання.

## Артефакти для подання

Див. [LABORATORY_STANDING_RULES.md](../../LABORATORY_STANDING_RULES.md) щодо постійних правил подання робіт.

Подайте як окремі вкладення Microsoft Teams рівно ці три файли:

- `reports/lab04/submission/REPORT.md`;
- `reports/lab04/verification-report.json`;
- `reports/lab04/screenshots/06-final-verification.png`.

Згенерований звіт для подання містить шість вбудованих зображень контрольних точок. Машинні свідчення та вихідний `reports/lab04/REPORT.md` залишаються в перевіреному коміті Git і не є додатковими вкладеннями Teams. Не пишіть окремого супровідного повідомлення Microsoft Teams і не заповнюйте текстове поле завдання.

## Контрольні запитання

1. Чому правило межі `sentence-pair-v1` задовольняє підставу для судження про релевантність обох випадків для оцінювання, тоді як жоден окремий фрагмент джерела з `fixed-72-v1` цього не робить?
2. Що фіксує маніфест індексу і чому підготовка векторного індексу не уповноважує внесення змін до канонічної колекції знань?
3. Чому `precision@1` є невизначеним, а не нулем, коли конфігурація інформаційного пошуку не повертає жодної одиниці інформаційного пошуку в певному випадку для оцінювання?
4. Коли ранжований кандидатний вихід порожній, чому розглянута релевантна одиниця інформаційного пошуку в очікуваному результаті, призначеному лише для оцінювача, залишається в знаменнику `recall@1`, тоді як порожній вихід не додає жодної оціненої поверненої одиниці інформаційного пошуку до знаменника `precision@1` за правилом агрегації?
5. Якою є межа зафіксованого рішення щодо конфігурації і які твердження це рішення не уповноважує?

## Необов’язкове розширення

Повторіть кроки студента 1–3 у новому каталозі `reports/lab04-fixed72`, відповідно змінюючи кожен аргумент `--report-dir`.

- У кроці студента 3 установіть `--chunking-configuration-id fixed-72-v1` і оновіть `--rationale`, щоб обґрунтувати цей вибір.
- Виконайте кроки студента 5–8 для `reports/lab04-fixed72`, завершіть перевірку Stage C2 і порівняйте отримані ранжовані кандидатні виходи із запуском `sentence-pair-v1`.
- Поясніть, як вибір правила межі змінює множину одиниць інформаційного пошуку та чому надані очікувані результати, призначені лише для оцінювача, для `sentence-pair-v1` не можуть оцінювати виходи `fixed-72-v1`.

Зупиніться перед кроком студента 9, якщо окремо розглянуті випадки для оцінювання та їхні очікувані результати, призначені лише для оцінювача, не оголошують `fixed-72-v1` як визначення одиниці інформаційного пошуку цих випадків. У цій точці зупинки не:

- фіксуйте суджень про релевантність;
- обчислюйте метрик інформаційного пошуку;
- фіксуйте рішення щодо конфігурації;
- виконуйте перевірку Stage C3.
