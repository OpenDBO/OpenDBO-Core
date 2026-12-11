# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLSkinSys.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLSkinSys.cpp` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLSkinSys.cpp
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
from DLSkinSys import *  # noqa: F403 (it is fine)
from DLSkinBaseDlg import *  # noqa: F403 (it is fine)
from DLSkinDlg_Dev import *  # noqa: F403 (it is fine)
from DLSkinDlg_CJIKor import *  # noqa: F403 (it is fine)
from DLSkinDlg_CT import *  # noqa: F403 (it is fine)
from DBOLauncherDef import *  # noqa: F403 (it is fine)
from NtlClientService import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLSkinSys
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_pCurSkinDlg = None

def __del__(self):
    Delete()

def Create(self) -> "bool":
    Delete()

    return True

def Delete(self) -> None:
    DeleteSkin()

def DLMessageProc(self, eMsg, pData) -> None:
    if eDL_EVENT_CREATE_SKIN == eMsg:
        pEvtData = pData

        pEvtData.bResult = CreateSkin( pEvtData.uiPublisherID )
    elif eDL_EVENT_DELETE_SKIN == eMsg:
        DeleteSkin()

    if m_pCurSkinDlg:
        m_pCurSkinDlg.DLMessageProc( eMsg, pData )

def CreateSkin(self, uiPublisherID) -> "bool":
    DeleteSkin()

    match uiPublisherID:
        case eDBO_SERVICE_PUBLISHER_NTL:
            m_pCurSkinDlg = CDLSkinDlg_Dev
        break

        case eDBO_SERVICE_PUBLISHER_CJI_KOR:
            m_pCurSkinDlg = CDLSkinDlg_CJIKor
        break

        case eDBO_SERVICE_PUBLISHER_CT_TW:
            case eDBO_SERVICE_PUBLISHER_CT_HK:
                m_pCurSkinDlg = CDLSkinDlg_CT
        break

    if None == m_pCurSkinDlg:
        return False

    if not m_pCurSkinDlg.CreateDlg():
        del m_pCurSkinDlg

        m_pCurSkinDlg = None

        return False

    return True

def DeleteSkin(self) -> None:
    if m_pCurSkinDlg:
        del m_pCurSkinDlg
        m_pCurSkinDlg = None
