from src.shared.utils.resolve_day import resolve_day_range

from src.screening.domain.entities import ScreeningGetByMovie
from src.screening.domain.repositories import (
    HallRepository,
    ScreeningRepository,
    TheaterRepository,
    SeatRepository,
)

from src.screening.domain.entities.hall import Hall
from src.screening.domain.entities.theater import Theater


class GetScreeningsByMovieUsecase:
    def __init__(
        self,
        screening_repo: ScreeningRepository,
        theater_repo: TheaterRepository,
        hall_repo: HallRepository,
        seat_repo: SeatRepository
    ):
        self._screening_repo = screening_repo
        self._theater_repo = theater_repo
        self._hall_repo = hall_repo
        self._seat_repo = seat_repo

    async def execute(
        self,
        movie_id: str,
        date: str | None = None,
    ):
        start, end = resolve_day_range(date = date)
        
        screenings = await self._screening_repo.find_many_by_movie(
            movie_id = movie_id,
            day_start = start,
            day_end = end
        )

        if not screenings:
            return []
        
        TheaterCache: dict[str, Theater | None] = {}
        HallCache: dict[str, Hall | None] = {}

        enriched = []
        for screening in screenings:
            hall = await self.__getHallCache(hall_id = screening.hall_id, cache = HallCache)
            if not hall:
                continue

            theater = await self.__getTheaterCache(theater_id = hall.theater_id, cache = TheaterCache)
            if not theater:
                continue

            seat_types = await self._seat_repo.list_seat_types(hall_id = screening.hall_id, screening_id = screening.id)

            enriched.append(
                ScreeningGetByMovie(
                    id = screening.id,
                    start_at = screening.start_at,
                    end_at = screening.end_at,
                    hall = hall,
                    theater = theater,
                    seat_types = seat_types 
                )
            )
        return enriched


    async def __getTheaterCache(self, theater_id: str, cache: dict[str, Theater | None]) -> Theater | None:
        theater = cache.get(theater_id)

        if not theater:
            theater = await self._theater_repo.find_by_id(id = theater_id)

            cache[theater_id] = theater

        return theater
    
    async def __getHallCache(self, hall_id: str, cache: dict[str, Hall | None]) -> Hall | None:
        hall = cache.get(hall_id)

        if not hall:
            hall = await self._hall_repo.find_by_id(id = hall_id)

            cache[hall_id] = hall

        return hall