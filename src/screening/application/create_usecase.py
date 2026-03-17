import uuid

from src.screening.domain.entities import ScreeningEntity
from src.screening.domain.repositories import ScreeningRepository, HallRepository
from src.screening.domain.exceptions.screening_exceptions import (
    IncorrectScreeningTimeException,
    HallNotFoundException,
    OverlapException,
)


class CreateScreeningUsecase:
    def __init__(
        self, 
        screening_repo: ScreeningRepository,
        hall_repo: HallRepository
    ):
        self._screening_repo = screening_repo
        self._hall_repo = hall_repo

    async def execute(self, data: ScreeningEntity):
        if data.start_at >= data.end_at:
            raise IncorrectScreeningTimeException("end_at must be after start_at")
    
        hall = await self._hall_repo.find_by_id(data.hall_id)

        if not hall:
            raise HallNotFoundException("Hall with such `hall_id` doesn't exist")
        
        overlap = await self._screening_repo.find_overlap(
            hall_id = data.hall_id,
            start_at = data.start_at,
            end_at = data.end_at 
        )

        if overlap:
            raise OverlapException("Screening overlaps another screening")

        await self._screening_repo.create(screening = data)

        return {"ok": True}
