from urllib.parse import urlencode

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


        


