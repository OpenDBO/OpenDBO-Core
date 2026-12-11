# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TeleportProposalManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TeleportProposalManager.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TeleportProposalManager.h
# Author		: Haesung Cho
# Copyright		: (주)NTL
# Date			: 2009. 4. 24
# Abstract		:
#
# Desc			: Teleport proposal 들을 관리한다.

# #ifndef __TELEPORT_PROPOSAL_MANAGER_H__  (preprocessor? i barely know her)
__TELEPORT_PROPOSAL_MANAGER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)

dMAX_TELEPORT_PROPOSAL = (256)

@dataclass  # was a struct
class STeleportProposal:
    self.bProposal: "bool" = None
    self.dataNotify: "SDboEventTeleportProposalNfy" = None

    def __init__(self):
        bProposal = False
        memset( dataNotify, 0xFF, len(SDboEventTeleportProposalNfy) )

class CTeleportProposalManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    #! Access
    def CreateInstance(self, arg1) -> "RwBool": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def GetInstance(self, arg1) -> "CTeleportProposalManager": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def HandleEvents(self, msg) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def HandleTeleportProposalNfy(self, msg) -> None: ...
    def HandleTeleportConfirmRes(self, msg) -> None: ...
    def HandleMsgBoxResult(self, msg) -> None: ...
    def HandleUpdateTick(self, msg) -> None: ...

    def SendTeleportProposal(self, pProposal, bFinalConfirm=False) -> None: ...
    def GetTeleportProposal(self, byIndex) -> "STeleportProposal": ...

    def IsAvatar(self) -> "RwBool": ...
    def IsGameStage(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    MapTeleportProposal = dict
    self.m_mapTeleportProposal: "MapTeleportProposal" = None

    # typedef void (CTeleportProposalManager::*FuncEventHander)(RWS::CMsg &pMsg)
    MapFuncEventHandler = dict
    self.m_mapEventFunc: "MapFuncEventHandler" = None

    self.m_fElapsedTime: "RwReal" = None

    self.m_pInstance: "CTeleportProposalManager" = None

def GetTeleportProposalManager() -> "CTeleportProposalManager":
    return CTeleportProposalManager.GetInstance()

# #endif
