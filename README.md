# Парадигмы и конструкции языков программирования

Лабораторные работы и домашнее задание, 2026 год. В каждой папке есть отчёт в формате Word.

| Работа | Тема | Запуск из корня проекта |
| --- | --- | --- |
| [№ 1](lab1/) | Биквадратное уравнение | `python lab1/procedural.py 1 -5 4` |
| [№ 2](lab2/) | Геометрические фигуры | `python lab2/main.py` |
| [№ 3–4](lab34/) | Обработка вакансий | `python lab34/lab_python_fp/process_data.py` |
| [№ 5](lab5/) | Модульные тесты и BDD | `python -m pytest lab5 -v` |
| [№ 6](lab6/) | Фабричный метод | `python -m pytest lab6 -v` |
| [№ 7](lab7/) | Telegram-бот | `python lab7/bot.py` |
| [ДЗ](homework/) | Калькулятор среднего балла | `node homework/grades.js 5 4 3` |

## Подготовка

Для лабораторных работ используется Python 3.13, для домашнего задания — Node.js. В командной строке Windows из корня проекта выполните

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Перед запуском № 3–4 выполните `python lab34/download_data.py`. Скрипт скачает [набор вакансий курса](https://github.com/ugapanyuk/BKIT_2021/blob/main/notebooks/fp/files/data_light.json). Зарплаты в примере генерируются случайно.

В № 7 по умолчанию запускается локальный пример. Для подключения к Telegram выполните `python lab7/bot.py --live` и введите токен при запросе. Не сохраняйте токен в репозитории.
