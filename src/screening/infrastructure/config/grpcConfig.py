from pydantic import BaseModel


class BaseGRPC(BaseModel):
    host: str = ""
    port: str = ""

class ServerConfig(BaseGRPC):
    ...

class TheaterConfig(BaseGRPC):
    ...

class MovieConfig(BaseGRPC):
    ...

class GrpcConfig(BaseModel):
    server: ServerConfig = ServerConfig()
    theater: TheaterConfig = TheaterConfig()
    movie: MovieConfig = MovieConfig()