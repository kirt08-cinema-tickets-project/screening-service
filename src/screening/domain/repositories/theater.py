from typing import Protocol

from src.screening.domain.entities.theater import Theater


class TheaterRepository(Protocol):
    async def find_by_id(self, id: str) -> Theater | None:
        ...