from uuid import UUID, uuid4
from typing import Annotated, Optional
from datetime import datetime

from pydantic import BaseModel, Field
from beanie import Document, Indexed, before_event, Insert, Update, SaveChanges, Replace


class TimestampMixin(BaseModel):
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None

    @before_event(Insert)
    def set_created_at(self):
        self.created_at = datetime.now()

    @before_event(Update, SaveChanges, Replace)
    def set_updated_at(self):
        self.updated_at = datetime.now()


class ScreeningSchema(TimestampMixin, Document):
    id: UUID = Field(default_factory=uuid4, alias="_id")

    start_at: datetime
    end_at: datetime

    movie_id: Annotated[str, Indexed()]
    hall_id: Annotated[str, Indexed()]

    class Settings:
        name = "screenings"
