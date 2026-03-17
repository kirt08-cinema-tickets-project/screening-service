from kirt08_contracts.screening import screening_pb2

from src.screening.domain.entities.screening import ScreeningFullEntity, ScreeningGetByMovie


def ScreeningMapper(data: ScreeningFullEntity):
    return screening_pb2.Screening(
        id = str(data.id),
        start_at = data.start_at.isoformat(),
        end_at = data.end_at.isoformat(),

        theater = screening_pb2.Theater(
            id = str(data.theater.id),
            name = data.theater.name,
            address = data.theater.address
        ),

        hall = screening_pb2.Hall(
            id = str(data.hall.id),
            name = data.hall.name
        ),

        movie = screening_pb2.Movie(
            id = str(data.movie.id),
            title = data.movie.title,
            slug = data.movie.slug,
            duration = data.movie.duration,
            banner = data.movie.banner
        ),

        seat_types = [
            screening_pb2.SeatType(
                type = seat_type.type,
                price = seat_type.price
            )
            for seat_type in data.seat_types
        ]
    )

def ScreeningByMovieMapper(data: ScreeningGetByMovie):
    return screening_pb2.Screening(
        id = str(data.id),
        start_at = data.start_at.isoformat(),
        end_at = data.end_at.isoformat(),

        theater = screening_pb2.Theater(
            id = str(data.theater.id),
            name = data.theater.name,
            address = data.theater.address
        ),

        hall = screening_pb2.Hall(
            id = str(data.hall.id),
            name = data.hall.name
        ),

        seat_types = [
            screening_pb2.SeatType(
                type = seat_type.type,
                price = seat_type.price
            )
            for seat_type in data.seat_types
        ]
    )