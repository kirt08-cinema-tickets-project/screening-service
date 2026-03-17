import grpc
import logging
from kirt08_contracts.screening import screening_pb2_grpc

from src.screening.infrastructure.config import settings

from src.screening.interfaces.screening_controller import ScreeningGrpcController


log = logging.getLogger(__name__)

async def serve(screening_controller: ScreeningGrpcController):
    log.info("Server starting up...")
    server = grpc.aio.server()

    screening_pb2_grpc.add_ScreeningServiceServicer_to_server(
        screening_controller,
        server = server
    )

    server.add_insecure_port(settings.grpc.server.host + ":" + settings.grpc.server.port)
    await server.start()

    log.info("Server successfully started!")

    await server.wait_for_termination()