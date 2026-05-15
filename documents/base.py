from abc import ABC, abstractmethod

class FileManager(ABC):

    @abstractmethod
    def load(self, file_path):
        pass

    @abstractmethod
    def to_json(self):
        pass

    @abstractmethod
    def from_json(self, data):
        pass

    @abstractmethod
    def save(self, file_path):
        pass