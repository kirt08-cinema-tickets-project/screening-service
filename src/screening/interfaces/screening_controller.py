import grpc
from kirt08_contracts.screening import screening_pb2, screening_pb2_grpc

from src.shared.utils.to_datetime import to_datetime

from src.screening.domain.entities import ScreeningEntity
from src.screening.domain.exceptions.screening_exceptions import (
    OverlapException,
    HallNotFoundException,
    IncorrectScreeningTimeException,
    ScreeningNotFoundException
)

from src.screening.application.create_usecase import CreateScreeningUsecase
from src.screening.application.get_screening_usecase import GetScreeningUsecase
from src.screening.application.get_screenings_usecase import GetScreeningsUsecase
from src.screening.application.get_by_movie_usecase import GetScreeningsByMovieUsecase

from src.screening.interfaces.mapper import ScreeningMapper, ScreeningByMovieMapper


class ScreeningGrpcController(screening_pb2_grpc.ScreeningServiceServicer):
    def __init__(
        self,
        create_us: CreateScreeningUsecase,
        get_us: GetScreeningUsecase,
        list_us: GetScreeningsUsecase,
        get_by_movie_us: GetScreeningsByMovieUsecase
    ):
        self._create_us = create_us
        self._get_us = get_us
        self._list_us = list_us
        self._get_by_movie_us = get_by_movie_us

    async def CreateScreening(self, request, context):
        try:
            screening = await self._create_us.execute(
                data = ScreeningEntity(
                    movie_id = request.movie_id,
                    hall_id = request.hall_id,
                    start_at = to_datetime(request.start_at),
                    end_at = to_datetime(request.end_at)
                )
            ) 
        except IncorrectScreeningTimeException as e:
            await context.abort(grpc.StatusCode.INVALID_ARGUMENT, str(e))
        except HallNotFoundException as e:
            await context.abort(grpc.StatusCode.NOT_FOUND, str(e))
        except OverlapException as e:
            await context.abort(grpc.StatusCode.ALREADY_EXISTS, str(e))
        
        response = screening_pb2.CreateScreeningResponse(ok = screening.get("ok"))
        return response
    
    async def GetScreening(self, request, context):
        try:
            screening = await self._get_us.execute(
                id = request.id
            )
        except ScreeningNotFoundException as e:
            await context.abort(grpc.StatusCode.NOT_FOUND, str(e))

        grpc_response =  screening_pb2.GetScreeningResponse(
            screening = ScreeningMapper(data = screening)
        )
        return grpc_response

    async def GetScreenings(self, request, context):
        screenings = await self._list_us.execute(
            theater_id = request.theater_id,
            date = to_datetime(request.date)
        )
        grpc_response = screening_pb2.GetScreeningsResponse(
            screenings = [ScreeningMapper(data = screening) for screening in screenings]
        )
        return grpc_response
    
    async def GetScreeningsByMovie(self, request, context):
        screenings = await self._get_by_movie_us.execute(
            movie_id = request.movie_id,
            date = to_datetime(request.date)
        )
        grpc_response = screening_pb2.GetScreeningsResponse(
            screenings = [ScreeningByMovieMapper(data = screening) for screening in screenings]
        )
        return grpc_response