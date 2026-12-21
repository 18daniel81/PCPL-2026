# Парадигмы и конструкции языков программирования

Лабораторные работы и ДЗ содержат отчёты Word, рубежные контроли — PDF.

| Работа | Тема | Запуск из корня проекта |
| --- | --- | --- |
| [№ 1](LABS/lab1/) | Биквадратное уравнение | `python LABS/lab1/procedural.py 1 -5 4` |
| [№ 2](LABS/lab2/) | Геометрические фигуры | `python LABS/lab2/main.py` |
| [№ 3–4](LABS/lab34/) | Обработка вакансий | `python LABS/lab34/lab_python_fp/process_data.py` |
| [№ 5](LABS/lab5/) | Модульные тесты и BDD | `python -m pytest lab5 -v` |
| [№ 6](LABS/lab6/) | Фабричный метод | `python -m pytest lab6 -v` |
| [№ 7](LABS/lab7/) | Telegram-бот | `python LABS/lab7/bot.py` |
| [ДЗ](homework/) | Калькулятор среднего балла | `node homework/grades.js 5 4 3` |

## Подготовка

Для лабораторных работ используется Python 3.13, для домашнего задания — Node.js. В командной строке Windows из корня проекта выполните

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Перед запуском № 3–4 выполните `python LABS/lab34/download_data.py`. Скрипт скачает [набор вакансий курса](https://github.com/ugapanyuk/BKIT_2021/blob/main/notebooks/fp/files/data_light.json). Зарплаты в примере генерируются случайно.

В № 7 по умолчанию запускается локальный пример. Для подключения к Telegram выполните `python LABS/lab7/bot.py --live` и введите токен при запросе. Не сохраняйте токен в репозитории.


## Рубежные контроли · Е4

Компьютер и дисплейный класс. Е1 группирует компьютеры по месту установки, Е2 сравнивает средний объём ОЗУ, Е3 показывает доступ к компьютерам на букву «А» из разных аудиторий.

- [РК1](RK/RK1/) — `python RK/RK1/rk1.py`
- [РК2](RK/RK2/) — `python RK/RK2/rk2.py`
- Три теста — `python -m unittest discover -s RK/RK2 -v`

[Условия обеих работ](https://github.com/ugapanyuk/courses_current/tree/main/python/rk/pcpl)
