# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLLauncherDevMaster.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLLauncherDevMaster.cpp` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLLauncherDevMaster.cpp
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


from StdAfx import *  # noqa: F403 (it is fine)
from DLLauncherDevMaster import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLLauncherDevMaster
#
#////////////////////////////////////////////////////////////////////////


L_DEV_MASTER_NO_CHECK_PATCH_SVR_ENABLE = _T( "CONFIG/NO_CHECK_PATCH_SVR_ENABLE" )
L_DEV_MASTER_NO_CHECK_INTEGRITY_SVR_ENABLE = _T( "CONFIG/NO_CHECK_INTEGRITY_SVR_ENABLE" )
L_DEV_MASTER_OFFLINE_MODE_ENABLE = _T( "CONFIG/OFFLINE_MODE_ENABLE" )


g_clDLLaucherDevMaster: "CDLLauncherDevMaster" = None


def Load(self, strPath) -> "bool":
    doc: "CNtlXMLDoc" = None
    if not doc.Create():
        return True

    pPath = strPath

    if not doc.Load( pPath ):
        return True

    szBuffer = [ 0, ]

    #////////////////////////////////////////////////////////////////////////
    #
    #	패치 서버 접속 가능 여부
    #
    #////////////////////////////////////////////////////////////////////////

    if doc.GetDataWithXPath( L_DEV_MASTER_NO_CHECK_PATCH_SVR_ENABLE, szBuffer, 4096 ):
        m_bNoCheckPatchServerEnable = (_tstoi( szBuffer ) == 1 ? True : False)

    #////////////////////////////////////////////////////////////////////////
    #
    #	패치 서버 접속 가능 여부
    #
    #////////////////////////////////////////////////////////////////////////

    if doc.GetDataWithXPath( L_DEV_MASTER_NO_CHECK_INTEGRITY_SVR_ENABLE, szBuffer, 4096 ):
        m_bNoCheckIntegrityServerEnable = (_tstoi( szBuffer ) == 1 ? True : False)

    if doc.GetDataWithXPath( L_DEV_MASTER_OFFLINE_MODE_ENABLE, szBuffer, 4096 ):
        m_bOfflineModeEnable = (_tstoi( szBuffer ) == 1 ? True : False)

    return True

def IsNoCheckPatchServerEnable(self) -> "bool":
    return m_bNoCheckPatchServerEnable

def IsNoCheckIntegrityServerEnable(self) -> "bool":
    return m_bNoCheckIntegrityServerEnable

def IsOfflineModeEnable(self) -> "bool":
    return m_bOfflineModeEnable
