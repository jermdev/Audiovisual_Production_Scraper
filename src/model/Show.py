from abc import ABC, abstractmethod

class Show(ABC):
    def __init__(self , original_id:str , alfaNumeric_id: str,title: str, description: str, poster_horizontal_url: str, poster_vertical_url: str, categorys: list):
        self._original_id = original_id
        self._alfaNumeric_id = alfaNumeric_id
        self._title = title
        self._description = description
        self._poster_horizontal_url = poster_horizontal_url
        self._poster_vertical_url = poster_vertical_url
        self._categorys = categorys if categorys is not None else []

    @property
    def original_id(self) -> str:
        return self._original_id
    @property
    def alfaNumeric_id(self) -> str:
        return self._alfaNumeric_id
    @property
    def title(self) -> str:
        return self._title
    @property
    def description(self) -> str:
        return self._description
    @property
    def poster_horizontal_url(self) -> str:
        return self._poster_horizontal_url
    @property
    def poster_vertical_url(self) -> str:
        return self._poster_vertical_url
    @property
    def categorys(self) -> list:
        return self._categorys
    
    @abstractmethod
    def get_stream_url(self) -> str:
        pass