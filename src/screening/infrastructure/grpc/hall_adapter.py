import grpc
from kirt08_contracts.hall import hall_pb2_grpc, hall_pb2

from src.screening.domain.repositories import HallRepository

from src.screening.infrastructure.grpc.hall_mapper import HallMapper


class HallAdapter(HallRepository):
    def __init__(self, host: str):
        self._channel = grpc.aio.insecure_channel(host)
        self._stub = hall_pb2_grpc.HallServiceStub(self._channel)

    async def find_by_id(self, id):
        request = hall_pb2.GetHallRequest(id = id)
        response = await self._stub.GetHall(request)
        return HallMapper.grpc_to_entity(hall = response.hall)
    
    async def list_by_theater(self, theater_id):
        request = hall_pb2.ListHallsRequest(theater_id = theater_id)
        response = await self._stub.ListHallsByTheater(request)
        return [HallMapper.grpc_to_entity(hall = hall) for hall in response.halls]