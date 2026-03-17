from beanie.operators import In

from src.screening.domain.entities import ScreeningEntity
from src.screening.domain.repositories import ScreeningRepository

from src.screening.infrastructure.db.shemas import ScreeningSchema
from src.screening.infrastructure.db.mappers import ScreeningMapper


class ScreeningMongoRepository(ScreeningRepository):
    async def create(self, screening: ScreeningEntity):
        mongo_shema: ScreeningSchema = ScreeningMapper.to_shema(data = screening)
        await mongo_shema.insert()
        return ScreeningMapper.to_entity(data = mongo_shema)
    
    async def find_overlap(self, hall_id, start_at, end_at):
        doc = await ScreeningSchema.find_one(
            ScreeningSchema.hall_id == hall_id,
            ScreeningSchema.start_at < end_at,
            ScreeningSchema.end_at > start_at
        )
        return ScreeningMapper.to_entity(data = doc) if doc else None
    
    async def find_by_id(self, id):
        doc = await ScreeningSchema.get(document_id = id)
        return ScreeningMapper.to_entity(data = doc)
    
    async def find_by_date_range(self, day_start, day_end, hall_ids = None):
        filters = [
            ScreeningSchema.start_at >= day_start,
            ScreeningSchema.end_at < day_end
        ]

        if hall_ids:
            filters.append(
                In(ScreeningSchema.hall_id, hall_ids)
            )

        docs = (
            await ScreeningSchema.find(*filters)
            .sort(ScreeningSchema.start_at)
            .to_list()
        )

        return [ScreeningMapper.to_entity(doc) for doc in docs]
    
    async def find_many_by_movie(self, movie_id, day_start = None, day_end = None):
        filters = [
            ScreeningSchema.movie_id == movie_id
        ]

        if day_start and day_end:
            filters.extend(
                [
                    ScreeningSchema.start_at >= day_start,
                    ScreeningSchema.end_at < day_end
                ]
            )
        docs = (
            await ScreeningSchema.find(*filters)
            .sort(ScreeningSchema.start_at)
            .to_list()
        )
        return [ScreeningMapper.to_entity(doc) for doc in docs]