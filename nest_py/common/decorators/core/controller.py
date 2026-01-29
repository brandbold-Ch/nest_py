"""Controller decorator helper.

This module provides a `controller` decorator used to register controller
classes with the global application context. The decorator collects any
function-level route metadata attached to a class's handlers (via
`MetadataKeys.ROUTE_METADATA`), converts them into `RouteDefinition` objects,
removes the inline metadata from the handlers and registers the controller
and its routes in the `NestPyApplicationContext`.
"""

from typing import Callable, Type, TypeVar, Union, List, Optional, cast
from nest_py.core import NestPyApplicationContext, Reflect
from nest_py.core.constants import MetadataKeys
from nest_py.core.datastructures import RouteDefinition, ControllerDefinition, ControllerParams


ctx_app = NestPyApplicationContext()
T = TypeVar("T")


def controller(
        path: Union[str, List[str]] = "/",
        version: Optional[int] = None
) -> Callable[[Type[T]], Type[T]]:
    """Class decorator that registers a controller and its routes.

    The decorator may be used with optional positional and keyword arguments
    which are forwarded to the application context during registration. It
    inspects the decorated class for functions that have route metadata
    (stored under `MetadataKeys.ROUTE_METADATA`), packages each into a
    `RouteDefinition` and registers the controller via
    `ctx_app.register_controller`.

    Usage:
        @controller()
        class MyController: ...

    Returns:
        A class decorator that registers the class and returns it unchanged.
    """

    def wrapper(cls: Type[T]) -> Type[T]:
        funcs = Reflect.get_functions(cls)
        routes = []

        for pack in funcs:
            if Reflect.has(pack[1], MetadataKeys.ROUTE_METADATA):
                routes.append(RouteDefinition(
                    handler=pack[1],
                    metadata=Reflect.get(pack[1], MetadataKeys.ROUTE_METADATA)
                ))
                Reflect.delete_property(pack[1], MetadataKeys.ROUTE_METADATA)

        ctx_app.register_controller(ControllerDefinition(
            name=Reflect.name_property(cls),
            controller_class=cls,
            routes=routes,
            metadata=ControllerParams(path=path, version=version),
            deps=Reflect.signature_of(cls)
        ))
        return cls
    return wrapper
