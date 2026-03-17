from dataclasses import dataclass


@dataclass
class Movie:
    id: str
    title: str
    slug: str
    poster: str
    banner: str
    duration: int