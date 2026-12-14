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



