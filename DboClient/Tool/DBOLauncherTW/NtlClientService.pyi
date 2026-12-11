# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/NtlClientService.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/NtlClientService.h` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : NtlClientService.h
* Abstract : Publisher/service abstraction of the CT_TW launcher build.
* The retail build links CNtlService_CTTW (publisher id 3),
* whose security solution is nProtect GameGuard
* (CNtlSecSol_NProtect, game code "DragonBallKR").
*
* The launcher itself only uses Begin/End/GetPublisherID
the
* GameGuard part is shared with the client and never created
* here. The nProtect SDK is not available, so CNtlSecSol is
* provided as the retail no-op base class only.
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


class eDBO_SERVICE_PUBLISHER(IntEnum):
    eDBO_SERVICE_PUBLISHER_NTL = 0
    eDBO_SERVICE_PUBLISHER_CJI_KOR = auto()
    eDBO_SERVICE_PUBLISHER_JPN = auto()
    eDBO_SERVICE_PUBLISHER_CT_TW = auto()
    eDBO_SERVICE_PUBLISHER_CT_HK = auto()


#////////////////////////////////////////////////////////////////////////
#
# CNtlSecSol
#
# Security solution base. Keeps the GameGuard callback events in a queue.
#
#////////////////////////////////////////////////////////////////////////


class CNtlSecSol:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sSEC_EVENT:
        self.uiEvent: "int" = None
        self.uiData: "int" = None

    # protected:  (we are all consenting adults here)
    list m_listEvent
    self.m_uiSeq: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self, m_uiSeq):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool":
        return True
    def Delete(self) -> None:
        return
    def SetHWnd(self, hWnd) -> None:
        return
    def SendUserID(self, pszUserID) -> None:
        return
    def Check(self) -> None:
        return
    def GetSeq(self) -> "int":
        return m_uiSeq
    def IncSeq(self) -> None:
        m_uiSeq += 1
    def Auth(self, pData, uiSize) -> None:
        return

    def IsEventEmpty(self) -> "bool":
        return m_listEvent.empty()
    def PushEvent(self, uiEvent, uiData) -> None: ...
    def PopEvent(self, uiEvent, uiData) -> "bool": ...


#////////////////////////////////////////////////////////////////////////
#
# INtlClientService
#
# Virtual layout follows the retail vtable of CNtlService_CTTW.
#
#////////////////////////////////////////////////////////////////////////


class INtlClientService:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass

    @abstractmethod
    def Begin(self, szServiceCmd) -> "bool": ...
    @abstractmethod
    def End(self) -> None: ...
    @abstractmethod
    def SetMainWnd(self, hWnd) -> None: ...
    @abstractmethod
    def GetPublisherID(self) -> "int": ...
    @abstractmethod
    def IsServiceOption(self, uiOption) -> "bool": ...

    @abstractmethod
    def GetSecSol(self) -> "CNtlSecSol": ...
    @abstractmethod
    def CreateSecSol(self) -> "bool": ...
    @abstractmethod
    def CreateSecSolEx(self) -> "bool": ...
    @abstractmethod
    def DeleteSecSol(self) -> None: ...
    @abstractmethod
    def IsSecSolCreated(self) -> "bool": ...

    @abstractmethod
    def SecSol_SetHWnd(self, hWnd) -> None: ...
    @abstractmethod
    def SecSol_SendUserID(self, pszUserID) -> None: ...
    @abstractmethod
    def SecSol_Check(self) -> None: ...
    @abstractmethod
    def SecSol_GetSeq(self) -> "int": ...
    @abstractmethod
    def SecSol_IncSeq(self) -> None: ...
    @abstractmethod
    def SecSol_Auth(self, pData, uiSize) -> None: ...
    @abstractmethod
    def SecSol_IsEventEmpty(self) -> "bool": ...
    @abstractmethod
    def SecSol_PushEvent(self, uiEvent, uiData) -> None: ...
    @abstractmethod
    def SecSol_PopEvent(self, uiEvent, uiData) -> "bool": ...

    @abstractmethod
    def OnClientCmd(self, pszCmd, uiCmdSize, pResult, uiResultSize) -> "bool": ...
    @abstractmethod
    def OnClientTick(self) -> None: ...
    @abstractmethod
    def OnClientEvent(self, uiEvent, uiData) -> None: ...
    @abstractmethod
    def OnClientState(self, uiState) -> None: ...
    @abstractmethod
    def OnClientNotify(self, uiNotify, uiData1, uiData2) -> None: ...
    @abstractmethod
    def IsUsableFunction(self, uiFunc, uiData) -> "bool": ...
    @abstractmethod
    def IsUsableFunctionEx(self, uiFunc, uiData) -> "bool": ...


#////////////////////////////////////////////////////////////////////////
#
# CNtlService_CTTW
#
#////////////////////////////////////////////////////////////////////////


class CNtlService_CTTW(INtlClientService):
    # protected:  (we are all consenting adults here)
    self.m_pSecSol: "CNtlSecSol" = None

    # public:  (we are all consenting adults here)
    def __init__(self, NULL):
        return
    def __del__(self):
        DeleteSecSol()

    # public:  (we are all consenting adults here)
    def Begin(self, szServiceCmd) -> "bool":
        return True
    def End(self) -> None:
        return
    def SetMainWnd(self, hWnd) -> None:
        return
    def GetPublisherID(self) -> "int":
        return eDBO_SERVICE_PUBLISHER_CT_TW
    def IsServiceOption(self, int) -> "bool":
        return False

    def GetSecSol(self) -> "CNtlSecSol":
        return m_pSecSol
    def CreateSecSol(self) -> "bool": ...
    def CreateSecSolEx(self) -> "bool":
        return CreateSecSol()
    def DeleteSecSol(self) -> None: ...
    def IsSecSolCreated(self) -> "bool":
        return None != m_pSecSol

    def SecSol_SetHWnd(self, hWnd) -> None:
        m_pSecSol.SetHWnd( hWnd )
    def SecSol_SendUserID(self, pszUserID) -> None:
        m_pSecSol.SendUserID( pszUserID )
    def SecSol_Check(self) -> None:
        m_pSecSol.Check()
    def SecSol_GetSeq(self) -> "int":
        return m_pSecSol.GetSeq()
    def SecSol_IncSeq(self) -> None:
        m_pSecSol.IncSeq()
    def SecSol_Auth(self, pData, uiSize) -> None:
        m_pSecSol.Auth( pData, uiSize )
    def SecSol_IsEventEmpty(self) -> "bool":
        return m_pSecSol.IsEventEmpty()
    def SecSol_PushEvent(self, uiEvent, uiData) -> None:
        m_pSecSol.PushEvent( uiEvent, uiData )
    def SecSol_PopEvent(self, uiEvent, uiData) -> "bool":
        return m_pSecSol.PopEvent( uiEvent, uiData )

    def OnClientCmd(self, char, int, void, int) -> "bool":
        return True
    def OnClientTick(self) -> None:
        return
    def OnClientEvent(self, int, int) -> None:
        return
    def OnClientState(self, int) -> None:
        return
    def OnClientNotify(self, int, int, int) -> None:
        return
    def IsUsableFunction(self, int, int) -> "bool":
        return True
    def IsUsableFunctionEx(self, int, int) -> "bool":
        return True


def GetServiceInterface() -> "INtlClientService": ...
