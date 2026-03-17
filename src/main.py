import asyncio
import logging

from src.screening.application.create_usecase import CreateScreeningUsecase
from src.screening.application.get_screening_usecase import GetScreeningUsecase
from src.screening.application.get_screenings_usecase import GetScreeningsUsecase
from src.screening.application.get_by_movie_usecase import GetScreeningsByMovieUsecase

from src.screening.infrastructure.config import settings

from src.screening.infrastructure.db import init_mongo
from src.screening.infrastructure.db.repository.screening_mongo import ScreeningMongoRepository

from src.screening.infrastructure.grpc.hall_adapter import HallAdapter
from src.screening.infrastructure.grpc.seat_adapter import SeatAdapter
from src.screening.infrastructure.grpc.movie_adapter import MovieAdapter
from src.screening.infrastructure.grpc.theater_adapter import TheaterAdapter

from src.screening.interfaces import serve
from src.screening.interfaces.screening_controller import ScreeningGrpcController


logging.basicConfig(
        format=settings.logger.format, 
        level=settings.logger.log_level   
    )

async def main():
    # MONGO
    await init_mongo()
    screening_repo = ScreeningMongoRepository()

    # GRPC CLIENTS utils
    theater_url = hall_url = seat_url = settings.grpc.theater.host + ":" + settings.grpc.theater.port
    movie_url = settings.grpc.movie.host + ":" + settings.grpc.movie.port

    theater_repo = TheaterAdapter(theater_url)
    hall_repo = HallAdapter(hall_url)
    seat_repo = SeatAdapter(seat_url)
    movie_repo = MovieAdapter(movie_url)

    # USECASES
    screening_create_us = CreateScreeningUsecase(
        screening_repo = screening_repo,
        hall_repo = hall_repo
    )

    screening_get_us = GetScreeningUsecase(
        screening_repo = screening_repo,
        theater_repo = theater_repo,
        hall_repo = hall_repo,
        movie_repo = movie_repo,
        seat_repo = seat_repo
    )

    screening_list_us = GetScreeningsUsecase(
        screening_repo = screening_repo,
        theater_repo = theater_repo,
        hall_repo = hall_repo,
        movie_repo = movie_repo,
        seat_repo = seat_repo
    )

    screening_get_by_movie_us = GetScreeningsByMovieUsecase(
        screening_repo = screening_repo,
        theater_repo = theater_repo,
        hall_repo = hall_repo,
        seat_repo = seat_repo
    )

    # Controller
    screening_controller = ScreeningGrpcController(
        create_us = screening_create_us,
        get_us = screening_get_us,
        list_us = screening_list_us,
        get_by_movie_us = screening_get_by_movie_us
    )

    await serve(
        screening_controller = screening_controller
    )


if __name__ == "__main__":
    asyncio.run(main())