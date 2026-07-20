import json
import os

default_path = './progress.json'
pivot_progress = 50000

class ProgressManager:
    def __init__(self, path : str = None, pivot_id : int = None, progress_id : int = None):
        self.path = path if path is not None else default_path
        self.pivot_id = pivot_id if pivot_id is not None else pivot_progress
        self.progress_id = progress_id if progress_id is not None else 0
        self.load_progress()
        

    def create_progress_file(self) -> None:
        with open(self.path, 'w') as file:
            json.dump({"pivot_id": self.pivot_id, "progress_id": self.progress_id}, file)

    def load_progress(self) -> int:
        if not os.path.exists(self.path):
            self.create_progress_file()


        with open(self.path, 'r') as file:
            try:
                data = json.load(file)
                self.pivot_id = int(data.get("pivot_id", self.pivot_id))
                self.progress_id = int(data.get("progress_id", 0))
                return self.progress_id
            except json.JSONDecodeError:
                self.progress_id = 0
                self.create_progress_file()

    def save_progress(self) -> None:
        with open(self.path, "w") as file:
            json.dump(
                {
                    "pivot_id": int(self.pivot_id),
                    "progress_id": int(self.progress_id)
                },
                file,
                indent=4
            )

    def get_progress_id(self) -> int:
        return self.progress_id

    def increment_progress(self, increment=1) -> None:
        self.progress_id += increment
        self.save_progress()
    
    def reset(self) -> None:
        self.progress_id = 0
        self.save_progress()

    @property
    def get_current_id(self) -> int:
        return self.pivot_id + self.progress_id