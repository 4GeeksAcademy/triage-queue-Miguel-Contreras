from models import Patient
from triage_queue import TriageQueue


MENU = """
1. Añadir un nuevo paciente
2. Llamar al siguiente paciente
3. Ver la cola actual
4. Ver estadísticas de la cola
5. Salir
"""


def add_patient(queue: TriageQueue) -> None:
    name = input("Nombre: ").strip()
    if not name:
        print("El nombre no puede estar vacío.")
        return

    raw_level = input("Nivel de triaje (1–3): ").strip()
    try:
        level = int(raw_level)
    except ValueError:
        print("Introduce un número entero: 1, 2 o 3.")
        return

    try:
        patient = Patient(name, level)
    except ValueError as error:
        print(error)
        return

    queue.enqueue(patient)
    print(f"Paciente añadido: {patient.name} (nivel {patient.triage_level}).")


def call_next_patient(queue: TriageQueue) -> None:
    try:
        patient = queue.dequeue()
    except IndexError as error:
        print(error)
        return
    print(f"Siguiente paciente: {patient.name} (nivel {patient.triage_level}).")


def show_queue(queue: TriageQueue) -> None:
    patients = queue.list_queue()
    if not patients:
        print("No hay pacientes en espera.")
        return
    for position, patient in enumerate(patients, start=1):
        print(f"{position}. {patient.name} (nivel {patient.triage_level})")


def show_stats(queue: TriageQueue) -> None:
    for level, count in queue.stats().items():
        print(f"Nivel {level}: {count}")


def main() -> None:
    queue = TriageQueue()
    actions = {
        "1": add_patient,
        "2": call_next_patient,
        "3": show_queue,
        "4": show_stats,
    }

    try:
        while True:
            print(MENU)
            option = input("Elige una opción: ").strip()
            if option == "5":
                print("Hasta luego.")
                return
            action = actions.get(option)
            if action is None:
                print("Opción inválida. Elige un número del 1 al 5.")
                continue
            action(queue)
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada interrumpida. Saliendo.")
