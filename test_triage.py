import unittest

from models import Patient
from triage_queue import TriageQueue


class TriageQueueTests(unittest.TestCase):
    def setUp(self) -> None:
        self.queue = TriageQueue()

    def test_priority_between_levels(self) -> None:
        low = Patient("Leve", 3)
        medium = Patient("Urgente", 2)
        high = Patient("Crítico", 1)
        for patient in (low, medium, high):
            self.queue.enqueue(patient)

        self.assertIs(self.queue.dequeue(), high)
        self.assertIs(self.queue.dequeue(), medium)
        self.assertIs(self.queue.dequeue(), low)

    def test_fifo_within_the_same_level(self) -> None:
        second = Patient("Segundo en registrarse", 2)
        first = Patient("Primero en registrarse", 2)
        self.queue.enqueue(first)
        self.queue.enqueue(second)
        self.queue.enqueue(Patient("Nivel inferior", 3))

        self.assertIs(self.queue.dequeue(), first)
        third = Patient("Tercero en registrarse", 2)
        self.queue.enqueue(third)
        self.assertIs(self.queue.dequeue(), second)
        self.assertIs(self.queue.dequeue(), third)

    def test_empty_dequeue_and_peek(self) -> None:
        for operation in (self.queue.dequeue, self.queue.peek):
            with self.subTest(operation=operation.__name__):
                with self.assertRaisesRegex(IndexError, "cola de triaje está vacía"):
                    operation()

    def test_list_stats_and_peek_do_not_remove_patients(self) -> None:
        first = Patient("Primero", 2)
        low = Patient("Leve", 3)
        second = Patient("Segundo", 2)
        for patient in (first, low, second):
            self.queue.enqueue(patient)

        self.assertIs(self.queue.peek(), first)
        snapshot = self.queue.list_queue()
        self.assertEqual(snapshot, [first, second, low])
        self.assertEqual(self.queue.stats(), {1: 0, 2: 2, 3: 1})
        snapshot.clear()
        self.assertIs(self.queue.dequeue(), first)
        self.assertEqual(self.queue.list_queue(), [second, low])
        self.assertEqual(self.queue.stats(), {1: 0, 2: 1, 3: 1})


class PatientTests(unittest.TestCase):
    def test_rejects_out_of_range_levels(self) -> None:
        for level in (0, 4):
            with self.subTest(level=level):
                with self.assertRaises(ValueError):
                    Patient("Nombre", level)


if __name__ == "__main__":
    unittest.main()
