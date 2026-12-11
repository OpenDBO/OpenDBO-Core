# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLObjectType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLObjectType.h` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ntlworldcommon import *  # noqa: F403 (it is fine)

dMINI_INDOOR_EFFECT_SWITCHING_TIME = (2.0)

class EPL_OBJECT_TYPE(IntEnum):
    EPL_OBJECT_TYPE_OUTDOOR_OBJECT = 0
    EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE = auto()
    EPL_OBJECT_TYPE_MINI_INDOOR_OPEN = auto()
    EPL_OBJECT_TYPE_MINI_INDOOR_OBJECT = auto()

class EPL_OBJECT_FUNC_FLAG(IntEnum):
    EPL_OBJECT_FUNC_FLAG_NONE = 0x00000000
    EPL_OBJECT_FUNC_FLAG_PROPERTY = 0x00000001

@dataclass  # was a struct
class sNTL_OBJECT_PROP(sNTL_FIELD_PROP):
    def __init__(self, Param):
        pass  # TODO(snake): port the rest of this

    def __del__(self):
        pass  # TODO(snake): port the rest of this

    inline void operator = (sNTL_FIELD_PROP& Prop)
        sNTL_FIELD_PROP.operator = (Prop)

CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")
class CNtlPLObjectType:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pPLObject) -> None: ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def LoadFromFile(self, pFile) -> "RwBool": ...
    def SaveIntoFile(self, pFile) -> "RwBool": ...

    def GetType(self) -> "RwUInt32":
        return EPL_OBJECT_TYPE_OUTDOOR_OBJECT
    def GetFuncFlags(self) -> "RwUInt32":
        return EPL_OBJECT_FUNC_FLAG_NONE

    # protected:  (we are all consenting adults here)
    self.m_pPLObject: "CNtlPLObject" = None

class CNtlPLObjectTypeHasProperty(CNtlPLObjectType):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pPLObject) -> None: ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def LoadFromFile(self, pFile) -> "RwBool": ...
    def SaveIntoFile(self, pFile) -> "RwBool": ...
    def SkipToFile(self, pFile) -> "RwInt32": ...

    def SaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE": ...
    def SkipToFileMem(self, pFileMem) -> "BYTE": ...

    def GetFuncFlags(self) -> "RwUInt32":
        return EPL_OBJECT_FUNC_FLAG_PROPERTY

    def SetObjectProperty(self, sNtlFieldProp, eNtlFieldPropID) -> None: ...

    def SetObjectProperty(self, sNtlFieldProp) -> "RwBool": ...
    def GetObjectProperty(self, sNtlFieldProp) -> "RwBool": ...

    def HasObjectProperty(self) -> "RwBool":
        return (m_pNtlObjectProp ? True : False)

    # protected:  (we are all consenting adults here)
    self.m_fObjectPropVariationRestTime: "RwReal" = None
    self.m_pNtlObjectProp: "sNTL_OBJECT_PROP" = None

class CNtlPLObjectType_MiniIndoor_Close(CNtlPLObjectTypeHasProperty):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetType(self) -> "RwUInt32":
        return EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE

class CNtlPLObjectType_MiniIndoor_Open(CNtlPLObjectTypeHasProperty):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetType(self) -> "RwUInt32":
        return EPL_OBJECT_TYPE_MINI_INDOOR_OPEN

class CNtlPLObjectType_MiniIndoor_Object(CNtlPLObjectType):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetType(self) -> "RwUInt32":
        return EPL_OBJECT_TYPE_MINI_INDOOR_OBJECT
