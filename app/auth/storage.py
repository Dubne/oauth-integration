from models import OAuthConnection
from uuid import UUID

class TokenStorage:
    def __init__(self):
        self.connections = {}

    async def save(self, connection: OAuthConnection):
        self.connections[(connection.user_id, connection.provider)] = connection


    async def get(self, user_id: UUID, provider: str) -> OAuthConnection | None:
        return self.connections.get((user_id, provider))

    async def update(self, connection: OAuthConnection):
        self.save(connection=connection)

    async def delete(self,user_id: UUID,provider: str):
        self.connections.pop((user_id, provider), None)