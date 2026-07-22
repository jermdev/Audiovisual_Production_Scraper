# progress_manager.py
from src.config.database.monogo_conexion import get_progress_collection

class ProgressManager:
    def __init__(self, pivot_id: int = 50000, progress_id: int = 0):
        self.pivot_id = pivot_id
        self.progress_id = progress_id
        self.collection = get_progress_collection()   # colección 'progreso'
        self.load_progress()                 # carga desde DB

    def load_progress(self):
        """Carga los valores desde MongoDB. Si no existe, los crea."""
        doc = self.collection.find_one({"_id": "progreso_actual"})
        if doc:
            self.pivot_id = int(doc.get("pivot_id", self.pivot_id))
            self.progress_id = int(doc.get("progress_id", 0))
        else:
            # No hay documento: se crea con los valores actuales
            self.save_progress()

    def save_progress(self):
        """Guarda (upsert) el progreso actual en MongoDB."""
        self.collection.update_one(
            {"_id": "progreso_actual"},
            {"$set": {
                "pivot_id": self.pivot_id,
                "progress_id": self.progress_id
            }},
            upsert=True
        )

    def get_progress_id(self) -> int:
        return self.progress_id

    def increment_progress(self, increment: int = 1) -> None:
        self.progress_id += increment
        self.save_progress()

    def reset(self) -> None:
        self.progress_id = 0
        self.save_progress()

    @property
    def get_current_id(self) -> int:
        return self.pivot_id + self.progress_id