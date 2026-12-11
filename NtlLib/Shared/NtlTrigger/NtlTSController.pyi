# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSController.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSCONTROLLER_H_  (preprocessor? i barely know her)
_NTL_TSCONTROLLER_H_ = True


from NtlTSControlObject import *  # noqa: F403 (it is fine)


CNtlTSRecv = object  # forward declaration (python: "what is a forward declaration")
CNtlTSTrigger = object  # forward declaration (python: "what is a forward declaration")


#
# Controller


class CNtlTSController(CNtlTSControlObject):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pTrigger: "CNtlTSTrigger" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetTrigger(self) -> "CNtlTSTrigger": ...
    def SetTrigger(self, pTrigger) -> "CNtlTSTrigger": ...

    def SearchAll(self, pTSRecv, pParam) -> "NTL_TSRESULT": ...
    def SearchTarget(self, tgID, tcID, pTSRecv, pParam) -> "NTL_TSRESULT": ...

    def RunTarget(self, tgID, tcID, pTSRecv, pParam) -> "NTL_TSRESULT": ...


def GetTrigger(self) -> "CNtlTSTrigger":
    return m_pTrigger


# #endif
