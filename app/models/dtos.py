from dataclasses import dataclass
from fastapi import HTTPException


@dataclass
class RegisterDTO:
    username: str
    email: str
    password: str

    def __post_init__(self):
        self.username = self.username.strip()
        self.email = self.email.strip()
        self.password = self.password.strip()

        if not self.username:
            raise HTTPException(401, "Can't leave a blank username")

        if not self.email:
            raise HTTPException(401, "Can't leave a blank email")

        if len(self.password) < 8:
            raise HTTPException(403, "Password must be longer than 8 characters")

        if not self.email.endswith("@gmail.com"):
            raise HTTPException(403, "Email must be a valid Gmail address")


@dataclass
class LoginDTO:
    username:str
    password:str

    def __post_init__(self):
        self.username = self.username.strip()
        self.password = self.password.strip()

        if not self.username:
            raise HTTPException(401, "Can't leave a blank username")

        if len(self.password) < 8:
            raise HTTPException(401, "Password must be longer than 8 characters")