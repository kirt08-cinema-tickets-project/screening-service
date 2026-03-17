from src.screening.domain.entities import ScreeningDBEntity, ScreeningEntity

from src.screening.infrastructure.db.shemas import ScreeningSchema


class ScreeningMapper:
    @classmethod
    def to_shema(cls, data: ScreeningEntity) -> ScreeningSchema:
        return ScreeningSchema(
            hall_id = data.hall_id,
            movie_id = data.movie_id,
            start_at = data.start_at,
            end_at = data.end_at
        )
    
    @classmethod
    def to_entity(cls, data: ScreeningSchema) -> ScreeningDBEntity:
        return ScreeningDBEntity(
            id = str(data.id),
            hall_id = data.hall_id,
            movie_id = data.movie_id,
            start_at = data.start_at,
            end_at = data.end_at
        )
