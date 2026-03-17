from typing import Protocol

from src.screening.domain.entities.movie import Movie


class MovieRepository(Protocol):
    async def find_by_id(self, id: str) -> Movie | None:
        ...