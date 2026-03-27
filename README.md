# Тестовое задание для компании UTF

Реализован REST API endpoint `GET /api/v1/foods/` на Django, DRF и SQLite для получения категорий меню и вложенного списка блюд.

## Реализованные требования

- возвращаются только те категории, в которых есть хотя бы одно опубликованное блюдо
- внутри категорий возвращаются только блюда с `is_publish=True`
- пустые категории не попадают в ответ
- категории, в которых все блюда скрыты, не попадают в ответ

Также добавлены:

- тестовые данные через management command
- интеграционный API-тест для проверки основной логики эндпойнта

## Инструкция по запуску

```bash
git clone https://github.com/den13boec/utf_django_test
cd utf_django_test
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
```

Генерация тестовых данных:

```bash
python manage.py seed_test_data
```

Запуск сервера:

```bash
python manage.py runserver
```

Открыть endpoint: http://127.0.0.1:8000/api/v1/foods/

Запустить тесты:

```bash
python manage.py test
```
