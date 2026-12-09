from dataclasses import dataclass
from setup.config import API_KEY # type: ignore

@dataclass
class keys:
    API_KEY: str | None = API_KEY
