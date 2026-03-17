import grpc
from kirt08_contracts.seats import seats_pb2_grpc, seats_pb2

from src.screening.domain.repositories import SeatRepository
from src.screening.domain.entities.seat import SeatType


class SeatAdapter(SeatRepository):
    def __init__(self, host: str):
        self._channel = grpc.aio.insecure_channel(host)
        self._stub = seats_pb2_grpc.SeatsServiceStub(self._channel)

    async def list_seat_types(self, hall_id, screening_id):
        request = seats_pb2.ListSeatsRequest(
            hall_id = hall_id,
            screening_id = screening_id
        )
        response = await self._stub.ListSeatsByHall(request)

        seen = {}
        for seat in response.seats:
            key = (seat.type, seat.price)
            if key not in seen:
                seen[key] = SeatType(type=seat.type, price=seat.price)

        return list(seen.values())