from uuid import UUID
from .oauth_client import OAuthClient
from .storage import TokenStorage
from .exceptions import ConnectionNotFoundError, RefreshTokenMissingError
import datetime
from datetime import timedelta, timezone

class TokenManager:
    def __init__(self, oauth_client: OAuthClient, storage: TokenStorage):
        self.oauth_client = oauth_client
        self.storage = storage

    async def get_access_token(
        self,
        user_id: UUID,
        provider: str
    ) -> str:
        connection = self.storage.get(user_id, provider)
        if connection is None:
            raise ConnectionNotFoundError(
                "OAuth connection not found"
            )

        if connection.expires_at <= datetime.now(timezone.utc) + timedelta(seconds=60):

            if connection.refresh_token is None:
                raise RefreshTokenMissingError("Refresh token is not found")
            else: 
                tokens = await self.oauth_client.refresh_access_token(connection.refresh_token)

                connection.access_token = tokens.access_token
                connection.refresh_token = tokens.refresh_token or connection.refresh_token
                connection.expires_at = (
                    datetime.now(timezone.utc) + timedelta(seconds=tokens.expires_in)
                )
                self.storage.update(connection)
        return connection.access_token
        

        