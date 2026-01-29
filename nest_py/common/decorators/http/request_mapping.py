"""
HTTP request mapping decorators.

This module provides decorators to attach routing metadata to handler functions.
The `route` decorator stores the provided positional and keyword arguments as
route metadata using the Reflect API and `MetadataKeys.ROUTE_METADATA`.

Convenience decorators for common HTTP methods (`get`, `post`, `put`, `delete`,
`head`, `patch`, `options`) set the `methods` keyword and delegate to `route`.

The module-level `ctx_app` holds a reference to the NestPy application context
and can be used by decorators or other code in this module if needed.
"""
from typing import Callable, Any, Optional, List, Union, TypeVar
from nest_py.core import Reflect
from nest_py.core.constants import MetadataKeys
from nestpy_protocols.webprotocols.http import MethodParamsProtocol


HTTPFunction = TypeVar("HTTPFunction", bound=Callable[..., Any])


def route(
    path: Optional[Union[str, List[str]]] = None,
    options: Optional[MethodParamsProtocol] = None,
    method: Optional[str] = None
) -> Callable[[HTTPFunction], HTTPFunction]:
    """
    Decorator factory that attaches route metadata to a function.

    Parameters:
        *args: Positional arguments that will be stored as part of the route metadata.
        **kwargs: Keyword arguments that will be stored as part of the route metadata.

    Returns:
        A decorator that, when applied to a function, sets the metadata key
        `MetadataKeys.ROUTE_METADATA` to a dictionary containing the provided
        `args` and `kwargs`, and returns the original function.
    """
    def wrapper(func: HTTPFunction) -> HTTPFunction:
        Reflect.set(func, MetadataKeys.ROUTE_METADATA, {
            "path": path, 
            "params": options
        })
        return func
    return wrapper


def get(
    path: Optional[Union[str, List[str]]] = None,
    params: Optional[MethodParamsProtocol] = None
) -> Callable[[HTTPFunction], HTTPFunction]:
    """
    Decorator for HTTP GET routes.

    Parameters: 
        path: The URL path for the route.
        params: Optional parameters for the route.

    Returns:
        A decorator produced by `route` with the GET method configured.
    """
    return route(path=path, options=params, method="GET")


def post(
    path: Optional[Union[str, List[str]]] = None,
    params: Optional[MethodParamsProtocol] = None
) -> Callable[[HTTPFunction], HTTPFunction]:
    """
    Decorator for HTTP POST routes.
    
    Parameters: 
        path: The URL path for the route.
        params: Optional parameters for the route.

    Returns:
        A decorator produced by `route` with the POST method configured.
    """
    return route(path=path, options=params, method="POST")


def put(
    path: Optional[Union[str, List[str]]] = None,
    params: Optional[MethodParamsProtocol] = None
) -> Callable[[HTTPFunction], HTTPFunction]:
    """
    Decorator for HTTP PUT routes.

    Parameters: 
        path: The URL path for the route.
        params: Optional parameters for the route.

    Returns:
        A decorator produced by `route` with the PUT method configured.
    """
    return route(path=path, options=params, method="PUT")


def delete(
    path: Optional[Union[str, List[str]]] = None,
    params: Optional[MethodParamsProtocol] = None
) -> Callable[[HTTPFunction], HTTPFunction]:
    """
    Decorator for HTTP DELETE routes.
    
    Parameters: 
        path: The URL path for the route.
        params: Optional parameters for the route.

    Returns:
        A decorator produced by `route` with the DELETE method configured.
    """
    return route(path=path, options=params, method="DELETE")


def head(
    path: Optional[Union[str, List[str]]] = None,
    params: Optional[MethodParamsProtocol] = None
) -> Callable[[HTTPFunction], HTTPFunction]:
    """
    Decorator for HTTP HEAD routes.
    
    Parameters: 
        path: The URL path for the route.
        params: Optional parameters for the route.

    Returns:
        A decorator produced by `route` with the HEAD method configured.
    """
    return route(path=path, options=params, method="HEAD")


def patch(
    path: Optional[Union[str, List[str]]] = None,
    params: Optional[MethodParamsProtocol] = None
) -> Callable[[HTTPFunction], HTTPFunction]:
    """
    Decorator for HTTP PATCH routes.
    
    Parameters: 
        path: The URL path for the route.
        params: Optional parameters for the route.

    Returns:
        A decorator produced by `route` with the PATCH method configured.
    """
    return route(path=path, options=params)


def options(
    path: Optional[Union[str, List[str]]] = None,
    params: Optional[MethodParamsProtocol] = None
) -> Callable[[HTTPFunction], HTTPFunction]:
    """
    Decorator for HTTP OPTIONS routes.
    
    Parameters: 
        path: The URL path for the route.
        params: Optional parameters for the route.

    Returns:
        A decorator produced by `route` with the OPTIONS method configured.
    """
    return route(path=path, options=params)
