import asyncio

from src.screening.domain.entities import ScreeningFullEntity
from src.screening.domain.repositories import (
    HallRepository,
    ScreeningRepository,
    TheaterRepository,
    MovieRepository,
    SeatRepository,
)
from src.screening.domain.exceptions.screening_exceptions import ScreeningNotFoundException


class GetScreeningUsecase:
    def __init__(
        self,
        screening_repo: ScreeningRepository,
        theater_repo: TheaterRepository,
        hall_repo: HallRepository,
        movie_repo: MovieRepository,
        seat_repo: SeatRepository
    ):
        self._screening_repo = screening_repo
        self._theater_repo = theater_repo
        self._hall_repo = hall_repo
        self._movie_repo = movie_repo
        self._seat_repo = seat_repo

    async def execute(
        self,
        id: str
    ):
        screening = await self._screening_repo.find_by_id(id = id)

        if not screening:
            raise ScreeningNotFoundException("Screening not found")
        
        hall, movie = await asyncio.gather(
            self._hall_repo.find_by_id(id = screening.hall_id),
            self._movie_repo.find_by_id(id = screening.movie_id)
        )

        if not hall or not movie:
            return None
        
        theater, seat_types = await asyncio.gather(
            self._theater_repo.find_by_id(id = hall.theater_id),
            self._seat_repo.list_seat_types(hall_id = screening.hall_id, screening_id = screening.id)
        )

        if not theater:
            return None
        
        return ScreeningFullEntity(
            id = screening.id,
            start_at = screening.start_at,
            end_at = screening.end_at,
            hall = hall,
            theater = theater,
            movie = movie,
            seat_types = seat_types 
        )