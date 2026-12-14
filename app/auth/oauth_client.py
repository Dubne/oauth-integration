from urllib.parse import urlencode
from .models import OAuthConnection, OAuthTokenResponse

class OAuthClient:
    def __init__(self, http_client, config):
        self.http_client=http_client
        self.config=config

    def build_authorization_url(self, code_challenge:str, state:str)->str:
        scopes = self.config.scopes
        client_id = self.config.client_id
        redirect_uri = self.config.redirect_uri
        authorization_url = self.config.authorization_url

        params = {
            "client_id": client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": " ".join(scopes),
            "state": state,
            "code_challenge": code_challenge,
            "code_challenge_method": "S256",
            "access_type": "offline",
        }

        query_string = urlencode(params)

        final_url = f"{authorization_url}?{query_string}"

        return final_url

    async def exchange_code(self, code:str, code_verifier: str):

        payload = {
                "code":code,
                "client_id": self.config.client_id,
                "redirect_uri":self.config.redirect_uri,
                "code_verifier": code_verifier,
                "grant_type": "authorization_code",
        }
        if self.config.client_secret:
            payload["client_secret"] = self.config.client_secret
        response = await self.http_client.post(
                self.config.token_url,
                data=payload
                )
        response.raise_for_status()

        tokens = OAuthTokenResponse.model_validate(response.json())
        return tokens

    async def refresh_access_token(self, refresh_token: str):
        payload = {
            "client_id": self.config.client_id,
            "refresh_token": refresh_token,
            "grant_type": "refresh_token"
        }
        if self.config.client_secret:
            payload["client_secret"] = self.config.client_secret
        response = await self.http_client.post(
            self.config.token_url,
            data=payload
        )

        response.raise_for_status()

        tokens = OAuthTokenResponse.model_validate(response.json())
        return tokens

    async def revoke_token(self, token:str):
        payload = {
            "token": token
        }

        response = await self.http_client.post(
            self.config.revoke_url,
            data=payload,
        )

        response.raise_for_status()







        


