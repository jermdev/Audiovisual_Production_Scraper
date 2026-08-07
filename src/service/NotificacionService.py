from twilio.base.exceptions import TwilioRestException
from src.model.Messenger.Messenger import Messenger
import logging

logger = logging.getLogger(__name__)

class NotificacionService :
    def __init__(self, Messenger: Messenger = None):
        self._client = Messenger


    async def sendMessage(self ,body: str):
        try:
            result = await self._client.send_message(message=body)
            logger.info(f"Mensaje enviado: SID={result.sid}, status={result.status}")
            return result
        except TwilioRestException as e:
            logger.error(f"Error al enviar mensaje: {e.code} - {e.msg}")
            raise
