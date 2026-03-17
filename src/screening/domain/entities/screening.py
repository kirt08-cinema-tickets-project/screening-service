from datetime import datetime
from dataclasses import dataclass
from uuid import UUID

from src.screening.domain.entities.hall import Hall
from src.screening.domain.entities.movie import Movie
from src.screening.domain.entities.seat import SeatType
from src.screening.domain.entities.theater import Theater


@dataclass
class ScreeningEntity:
    movie_id: str
    hall_id: str
    start_at: datetime
    end_at: datetime

@dataclass
class ScreeningDBEntity(ScreeningEntity):
    id: UUID

@dataclass
class ScreeningGetByMovie:
    id: UUID
    start_at: datetime
    end_at: datetime
    theater: Theater
    hall: Hall
    seat_types: SeatType

@dataclass
class ScreeningFullEntity:
    id: UUID
    start_at: datetime
    end_at: datetime
    theater: Theater
    hall: Hall
    movie: Movie
    seat_types: SeatType