class MediaWithOrderID:
    def __init__(self, order_id :str = None, media: str = None):
        self._id = order_id
        self._language = media
    @property
    def order_id(self) -> str:
        return self._id
    @property
    def media(self) -> str:
        return self._language