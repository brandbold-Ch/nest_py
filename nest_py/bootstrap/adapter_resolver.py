from nestpy_protocols import frameworkprotocols
from nestpy_protocols.webprotocols import http
import importlib


class AdapterResolver:
    
    def __init__(self) -> None:
        pass
    
    def resolve_adapter(self, prefix_name: str):
        return importlib.import_module(f"{prefix_name}_adapter")


adapter = AdapterResolver()

print(adapter.resolve_adapter("fastapi").FastAPIAdapter())
