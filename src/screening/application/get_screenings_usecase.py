from src.shared.utils.resolve_day import resolve_day_range

from src.screening.domain.entities import ScreeningFullEntity
from src.screening.domain.repositories import (
    HallRepository,
    ScreeningRepository,
    TheaterRepository,
    MovieRepository,
    SeatRepository,
)

from src.screening.domain.entities.hall import Hall
from src.screening.domain.entities.movie import Movie
from src.screening.domain.entities.theater import Theater


class GetScreeningsUsecase:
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
        theater_id: str | None = None,
        date: str | None = None
    ):
        start, end = resolve_day_range(date = date)
        
        hall_ids = None

        if theater_id:
            halls = await self._hall_repo.list_by_theater(theater_id = theater_id)

            if not halls:
                return []
            
            hall_ids = [h.id for h in halls]
        
        screenings = await self._screening_repo.find_by_date_range(
            day_start = start,
            day_end = end,
            hall_ids = hall_ids
        )

        if not screenings:
            return []
        
        TheaterCache: dict[str, Theater | None] = {}
        HallCache: dict[str, Hall | None] = {}
        MovieCache: dict[str, Movie | None] = {}

        enriched = []
        for screening in screenings:
            hall = await self.__getHallCache(hall_id = screening.hall_id, cache = HallCache)
            if not hall:
                continue

            theater = await self.__getTheaterCache(theater_id = hall.theater_id, cache = TheaterCache)
            if not theater:
                continue

            movie = await self.__getMovieCache(movie_id = screening.movie_id, cache = MovieCache)
            if not movie:
                continue

            seat_types = await self._seat_repo.list_seat_types(hall_id = screening.hall_id, screening_id = screening.id)

            enriched.append(
                ScreeningFullEntity(
                    id = screening.id,
                    start_at = screening.start_at,
                    end_at = screening.end_at,
                    hall = hall,
                    theater = theater,
                    movie = movie,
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
    
    async def __getMovieCache(self, movie_id: str, cache: dict[str, Movie | None]) -> Movie | None:
        movie = cache.get(movie_id)

        if not movie:
            movie = await self._movie_repo.find_by_id(id = movie_id)

            cache[movie_id] = movie

        return movie