import os

class BaseConfig:
    SECRET = os.getenv("SECRET", "dev-secret")
    ...

class AnotherConfig(BaseConfig):
    ...

