# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboExceptionHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboExceptionHandler.h` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#/ 여기에서.. Msjexhnd.h 파일에 call back 함수를 만든다.
# 호출된 callback은 dboexceptionhandler에서 받아서..
# GetNtlCallStack()->LogFilePrint() 함수를 호출한다.

def DboExceptionHandler(pExceptionInfo) -> "VOID": ...
