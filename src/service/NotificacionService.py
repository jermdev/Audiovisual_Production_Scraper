from twilio.rest import Client 
from src.config.twilio_setings import AUTH_TOKEN, ACCOUNT_SID
from twilio.base.exceptions import TwilioRestException
import logging

logger = logging.getLogger(__name__)

class NotificacionService:
    def __init__(self):
        self._client = None
        self.__load_credentials()


    def __load_credentials(self):
        self._client = Client(ACCOUNT_SID, AUTH_TOKEN)


    def sendMessage(self ,sender:str, addressee:str ,body: str):
        try:
            result = self._client.messages.create(
                from_=sender,
                to=addressee,
                body=body
            )
            logger.info(f"Mensaje enviado: SID={result.sid}, status={result.status}")
            return result
        except TwilioRestException as e:
            logger.error(f"Error al enviar mensaje: {e.code} - {e.msg}")
            raise
