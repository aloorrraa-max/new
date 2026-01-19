# base.py
import pandas as pd
from abc import ABC, abstractmethod

class BaseManager(ABC):
    def __init__(self, file_path):
        self._file_path = file_path
        self._df = self._load_data()

    def _load_data(self):
        return pd.read_csv(self._file_path)

    def _save_data(self):
        self._df.to_csv(self._file_path, index=False)

    def show_data(self):
        if self._df.empty:
            print("لا توجد بيانات")
        else:
            print(self._df)

    @abstractmethod
    def add(self):
        pass