# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrObject.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSSCROBJECT_H_  (preprocessor? i barely know her)
_NTL_TSSCROBJECT_H_ = True


from NtlTSRTTI import *  # noqa: F403 (it is fine)
from NtlTSScrProperty import *  # noqa: F403 (it is fine)


#
# Script object
# Class to be created, in order to automatically generate physical objects through the Script below the class
# Inheritance received should be implemented
#
# (Note)
# Use a class that inherits TSRTTI in order to support the generation of runtime objects in a script
# Can be dynamically generated at runtime object


class CNtlTSScrObject:
    NTL_TS_DECLARE_RTTI

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self):
        return

    # Implementations
    # protected:  (we are all consenting adults here)
    @abstractmethod
    def GetParentForScript(self) -> "CNtlTSScrObject": ...
    @abstractmethod
    def SetParentForScript(self, pParent) -> None: ...

    @abstractmethod
    def BeginChildForScript(self) -> "CNtlTSScrObject": ...
    @abstractmethod
    def NextChildForScript(self) -> "CNtlTSScrObject": ...

    @abstractmethod
    def AttachChildForScript(self, pChild) -> None: ...

    # public:  (we are all consenting adults here)
    @abstractmethod
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    @abstractmethod
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    # public:  (we are all consenting adults here)
    @abstractmethod
    def MakeAllObjectList(self, defObjList) -> None: ...

    # friend class CNtlTSScrParser  (python has no friends)
    # friend class CNtlTSScrSaver  (python has no friends)


# #endif
