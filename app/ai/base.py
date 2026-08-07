from abc import ABC
from abc import abstractmethod


class AIProvider(ABC):

    @abstractmethod
    def chat(self, prompt: str):
        pass

    @abstractmethod
    def embeddings(self, text: str):
        pass

    @abstractmethod
    def test_connection(self):
        pass