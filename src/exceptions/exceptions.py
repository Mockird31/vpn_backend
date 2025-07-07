from fastapi import status

class BaseVPNException(Exception):
    def __init__(self, message: str, status_code: int = status.HTTP_404_NOT_FOUND):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class UserNotExist(BaseVPNException):
    def __init__(self, message: str = "user doesn't exist "):
        self.message = message
        self.status_code = status.HTTP_404_NOT_FOUND
        super().__init__(self.message, self.status_code)

class SubscriptionNotExist(BaseVPNException):
    def __init__(self, message: str = "subscription doesn't exist "):
        self.message = message
        self.status_code = status.HTTP_404_NOT_FOUND
        super().__init__(self.message, self.status_code)


        