class Movie:
    def __init__(self, original_id:str, alfaNumeric_id: str, title: str, description: str, poster_horizontal_url: str, poster_vertical_url: str, video_url: str, subtitules_url: str = None, categorys: list = None):
        self._title = title
        self._description = description
        self._poster_Horizontal_url = poster_horizontal_url
        self._poster_Vertical_url = poster_vertical_url
        self._video_url = video_url
        self._subtitules_url = subtitules_url
        self._categorys = categorys if categorys is not None else []
        self._original_id = original_id
        self._alfaNumeric_id = alfaNumeric_id  # Este es el ID alfanumérico que se obtiene de la URL, si lo necesitas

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
        return self._poster_Horizontal_url
    @property
    def poster_vertical_url(self) -> str:
        return self._poster_Vertical_url
    @property
    def video_url(self) -> str:
        return self._video_url
    @property
    def subtitules_url(self) -> str:
        return self._subtitules_url
    @property
    def categorys(self) -> list:
        return self._categorys
    