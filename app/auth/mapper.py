from models import OAuthConnection, OAuthTokenResponse
from uuid import UUID
import datetime 
from datetime import timedelta, timezone

def build_oauth_connection(
    response: OAuthTokenResponse,
    user_id: UUID,
    requested_scopes: list[str],
    provider: str,
)-> OAuthConnection: 
    access_token = response.access_token

    refresh_token = response.refresh_token

    if response.scope is not None:
        scopes = response.scope.split()
    else:
        scopes = requested_scopes

    expires_at = datetime.now(timezone.utc) + timedelta(seconds=response.expires_in)

    return OAuthConnection(
        user_id = user_id,
        access_token=access_token,
        refresh_token=refresh_token,
        expires_at=expires_at,
        scopes=scopes,
        provider=provider
    )

    