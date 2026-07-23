import time

class ListenerTime:
    def __init__(self, max_duration_seconds: float | None):
        self._max_time = max_duration_seconds
        self._star_time = time.monotonic()

    def tiempo_agotado(self) -> bool:
        if self._max_time is None:
            return False
        return (time.monotonic() - self._star_time) >= self._max_time