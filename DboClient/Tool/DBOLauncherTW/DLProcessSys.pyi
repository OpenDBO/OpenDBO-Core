# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLProcessSys.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLProcessSys.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLProcessSys.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


from DLEventSys import *  # noqa: F403 (it is fine)


CDLMessageSys = object  # forward declaration (python: "what is a forward declaration")
CDLDownLoadSys = object  # forward declaration (python: "what is a forward declaration")
CDLPatcherSys = object  # forward declaration (python: "what is a forward declaration")
CDLIntegritySys = object  # forward declaration (python: "what is a forward declaration")
CDLSkinSys = object  # forward declaration (python: "what is a forward declaration")
CDLStateSys = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
# CDLProcessSys
#
#////////////////////////////////////////////////////////////////////////


class CDLProcessSys(CDLEventBase):
    # protected:  (we are all consenting adults here)
    self.m_pEvtSys: "CDLEventSys" = None
    self.m_pMsgSys: "CDLMessageSys" = None
    self.m_pDownloadSys: "CDLDownLoadSys" = None
    self.m_pPatcherSys: "CDLPatcherSys" = None
    self.m_pIntegritySys: "CDLIntegritySys" = None
    self.m_pSkinSys: "CDLSkinSys" = None
    self.m_pStateSys: "CDLStateSys" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...
    def Update(self) -> "bool": ...

    def GetEventSys(self) -> "CDLEventSys":
        return m_pEvtSys
    def GetMessageSys(self) -> "CDLMessageSys":
        return m_pMsgSys
    def GetIntegritySys(self) -> "CDLIntegritySys":
        return m_pIntegritySys
    def GetSkinSys(self) -> "CDLSkinSys":
        return m_pSkinSys
    def GetStateSys(self) -> "CDLStateSys":
        return m_pStateSys

    # protected:  (we are all consenting adults here)
    def DLMessageProc(self, eMsg, pData) -> None: ...


g_clDLProcessSys: "CDLProcessSys" = None
