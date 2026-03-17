from kirt08_contracts.movie import movie_pb2
from src.screening.domain.entities.movie import Movie


class MovieMapper:
    @classmethod
    def grpc_to_entity(cls, grpc_response: movie_pb2.GetMovieResponse) -> Movie:
        data: movie_pb2.MovieDetails = grpc_response.movie
        return Movie(
            id = data.id,
            title = data.title,
            slug = data.slug,
            poster = data.poster,
            banner = data.banner,
            duration = data.duration 
        )
