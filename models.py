from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class Patient:
    name: str
    triage_level: int
    arrived_at: datetime = field(default_factory=datetime.now, init=False)

    def __post_init__(self) -> None:
        if type(self.triage_level) is not int or self.triage_level not in (1, 2, 3):
            raise ValueError("El nivel de triaje debe ser 1, 2 o 3.")
