from collections import deque

from models import Patient


class TriageQueue:
    def __init__(self) -> None:
        self._queues: dict[int, deque[Patient]] = {1: deque(), 2: deque(), 3: deque()}

    def enqueue(self, patient: Patient) -> None:
        self._queues[patient.triage_level].append(patient)

    def dequeue(self) -> Patient:
        return self._next_queue().popleft()

    def peek(self) -> Patient:
        return self._next_queue()[0]

    def list_queue(self) -> list[Patient]:
        return [patient for queue in self._queues.values() for patient in queue]

    def stats(self) -> dict[int, int]:
        return {level: len(queue) for level, queue in self._queues.items()}

    def _next_queue(self) -> deque[Patient]:
        for queue in self._queues.values():
            if queue:
                return queue
        raise IndexError("La cola de triaje está vacía.")