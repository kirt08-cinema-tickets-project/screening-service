from typing import Protocol
from datetime import datetime

from src.screening.domain.entities import ScreeningEntity


class ScreeningRepository(Protocol):
    async def find_by_id(self, id: str) -> ScreeningEntity: 
        ...

    async def find_overlap(
        self, 
        hall_id: str,
        start_at: datetime,
        end_at: datetime
    ) -> ScreeningEntity | None:
        ...

    async def create(self, screening: ScreeningEntity) -> ScreeningEntity:
        ...

    async def find_by_date_range(self, day_start: datetime, day_end: datetime, hall_ids: list[str] | None = None) -> list[ScreeningEntity]:
        ...
    
    async def find_many_by_movie(
        self,
        movie_id: str,
        day_start: datetime | None = None,
        day_end: datetime | None = None
    ) -> list[ScreeningEntity]:
        ...