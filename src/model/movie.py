from src.model.Show import Show
class Movie(Show):
    def __init__(self,original_id:str, alfaNumeric_id: str, title: str, description: str, poster_horizontal_url: str, poster_vertical_url: str, video_url: str, subtitules_url: str = None, categorys: list = None):
        super().__init__(original_id,alfaNumeric_id, title, description, poster_horizontal_url, poster_vertical_url, categorys)
        self._video_url = video_url
        self._subtitules_url = subtitules_url
       

   
    def get_stream_url(self) -> str:
        return  self._video_url

    @property
    def subtitules_url(self) -> str:
        return self._subtitules_url
    
    