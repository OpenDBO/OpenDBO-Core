# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldObjectLinker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldObjectLinker.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_OBJECT_LINKER_H__  (preprocessor? i barely know her)
__WORLD_OBJECT_LINKER_H__ = True

from NtlLinkList import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)

CSpawnObject = object  # forward declaration (python: "what is a forward declaration")

class CWorldObjectLinker(CNtlLinkObject):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def SetOwner(self, pOwner) -> None:
        m_pOwner = pOwner
    def GetOwner(self) -> "CSpawnObject":
        return m_pOwner

    def GetObjType(self) -> "eOBJTYPE": ...


    # private:  (we are all consenting adults here)

    self.m_pOwner: "CSpawnObject" = None



# #endif
