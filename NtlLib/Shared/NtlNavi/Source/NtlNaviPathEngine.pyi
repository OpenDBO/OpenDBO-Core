# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPathEngine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPathEngine.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_PATHENGINE_H_  (preprocessor? i barely know her)
_NTL_NAVI_PATHENGINE_H_ = True


#////////////////////////////////////////////////////////////////////////
#
#	CPathDataOutStream
#
#////////////////////////////////////////////////////////////////////////


class CPathDataOutStream(iOutputStream):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pFile: "FILE" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pFileName): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def put(self, data, dataSize) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPathEngine
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPathEngine(iErrorHandler):
    # Instance
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlNaviPathEngine": ...


    # Declarations
    # public:  (we are all consenting adults here)
    # typedef iPathEngine* (__stdcall* tGetInterfaceFunction) ( iErrorHandler* )


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_hInstance: "HINSTANCE" = None
    self.m_pPathEngine: "iPathEngine" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetPathEngine(self) -> "iPathEngine": ...

    def Create(self, pPathDllName) -> "bool": ...
    def Delete(self) -> None: ...

    def handle(self, type, description, attributes) -> "eAction": ...


# #endif
