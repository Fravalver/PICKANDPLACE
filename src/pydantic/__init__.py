import json
from enum import Enum
from typing import Any, get_args, get_origin

class _Field:
    def __init__(self, default: Any = None, default_factory: Any = None):
        self.default = default
        self.default_factory = default_factory

def Field(default: Any = None, default_factory: Any = None):
    return _Field(default, default_factory)

def ConfigDict(**kwargs):
    return dict(**kwargs)

class BaseModel:
    def __init__(self, **data):
        hints = getattr(self.__class__, '__annotations__', {})
        for name in hints:
            if name == 'model_config':
                continue
            if name in data:
                value = data[name]
            else:
                default = getattr(self.__class__, name, None)
                if isinstance(default, _Field):
                    value = default.default_factory() if default.default_factory else default.default
                else:
                    value = default
            setattr(self, name, self._convert(hints[name], value))
        for k, v in data.items():
            if k not in hints:
                setattr(self, k, v)
        post = getattr(self, 'model_post_init', None)
        if post:
            post(None)

    @classmethod
    def model_validate(cls, data):
        if isinstance(data, cls):
            return data
        return cls(**data)

    def model_dump(self):
        def conv(v):
            if isinstance(v, BaseModel):
                return v.model_dump()
            if isinstance(v, Enum):
                return v.value
            if isinstance(v, list):
                return [conv(x) for x in v]
            if isinstance(v, tuple):
                return [conv(x) for x in v]
            if isinstance(v, dict):
                return {k: conv(x) for k, x in v.items()}
            return v
        return {k: conv(v) for k, v in self.__dict__.items()}

    def model_dump_json(self, indent=None):
        return json.dumps(self.model_dump(), indent=indent, ensure_ascii=False)

    @classmethod
    def _convert(cls, hint, value):
        if value is None:
            return None
        origin = get_origin(hint)
        args = get_args(hint)
        if origin in (list, tuple) and args:
            return origin(cls._convert(args[0], x) for x in value)
        if origin is not None and type(None) in args:
            sub = next((a for a in args if a is not type(None)), Any)
            return cls._convert(sub, value)
        try:
            if isinstance(hint, str):
                return value
            if isinstance(hint, type) and issubclass(hint, BaseModel) and isinstance(value, dict):
                return hint.model_validate(value)
            if isinstance(hint, type) and issubclass(hint, Enum) and not isinstance(value, hint):
                return hint(value)
        except TypeError:
            return value
        return value
