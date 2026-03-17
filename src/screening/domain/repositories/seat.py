from typing import Protocol

from src.screening.domain.entities.seat import SeatType


class SeatRepository(Protocol):
    async def list_seat_types(
        self,
        hall_id: str,
        screening_id: str
    ) -> list[SeatType]:
        ...