# triage-queue

Cola de triaje por consola, en memoria y sin dependencias externas.
Requiere Python 3.9 o posterior.

Ejecuta `python main.py` para abrir el menú. El nivel 1 es el de mayor
prioridad; los pacientes del mismo nivel se llaman en orden de registro.

Ejecuta `python -m unittest -v test_triage` para correr las pruebas.
Consulta [DESIGN.md](./DESIGN.md) para ver las decisiones de diseño.