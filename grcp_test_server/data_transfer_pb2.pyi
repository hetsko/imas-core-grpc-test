from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class DataRequestChar(_message.Message):
    __slots__ = ("path", "timebasepath")
    PATH_FIELD_NUMBER: _ClassVar[int]
    TIMEBASEPATH_FIELD_NUMBER: _ClassVar[int]
    path: str
    timebasepath: str
    def __init__(self, path: _Optional[str] = ..., timebasepath: _Optional[str] = ...) -> None: ...

class DataResponseChar(_message.Message):
    __slots__ = ("data", "dimsizes")
    DATA_FIELD_NUMBER: _ClassVar[int]
    DIMSIZES_FIELD_NUMBER: _ClassVar[int]
    data: _containers.RepeatedScalarFieldContainer[int]
    dimsizes: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, data: _Optional[_Iterable[int]] = ..., dimsizes: _Optional[_Iterable[int]] = ...) -> None: ...

class DataRequestInteger(_message.Message):
    __slots__ = ("path", "timebasepath")
    PATH_FIELD_NUMBER: _ClassVar[int]
    TIMEBASEPATH_FIELD_NUMBER: _ClassVar[int]
    path: str
    timebasepath: str
    def __init__(self, path: _Optional[str] = ..., timebasepath: _Optional[str] = ...) -> None: ...

class DataResponseInteger(_message.Message):
    __slots__ = ("data", "dimsizes")
    DATA_FIELD_NUMBER: _ClassVar[int]
    DIMSIZES_FIELD_NUMBER: _ClassVar[int]
    data: _containers.RepeatedScalarFieldContainer[int]
    dimsizes: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, data: _Optional[_Iterable[int]] = ..., dimsizes: _Optional[_Iterable[int]] = ...) -> None: ...

class DataRequestDouble(_message.Message):
    __slots__ = ("path", "timebasepath")
    PATH_FIELD_NUMBER: _ClassVar[int]
    TIMEBASEPATH_FIELD_NUMBER: _ClassVar[int]
    path: str
    timebasepath: str
    def __init__(self, path: _Optional[str] = ..., timebasepath: _Optional[str] = ...) -> None: ...

class DataResponseDouble(_message.Message):
    __slots__ = ("data", "dimsizes")
    DATA_FIELD_NUMBER: _ClassVar[int]
    DIMSIZES_FIELD_NUMBER: _ClassVar[int]
    data: _containers.RepeatedScalarFieldContainer[float]
    dimsizes: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, data: _Optional[_Iterable[float]] = ..., dimsizes: _Optional[_Iterable[int]] = ...) -> None: ...

class ArraystructSizeRequest(_message.Message):
    __slots__ = ("path",)
    PATH_FIELD_NUMBER: _ClassVar[int]
    path: str
    def __init__(self, path: _Optional[str] = ...) -> None: ...

class ArraystructSizeResponse(_message.Message):
    __slots__ = ("size",)
    SIZE_FIELD_NUMBER: _ClassVar[int]
    size: int
    def __init__(self, size: _Optional[int] = ...) -> None: ...
