import grpc

from kirt08_contracts.theater import theater_pb2_grpc, theater_pb2

from src.screening.domain.repositories import TheaterRepository

from src.screening.infrastructure.grpc.theater_mapper import TheaterMapper


class TheaterAdapter(TheaterRepository):
    def __init__(self, host: str):
        self._channel = grpc.aio.insecure_channel(host)
        self._stub = theater_pb2_grpc.TheaterServiceStub(self._channel)
    
    async def find_by_id(self, id: str):
        request = theater_pb2.GetTheaterRequest(id = id)
        response = await self._stub.GetTheater(request)
        return TheaterMapper.grpc_to_entity(grpc_response = response)
    