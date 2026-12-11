# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/callstack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/callstack.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     CallStack.h
#

# #ifndef __CALLSTACK_H__  (preprocessor? i barely know her)
__CALLSTACK_H__ = True

class CNtlCallStack:
    # private:  (we are all consenting adults here)

    class AnonymousEnum6577(IntEnum):
        ECsDepth = 128
    class AnonymousEnum2959(IntEnum):
        ECSLen = 1024

    char m_Depth[ECsDepth][ECSLen]

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def GetInstance(self) -> "CNtlCallStack": ...

    def Push(self, pString) -> None: ...
    def LogFilePrint(self) -> None: ...

def GetNtlCallStack() -> "CNtlCallStack":
    return CNtlCallStack.GetInstance()


# #endif
