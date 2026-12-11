# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActSWProbSF.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActSWProbSF.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTSWPROBSF_H_  (preprocessor? i barely know her)
_DBO_TSACTSWPROBSF_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Switch probability success fail


class CDboTSActSWProbSF(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_fProbility: "float" = None  # Between probability (0-1)
    self.m_uiSuccessBID: "int" = None  # Upon successful branch ID
    self.m_uiFailBID: "int" = None  # Failure branch ID

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_SWPROBSF

    def GetProbility(self) -> "float": ...
    def SetProbility(self, fProbility) -> None: ...

    def GetSuccessBID(self) -> "int": ...
    def SetSuccessBID(self, uiBID) -> None: ...

    def GetFailBID(self) -> "int": ...
    def SetFailBID(self, uiBID) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # Functions for loading and entering data of a component object from a script
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetProbility(self) -> "float":
    return m_fProbility


def GetSuccessBID(self) -> "int":
    return m_uiSuccessBID


def GetFailBID(self) -> "int":
    return m_uiFailBID


# #endif
