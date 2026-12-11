# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSTRecv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSTRecv.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSTRECV_H_  (preprocessor? i barely know her)
_DBO_TSTRECV_H_ = True


CDboTSTCtrl = object  # forward declaration (python: "what is a forward declaration")
CDboTSTAgency = object  # forward declaration (python: "what is a forward declaration")


#
# Trigger receiver


@dataclass  # was a struct
class sTRUN_PARAM:
    # public:  (we are all consenting adults here)
    def __init__(self, m_pAgency):
        return

    # public:  (we are all consenting adults here)
    def Init(self) -> None:
        m_pCtrl = 0
        m_pAgency = 0

    def SetControl(self, pCtrl) -> None:
        m_pCtrl = pCtrl
    def SetAgency(self, pAgency) -> None:
        self.m_pAgency = pAgency

    def IsQuestShare(self) -> "bool":
        return False
    def SetQuestShare(self, bQuestShare) -> None:
        UNREFERENCED_PARAMETER( bQuestShare )

    def IsQuestShareOutMsg(self) -> "bool":
        return False
    def SetQuestShareOutMsg(self, bOutMsg) -> None:
        UNREFERENCED_PARAMETER( bOutMsg )

    def IsForCheckQuestMark(self) -> "bool":
        return False
    def SetForCheckQuestMark(self, bCheckForQuestMark) -> None:
        UNREFERENCED_PARAMETER( bCheckForQuestMark )

    def IsSkipContainer(self) -> "bool":
        return False
    def SetSkipContainer(self, bSkipCont) -> None:
        UNREFERENCED_PARAMETER( bSkipCont )

    # protected:  (we are all consenting adults here)

    self.m_pCtrl: "CDboTSTCtrl" = None
    self.m_pAgency: "CDboTSTAgency" = None


class CDboTSTRecv(CNtlTSRecv):
    NTL_TS_DECLARE_RTTI

    # Methods
    # public:  (we are all consenting adults here)
    def Search(self, pEntity, pParam) -> "NTL_TSRESULT": ...
    def Run(self, pEntity, pParam) -> "NTL_TSRESULT": ...


# #endif
