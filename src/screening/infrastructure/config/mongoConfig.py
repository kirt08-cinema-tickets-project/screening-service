from pydantic import BaseModel, SecretStr


class MongoConfig(BaseModel):
        username: str = ""
        password: SecretStr = ""
        host: str = ""
        port: str = ""

        @property
        def async_url(self):
            # "mongodb://user:pass@host:27017"
            return f"mongodb://{self.username}:{self.password.get_secret_value()}@{self.host}:{self.port}/screening_service_db?authSource=admin"

