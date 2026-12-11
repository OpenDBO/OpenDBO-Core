# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLProcessSys.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLProcessSys.cpp` (283 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLProcessSys.cpp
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

from stdafx import *  # noqa: F403 (it is fine)
from DLProcessSys import *  # noqa: F403 (it is fine)
from DLMessageSys import *  # noqa: F403 (it is fine)
from DLCmdLine import *  # noqa: F403 (it is fine)
from DLDownLoadSys import *  # noqa: F403 (it is fine)
from DLPatcherSys import *  # noqa: F403 (it is fine)
from DLIntegritySys import *  # noqa: F403 (it is fine)
from DLSkinSys import *  # noqa: F403 (it is fine)
from DLStateSys import *  # noqa: F403 (it is fine)
from DBOLauncher import *  # noqa: F403 (it is fine)


g_clDLProcessSys: "CDLProcessSys" = None


def __init__(self):
    m_pEvtSys = None
    m_pMsgSys = None
    m_pDownloadSys = None
    m_pPatcherSys = None
    m_pIntegritySys = None
    m_pSkinSys = None
    m_pStateSys = None

def __del__(self):
    Delete()

def Create(self) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    #
    #	Event system
    #
    #////////////////////////////////////////////////////////////////////////

    m_pEvtSys = CDLEventSys

    if None == m_pEvtSys:
        return False

    if not m_pEvtSys.Create():
        return False

    m_pEvtSys.Attach( self )

    #////////////////////////////////////////////////////////////////////////
    #
    #	Message system
    #
    #////////////////////////////////////////////////////////////////////////

    m_pMsgSys = CDLMessageSys

    if None == m_pMsgSys:
        return False

    if not m_pMsgSys.Create():
        return False

    #////////////////////////////////////////////////////////////////////////
    #
    #	Load command line
    #
    #////////////////////////////////////////////////////////////////////////

    if not g_clDLCmdLine.LoadCmdLine( theApp.m_lpCmdLine ):
        return False

    #////////////////////////////////////////////////////////////////////////
    #
    #	Download system
    #
    #////////////////////////////////////////////////////////////////////////

    m_pDownloadSys = CDLDownLoadSys

    if None == m_pDownloadSys:
        return False

    if not m_pDownloadSys.Create():
        return False

    #////////////////////////////////////////////////////////////////////////
    #
    #	Patcher system
    #
    #////////////////////////////////////////////////////////////////////////

    m_pPatcherSys = CDLPatcherSys

    if None == m_pPatcherSys:
        return False

    if not m_pPatcherSys.Create():
        return False

    #////////////////////////////////////////////////////////////////////////
    #
    #	Skin system
    #
    #////////////////////////////////////////////////////////////////////////

    m_pSkinSys = CDLSkinSys

    if None == m_pSkinSys:
        return False

    if not m_pSkinSys.Create():
        return False

    #////////////////////////////////////////////////////////////////////////
    #
    #	Integrity system
    #
    #////////////////////////////////////////////////////////////////////////

    m_pIntegritySys = CDLIntegritySys

    if None == m_pIntegritySys:
        return False

    if not m_pIntegritySys.Create():
        return False


    #////////////////////////////////////////////////////////////////////////
    #
    #	State system
    #
    #////////////////////////////////////////////////////////////////////////

    m_pStateSys = CDLStateSys

    if None == m_pStateSys:
        return False

    if not m_pStateSys.Create():
        return False

    return True

def Delete(self) -> None:
    if m_pStateSys:
        del m_pStateSys
        m_pStateSys = None

    if m_pIntegritySys:
        del m_pIntegritySys
        m_pIntegritySys = None

    if m_pSkinSys:
        del m_pSkinSys
        m_pSkinSys = None

    if m_pPatcherSys:
        del m_pPatcherSys
        m_pPatcherSys = None

    if m_pDownloadSys:
        del m_pDownloadSys
        m_pDownloadSys = None

    if m_pMsgSys:
        del m_pMsgSys
        m_pMsgSys = None

    if m_pEvtSys:
        m_pEvtSys.Detach( self )

        del m_pEvtSys
        m_pEvtSys = None

def Update(self) -> "bool":
    if m_pEvtSys:
        m_pEvtSys.Update()

    if m_pStateSys:
        m_pStateSys.Update()

    return True

def DLMessageProc(self, eMsg, pData) -> None:
    if m_pMsgSys:
        m_pMsgSys.DLMessageProc( eMsg, pData )

    if m_pDownloadSys:
        m_pDownloadSys.DLMessageProc( eMsg, pData )

    if m_pPatcherSys:
        m_pPatcherSys.DLMessageProc( eMsg, pData )

    if m_pSkinSys:
        m_pSkinSys.DLMessageProc( eMsg, pData )

    if m_pIntegritySys:
        m_pIntegritySys.DLMessageProc( eMsg, pData )

    if m_pStateSys:
        m_pStateSys.DLMessageProc( eMsg, pData )
