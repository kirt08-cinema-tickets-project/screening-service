import grpc
from kirt08_contracts.movie import movie_pb2, movie_pb2_grpc

from src.screening.domain.repositories import MovieRepository

from src.screening.infrastructure.grpc.movie_mapper import MovieMapper


class MovieAdapter(MovieRepository):
    def __init__(self, host: str):
        self._channel = grpc.aio.insecure_channel(host)
        self._stub = movie_pb2_grpc.MovieServiceStub(self._channel)

    async def find_by_id(self, id: str):
        request = movie_pb2.GetMovieRequest(id = id)
        response = await self._stub.GetMovie(request)
        return MovieMapper.grpc_to_entity(grpc_response = response)