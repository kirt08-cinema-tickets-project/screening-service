from typing import Protocol

from src.screening.domain.entities.hall import Hall


class HallRepository(Protocol):
    async def find_by_id(self, id: str) -> Hall | None:
        ...

    async def list_by_theater(self, theater_id: str) -> list[Hall]:
        ...