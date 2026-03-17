from kirt08_contracts.theater import theater_pb2
from src.screening.domain.entities.theater import Theater


class TheaterMapper:
    @classmethod
    def grpc_to_entity(cls, grpc_response: theater_pb2.GetTheaterResponse) -> Theater:
        data: theater_pb2.Theater = grpc_response.theater
        return Theater(
            id = data.id,
            name = data.name,
            address = data.address
        )