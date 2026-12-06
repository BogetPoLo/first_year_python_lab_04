# Лабораторная работа № 4. Алгоритмический мини-пакет

## Иерархия файлов

- `src/`
  - `algo_package/`
    - `__init__.py`
    - `__main__.py`
    - `gcd.py`
    - `all_sorting.py`
    - `struct.py`
    - `random_number_generators.py`
    - `benchmark.py`
    - `errors.py`
  - `queue.json`
- `tests/`
  - `__init__.py`
  - `test_algo_package.py`

### НОД

Итеративный алгоритм:

```bash
python -m algo_package gcd --type-processing iter 48 18
```

Рекурсивный алгоритм:

```bash
python -m algo_package gcd --type-processing rec 48 18
```

Результат обоих вызовов: `6`.

Отрицательные числа:

```bash
python -m algo_package gcd --type-processing rec -- -48 18
```

Результат: `6`.

### Ограничения рекурсии

В Python ограничение по рекурсии примерно 1000 повторений. Можно проверить командой:

```bash
python -c "import sys; print(sys.getrecursionlimit())"
```

### Сортировки

У сортировок поддерживается только тип int, иначе будет ошибка: TypeError

Сортировка выбором:

```bash
python -m algo_package my-sorted --type-sort selection 3 -5 1 1 1 1 -12381673171237861726
```

Сортировка слиянием:

```bash
python -m algo_package my-sorted --type-sort merge 3 -5 1 1 1 1 -12381673171237861726
```

Результат:

```text
-12381673171237861726 -5 1 1 1 1 3
```

### Очередь

Добавление:

```bash
python -m algo_package queue-structures --action add первый
python -m algo_package queue-structures --action add второй
```

Просмотр первого элемента без удаления:

```bash
python -m algo_package queue-structures --action give-item
```

Извлечение первого элемента:

```bash
python -m algo_package queue-structures --action del
```

Количество элементов:

```bash
python -m algo_package queue-structures --action len
```

Проверка наличия элементов:

```bash
python -m algo_package queue-structures --action bool
```

### Генераторы наборов

Случайный:

```bash
python -m algo_package set-generators --type-random-list random 10 67
```

Отсортированный:

```bash
python -m algo_package set-generators --type-random-list sorted 10 67
```

Обратный:

```bash
python -m algo_package set-generators --type-random-list revers 10 67
```

Почти отсортированный:

```bash
python -m algo_package set-generators --type-random-list almost 10 67
```

С большим количеством дубликатов:

```bash
python -m algo_package set-generators --type-random-list duplicates 100 67
```

### Benchmark

```bash
python -m algo_package analyze-sorted-func
```
