
"""Constants used as keys for storing and retrieving metadata.

This module centralizes string constants used to attach metadata to
controllers, routes and related constructs via reflection. The keys are
intended to be unique attribute names on classes or functions so that the
framework's discovery and decorator subsystems can reliably read and write
metadata without colliding with user attributes.
"""


class MetadataKeys:
    """Container of metadata key constants.

    These attributes are string keys used by decorators and the discovery
    mechanisms to store metadata on Python objects (for example, attaching
    route information to controller methods). Keep keys unique and stable to
    avoid breaking metadata lookup across versions.

    Attributes:
        CONTROLLER_METADATA: Key under which controller-level metadata is stored.
        ROUTE_METADATA: Key for route-level metadata collections.
        METHOD_METADATA: Key for method-level metadata (single method info).
        GUARD_METADATA: Key for guard-related metadata.
        INTERCEPTOR_METADATA: Key for interceptor-related metadata.
        MIDDLEWARE_METADATA: Key for middleware metadata.
        PIPE_METADATA: Key for pipe-related metadata.
        EXCEPTION_FILTER_METADATA: Key for exception filter metadata.
    """

    CONTROLLER_METADATA = "__controller_metadata__"
    ROUTE_METADATA = "__route_metadata__"
    METHOD_METADATA = "__method_metadata__"

    GUARD_METADATA = "__guard_metadata__"
    INTERCEPTOR_METADATA = "__interceptor_metadata__"
    MIDDLEWARE_METADATA = "__middleware_metadata__"
    PIPE_METADATA = "__pipe_metadata__"
    EXCEPTION_FILTER_METADATA = "__exception_filter_metadata__"
