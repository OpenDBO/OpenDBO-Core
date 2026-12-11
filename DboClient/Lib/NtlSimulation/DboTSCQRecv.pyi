# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCQRecv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCQRecv.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCQRECV_H_  (preprocessor? i barely know her)
_DBO_TSCQRECV_H_ = True


from DboTSCore import *  # noqa: F403 (it is fine)


CDboTSCQCtrl = object  # forward declaration (python: "what is a forward declaration")
CDboTSCQAgency = object  # forward declaration (python: "what is a forward declaration")


#
# Client quest receiver


@dataclass  # was a struct
class sCQRUN_PARAM(sQRUN_PARAM):
    # public:  (we are all consenting adults here)
    def __init__(self, false):
        return

    # public:  (we are all consenting adults here)
    def Init(self) -> None:
        bQuestShare = False
        bQuestShareOutMsg = False
        bCheckForQuestMark = False
        sQRUN_PARAM.Init()

    def IsQuestShare(self) -> "bool":
        return bQuestShare
    def SetQuestShare(self, bQuestShare) -> None:
        self.bQuestShare = bQuestShare

    def IsQuestShareOutMsg(self) -> "bool":
        return bQuestShareOutMsg
    def SetQuestShareOutMsg(self, bOutMsg) -> None:
        bQuestShareOutMsg = bOutMsg

    def IsForCheckQuestMark(self) -> "bool":
        return bCheckForQuestMark
    def SetForCheckQuestMark(self, bCheckForQuestMark) -> None:
        self.bCheckForQuestMark = bCheckForQuestMark

    def GetCtrl(self) -> "CDboTSCQCtrl":
        return m_pCtrl
    def GetAgency(self) -> "CDboTSCQAgency":
        return m_pAgency

    # protected:  (we are all consenting adults here)
    self.bQuestShare: "bool" = None
    self.bQuestShareOutMsg: "bool" = None

    self.bCheckForQuestMark: "bool" = None


class CDboTSCQRecv(CDboTSQRecv):
    NTL_TS_DECLARE_RTTI

    # Methods
    # public:  (we are all consenting adults here)
    def Search(self, pEntity, pParam) -> "NTL_TSRESULT": ...
    def Run(self, pEntity, pParam) -> "NTL_TSRESULT": ...


# #endif
