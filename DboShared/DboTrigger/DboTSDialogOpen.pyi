# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSDialogOpen.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSDialogOpen.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSDIALOGOPEN_H_  (preprocessor? i barely know her)
_DBO_TSDIALOGOPEN_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# DIALOG OPEN


class CDboTSDialogOpen(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_byDialogOpenType: "char" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_DIALOGOPEN

    def GetDialogOpenType(self) -> "char": ...



    # Implementations
    # protected:  (we are all consenting adults here)

    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...



def GetDialogOpenType(self) -> "char":
    return m_byDialogOpenType




# #endif
