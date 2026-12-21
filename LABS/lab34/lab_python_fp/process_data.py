import re
import json
import sys
from pathlib import Path

if __package__:
    from .field import field
    from .unique import Unique
    from .gen_random import gen_random
    from .print_result import print_result
    from .cm_timer import cm_timer_1
else:
    from field import field
    from unique import Unique
    from gen_random import gen_random
    from print_result import print_result
    from cm_timer import cm_timer_1


@print_result
def f1(rows):
    return sorted(Unique(field(rows, "job-name"), ignore_case=True),
                  key=str.casefold)


@print_result
def f2(names):
    return list(filter(lambda s: re.match(r"^программист\b", s, re.I), names))


@print_result
def f3(names):
    return list(map(lambda s: s + " с опытом Python", names))


@print_result
def f4(names):
    pay = gen_random(len(names), 100000, 200000)
    return [f"{s}, зарплата {n} руб." for s, n in zip(names, pay)]


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[1] / "data_light.json"
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    rows = json.loads(path.read_text(encoding="utf-8-sig"))
    with cm_timer_1():
        f4(f3(f2(f1(rows))))
