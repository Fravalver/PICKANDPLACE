from __future__ import annotations

import json
from enum import Enum
from typing import Any, get_args, get_origin, get_type_hints

try:  # Prefer real pydantic when installed by the documented project dependencies.
    from pydantic import BaseModel as _PydanticBaseModel
    from pydantic import ConfigDict, Field

    class ValverBaseModel(_PydanticBaseModel):
        model_config = ConfigDict(use_enum_values=True, validate_assignment=True, arbitrary_types_allowed=True)

    PYDANTIC_AVAILABLE = True
except ModuleNotFoundError:  # Offline test fallback; never shadows the real pydantic package.
    PYDANTIC_AVAILABLE = False

    class _FieldInfo:
        def __init__(self, default: Any = None, default_factory: Any | None = None) -> None:
            self.default = default
            self.default_factory = default_factory

    def Field(default: Any = None, default_factory: Any | None = None) -> _FieldInfo:  # noqa: N802
        return _FieldInfo(default=default, default_factory=default_factory)

    def ConfigDict(**kwargs: Any) -> dict[str, Any]:  # noqa: N802
        return dict(kwargs)

    class ValverBaseModel:
        model_config: dict[str, Any] = {}

        def __init__(self, **data: Any) -> None:
            hints = get_type_hints(self.__class__)
            for name, hint in hints.items():
                if name == "model_config":
                    continue
                value = data.pop(name, _missing)
                if value is _missing:
                    value = _default_for(getattr(self.__class__, name, None))
                setattr(self, name, _convert_value(hint, value))
            for name, value in data.items():
                setattr(self, name, value)
            post = getattr(self, "model_post_init", None)
            if post is not None:
                post(None)

        @classmethod
        def model_validate(cls, data: Any) -> Any:
            if isinstance(data, cls):
                return data
            if not isinstance(data, dict):
                raise TypeError(f"Cannot validate {type(data)!r} as {cls.__name__}")
            return cls(**data)

        def model_dump(self, **_: Any) -> dict[str, Any]:
            return {key: _dump_value(value) for key, value in self.__dict__.items()}

        def model_dump_json(self, indent: int | None = None, **_: Any) -> str:
            return json.dumps(self.model_dump(), ensure_ascii=False, indent=indent)

    _missing = object()

    def _default_for(default: Any) -> Any:
        if isinstance(default, _FieldInfo):
            if default.default_factory is not None:
                return default.default_factory()
            return default.default
        return default

    def _convert_value(hint: Any, value: Any) -> Any:
        if value is None:
            return None
        origin = get_origin(hint)
        args = get_args(hint)
        if origin is list and args:
            return [_convert_value(args[0], item) for item in value]
        if origin is tuple and args:
            subtype = args[0] if len(args) == 2 and args[1] is Ellipsis else None
            return tuple(_convert_value(subtype or arg, item) for arg, item in zip(args, value, strict=False))
        if origin is dict:
            return dict(value)
        if origin is not None and type(None) in args:
            subtype = next(arg for arg in args if arg is not type(None))
            return _convert_value(subtype, value)
        if isinstance(hint, type):
            if issubclass(hint, ValverBaseModel) and isinstance(value, dict):
                return hint.model_validate(value)
            if issubclass(hint, Enum) and not isinstance(value, hint):
                return hint(value)
        return value

    def _dump_value(value: Any) -> Any:
        if isinstance(value, ValverBaseModel):
            return value.model_dump()
        if isinstance(value, Enum):
            return value.value
        if isinstance(value, list):
            return [_dump_value(item) for item in value]
        if isinstance(value, tuple):
            return [_dump_value(item) for item in value]
        if isinstance(value, dict):
            return {key: _dump_value(item) for key, item in value.items()}
        return value
