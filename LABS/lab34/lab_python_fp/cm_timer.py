from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        print(f"time: {perf_counter() - self.start:.5f}")


@contextmanager
def cm_timer_2():
    start = perf_counter()
    try:
        yield
    finally:
        print(f"time: {perf_counter() - start:.5f}")


if __name__ == "__main__":
    for timer in (cm_timer_1(), cm_timer_2()):
        with timer:
            sleep(0.01)
