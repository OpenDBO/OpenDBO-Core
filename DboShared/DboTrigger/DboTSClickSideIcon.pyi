# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSClickSideIcon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSClickSideIcon.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCLICKSIDEICON_H_  (preprocessor? i barely know her)
_DBO_TSCLICKSIDEICON_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Click side icon


class CDboTSClickSideIcon(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bySideIconType: "BYTE" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_CLICK_SIDEICON

    def GetSideIconType(self) -> "BYTE": ...



    # Implementations
    # protected:  (we are all consenting adults here)

    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...



def GetSideIconType(self) -> "BYTE":
    return m_bySideIconType




# #endif
