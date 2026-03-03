from abc import ABC, abstractmethod
from typing import Any, List

class BaseExtractor(ABC):
    """Abstract base class for all web extractors to implement."""
    
    def __init__(self, module_name: str):
        self.module_name = module_name

    @abstractmethod
    def extract(self, *args, **kwargs) -> List[Any]:
        """Main extraction method. Must be implemented by subclasses."""
        pass
