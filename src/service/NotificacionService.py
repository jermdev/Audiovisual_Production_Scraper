from twilio.base.exceptions import TwilioRestException
from src.model.Messenger.Messenger import Messenger
import logging

logger = logging.getLogger(__name__)

class NotificacionService :
    def __init__(self, Messenger: Messenger = None):
        self._client = Messenger


    async def sendMessage(self, body: str):
        try:
            result = await self._client.send_message(message=body)
            if isinstance(result, dict):
                logger.info(f"Mensaje enviado (Telegram/Dict): ok={result.get('ok')}")
            else:
                sid = getattr(result, "sid", "N/A")
                status = getattr(result, "status", "N/A")
                logger.info(f"Mensaje enviado: SID={sid}, status={status}")
            return result
        except TwilioRestException as e:
            logger.error(f"Error Twilio al enviar mensaje: {e.code} - {e.msg}")
            return None
        except Exception as e:
            logger.error(f"Error general al enviar mensaje: {e}")
            return None
