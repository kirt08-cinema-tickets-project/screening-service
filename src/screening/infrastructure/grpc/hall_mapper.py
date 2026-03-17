from kirt08_contracts.hall import hall_pb2
from src.screening.domain.entities.hall import Hall


class HallMapper:
    @classmethod
    def grpc_to_entity(cls, hall: hall_pb2.Hall):
        return Hall(
            id = hall.id,
            name = hall.name,
            theater_id = hall.theater_id 
        )
