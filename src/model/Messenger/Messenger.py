import asyncio
from abc import ABC, abstractmethod

class Messenger(ABC):

    @abstractmethod
    async def send_message(self, message: str) -> any:
        pass
        
    