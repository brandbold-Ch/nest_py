"""Lightweight structures used by the framework's routing/dispatch layer.

This module defines simple typed structures that represent routing
definitions used by the application. These structures are small, immutable
containers that carry a handler (callable) and an associated metadata
dictionary describing route-level options (for example, HTTP method, path,
middleware hints, or other custom attributes used by the framework).

Keep these structures minimal and serializable where possible; they are
primarily used as transport objects between discovery, routing and
controller registration subsystems.
"""

from inspect import Signature
from typing import Callable, Any, List, Optional, Union, Dict
from dataclasses import dataclass
from abc import ABC, abstractmethod
from nestpy_protocols.webprotocols.http import MethodParamsProtocol


class BaseParams(ABC):
    """Abstract marker base for parameter structures.

    Acts as a common ancestor for structured parameter containers used by the
    routing subsystem (for example `ControllerParams` and `RouteParams`).
    This base class provides no runtime behavior; it exists to provide a
    shared static type for APIs that accept parameter objects.
    """


@dataclass
class ControllerParams(BaseParams):
    """Structured parameters for a controller.

    Attributes:
        path: Optional path prefix for the controller. May be a single string
            or a list of strings representing multiple mounts.
        version: Optional integer representing the controller's API version.
    """
    path: Optional[Union[str, List[str]]] = None
    version: Optional[int] = None


@dataclass
class RouteParams(MethodParamsProtocol):
    """Container for route-level structured parameters.

    NOTE: Instances of this type are typically constructed at runtime by the
    framework's route discovery and registration process. Fields and their
    presence may be populated dynamically during application bootstrap.
    Consumers should treat `RouteParams` as an opaque, serializable parameter
    bag and prefer using framework accessors rather than relying on a fixed
    static shape.
    """
    
    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """
        Serialize the route parameters to a dictionary.
        Returns:
            A dictionary representation of the route parameters.
        """
        pass


class RouteDefinition:
    """Definition of a route handler and its associated metadata.

    Attributes:
        handler: A callable that implements the route handling logic. It can
            be any callable accepting arbitrary arguments (framework dispatch
            will adapt parameters as needed).
        metadata: A mapping of arbitrary keys to values conveying additional
            information about the route (HTTP method, path, guards, tags,
            etc.). Consumers should treat this dictionary as opaque and
            document expected keys elsewhere in the codebase.
    """

    handler: Callable[..., Any]
    metadata: Dict[str, Optional[MethodParamsProtocol]]


class ControllerDefinition:
    """Definition of a controller class and its associated metadata.

    Attributes:
        controller_class: The class that implements the controller logic.
            It should contain route handler methods decorated appropriately
            for the framework to discover.
        name: The name of the controller, typically derived from the class
            name.
        metadata: An instance of `ControllerParams` containing structured
            parameters relevant to the controller (path prefix, version, etc.).
        routes: A list of `RouteDefinition` instances representing the routes
            defined within the controller.
    """

    name: str
    controller_class: Any
    metadata: ControllerParams
    routes: List[RouteDefinition]
    deps: Signature
