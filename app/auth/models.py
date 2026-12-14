from pydantic import BaseModel, Field
from uuid import UUID, uuid4
from datetime import datetime

class OAuthTokenResponse(BaseModel):
    access_token: str
    refresh_token: str | None = None
    scope: str | None = None
    expires_in: int
    token_type: str


class OAuthConnection(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID
    provider:  str
    access_token: str
    refresh_token: str | None = None
    expires_at : datetime
    scopes : list[str] | None = None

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

