
class ConnectionNotFoundError(Exception):
    pass

class OAuthError(Exception):
    pass

class RefreshTokenMissingError(OAuthError):
    pass