"""Module providing simple reflection helpers and inspect-based filters.

This module defines:
- `FilterType`: a Protocol for boolean predicates used to filter members.
- A set of `IS_*` constants wrapping `inspect` predicates (e.g., `IS_FUNCTION`).
- `Reflect`: a utility class with static helpers to get, set, check, and list
    attributes and members of Python objects and modules.

The helpers are lightweight wrappers around `getattr`, `setattr`, `hasattr`,
`delattr` and `inspect.getmembers`, intended to provide a small consistent
API used across the project for reflection tasks.
"""

from typing import Any, Optional, Tuple, List, Protocol
from inspect import (
    getmembers,
    isfunction,
    isclass,
    ismethod,
    iscoroutine,
    isasyncgenfunction,
    isabstract,
    isawaitable,
    isdatadescriptor,
    isroutine,
    isasyncgen,
    isbuiltin,
    signature,
    Signature
)


class FilterType(Protocol):
    """
    Protocol representing a boolean predicate used to filter object members.

    A `FilterType` is any callable that accepts a single value (typically a
    member obtained from an object via `inspect.getmembers`) and returns a
    boolean indicating whether the value satisfies the filter condition.
    """

    def __call__(self, value: Any) -> bool:
        """
        Evaluate whether `value` matches the filter criteria.

        Args:
            value: The object to test (for example, a function, class, or
                attribute retrieved from a module or class).

        Returns:
            bool: `True` if the value satisfies the predicate, `False`
            otherwise.
        """


IS_FUNCTION: FilterType = isfunction
IS_CLASS: FilterType = isclass
IS_METHOD: FilterType = ismethod
IS_COROUTINE: FilterType = iscoroutine
IS_ASYNC_GEN_FUNC: FilterType = isasyncgenfunction
IS_ABSTRACT: FilterType = isabstract
IS_AWAITABLE: FilterType = isawaitable
IS_DATA_DESCRIPTOR: FilterType = isdatadescriptor
IS_ROUTINE: FilterType = isroutine
IS_ASYNC_GEN: FilterType = isasyncgen
IS_BUILTIN: FilterType = isbuiltin


class Reflect:
    """
    Utility class that provides simple reflection helpers for Python objects.

    Methods mirror common reflection operations: getting, setting, checking
    existence, and deleting attributes on arbitrary targets.
    """

    @staticmethod
    def get(target: Any, key: str) -> Any:
        """
        Retrieve an attribute from the target object.

        Args:
            target: The object from which to retrieve the attribute.
            key: The name of the attribute to retrieve.

        Returns:
            The value of the attribute or None.

        """
        return getattr(target, key, None)

    @staticmethod
    def set(target: Any, key: str, value: Any) -> None:
        """
        Set an attribute on the target object.

        Args:
            target: The object on which to set the attribute.
            key: The name of the attribute to set.
            value: The value to assign to the attribute.

        Raises:
            AttributeError: If the attribute cannot be set on the target.
            TypeError: If the operation is not supported for the target.
        """
        setattr(target, key, value)

    @staticmethod
    def has(target: Any, key: str) -> bool:
        """
        Check whether the target object has an attribute with the given name.

        Args:
            target: The object to inspect.
            key: The name of the attribute to check.

        Returns:
            True if the attribute exists, False otherwise.
        """
        return hasattr(target, key)

    @staticmethod
    def delete_property(target: Any, key: str) -> None:
        """
        Delete an attribute from the target object.

        Args:
            target: The object from which to delete the attribute.
            key: The name of the attribute to delete.

        Raises:
            AttributeError: If the attribute does not exist or cannot be deleted.
        """
        delattr(target, key)

    @staticmethod
    def get_properties(target: Any, predicate: Optional[FilterType] = None) -> List[Tuple[str, Any]]:
        """
        Return the members of `target` as (name, value) pairs.

        Args:
            target: The object or module to inspect.
            predicate: Optional callable used to filter members (see `inspect.getmembers`).

        Returns:
            A list of `(name, value)` tuples for each member. If `predicate` is provided,
            only members for which `predicate(value)` is True are returned.
        """
        if predicate:
            return getmembers(target, predicate)
        return getmembers(target)

    @staticmethod
    def get_functions(target: Any) -> List[Tuple[str, Any]]:
        """
        Return functions defined on `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, function)` tuples for all functions found on `target`.
        """
        return Reflect.get_properties(target, IS_FUNCTION)

    @staticmethod
    def get_classes(target: Any) -> List[Tuple[str, Any]]:
        """
        Return classes defined on `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, class)` tuples for all classes found on `target`.
        """
        return Reflect.get_properties(target, IS_CLASS)

    @staticmethod
    def get_methods(target: Any) -> List[Tuple[str, Any]]:
        """
        Return methods of `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, method)` tuples for all methods found on `target`.
        """
        return Reflect.get_properties(target, IS_METHOD)

    @staticmethod
    def get_coroutines(target: Any) -> List[Tuple[str, Any]]:
        """
        Return coroutine functions defined on `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, coroutine_function)` tuples for async coroutines.
        """
        return Reflect.get_properties(target, IS_COROUTINE)

    @staticmethod
    def get_async_gen_functions(target: Any) -> List[Tuple[str, Any]]:
        """
        Return asynchronous generator functions defined on `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, async_gen_function)` tuples for async generator functions.
        """
        return Reflect.get_properties(target, IS_ASYNC_GEN_FUNC)

    @staticmethod
    def get_abstracts(target: Any) -> List[Tuple[str, Any]]:
        """
        Return abstract members of `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, value)` tuples for members marked as abstract.
        """
        return Reflect.get_properties(target, IS_ABSTRACT)

    @staticmethod
    def get_awaitables(target: Any) -> List[Tuple[str, Any]]:
        """
        Return awaitable objects found on `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, awaitable)` tuples for awaitable members.
        """
        return Reflect.get_properties(target, IS_AWAITABLE)

    @staticmethod
    def get_data_descriptors(target: Any) -> List[Tuple[str, Any]]:
        """
        Return data descriptor members of `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, descriptor)` tuples for data descriptors (e.g., properties).
        """
        return Reflect.get_properties(target, IS_DATA_DESCRIPTOR)

    @staticmethod
    def get_routines(target: Any) -> List[Tuple[str, Any]]:
        """
        Return routines (functions or bound methods) of `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, routine)` tuples for routine members.
        """
        return Reflect.get_properties(target, IS_ROUTINE)

    @staticmethod
    def get_async_gens(target: Any) -> List[Tuple[str, Any]]:
        """
        Return asynchronous generator objects found on `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, async_gen)` tuples for async generator members.
        """
        return Reflect.get_properties(target, IS_ASYNC_GEN)

    @staticmethod
    def get_builtins(target: Any) -> List[Tuple[str, Any]]:
        """
        Return builtin members of `target`.

        Args:
            target: The object or module to inspect.

        Returns:
            A list of `(name, builtin)` tuples for builtin members.
        """
        return Reflect.get_properties(target, IS_BUILTIN)

    @staticmethod
    def signature_of(target: Any) -> Signature:
        """
        Retrieve the signature of a callable object.

        Args:
            target: The callable object (function, method, etc.) to inspect.

        Returns:
            The signature object representing the callable's parameters.
        """
        return signature(target)

    @staticmethod
    def name_property(target: Any) -> str:
        """
        Return the name of the target object's class.

        Args:
            target: Any Python object whose class name will be returned.

        Returns:
            str: The class name of `target`. For instances returns the class's
            `__name__` (e.g. 'MyClass'); for builtins returns names like 'int', 'str'.
        """
        return target.__class__.__name__
