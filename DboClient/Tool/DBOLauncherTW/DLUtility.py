# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLUtility.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLUtility.cpp` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLUtility.cpp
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
from DLUtility import *  # noqa: F403 (it is fine)
from DLProcessSys import *  # noqa: F403 (it is fine)
from DLMessageSys import *  # noqa: F403 (it is fine)
from DLIntegritySys import *  # noqa: F403 (it is fine)
from DLSkinSys import *  # noqa: F403 (it is fine)
from DLStateSys import *  # noqa: F403 (it is fine)
from DLCmdLine import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# 현재 구동되는 클라이언트의 Language type을 얻어내는 함수
#
#////////////////////////////////////////////////////////////////////////


def GetLanguageType() -> "eDL_LANGUAGE_TYPE":
    match GetACP():
        # Korea
        case 949:
            case 1361:
                return eDL_LANGUAGE_TYPE_KOR

        # Japan
        case 932:
            return eDL_LANGUAGE_TYPE_JPN

    # Etc...
    return eDL_LANGUAGE_TYPE_ENG


#////////////////////////////////////////////////////////////////////////
#
# 현재 구동중인 system을 얻어온다
#
#////////////////////////////////////////////////////////////////////////


def GetProcessSys() -> "CDLProcessSys":
    return &g_clDLProcessSys

def GetEventSys() -> "CDLEventSys":
    return g_clDLProcessSys.GetEventSys()

def GetMessageSys() -> "CDLMessageSys":
    return g_clDLProcessSys.GetMessageSys()

def GetIntegritySys() -> "CDLIntegritySys":
    return g_clDLProcessSys.GetIntegritySys()

def GetSkinSys() -> "CDLSkinSys":
    return g_clDLProcessSys.GetSkinSys()

def GetStateSys() -> "CDLStateSys":
    return g_clDLProcessSys.GetStateSys()


#////////////////////////////////////////////////////////////////////////
#
# Event
#
#////////////////////////////////////////////////////////////////////////


def DLSendEvent(eMsg, pData) -> None:
    GetEventSys().SendEvent( eMsg, pData )

def DLPostEvent(eMsg, pData) -> None:
    GetEventSys().PostEvent( eMsg, pData )

def DLSendMessage_ToUser(uiMsgID) -> None:
    sData: "sDL_ED_MSGOUT_TO_USER" = None
    sData.uiMsgID = uiMsgID

    DLSendEvent( eDL_EVENT_OUTPUT_MESSAGE_TO_USER, sData )

def DLSendMessage_ForDebug(strMsg) -> None:
    sData: "sDL_ED_MSGOUT_FOR_DEBUG" = None
    sData.strMsg = strMsg

    DLSendEvent( eDL_EVENT_OUTPUT_MESSAGE_FOR_DEBUG, sData )

def DLGetMessage_ToUI(uiMsgID) -> "CString":
    sData: "sDL_ED_GETMSG_TO_UI" = None
    sData.uiMsgID = uiMsgID
    DLSendEvent( eDL_EVENT_GET_MESSAGE_TO_UI, sData )

    return sData.strMsg


#////////////////////////////////////////////////////////////////////////
#
# Attach back-slash
#
#////////////////////////////////////////////////////////////////////////


def AttachBackSlash(strString) -> None:
    if strString.IsEmpty():
        strString += _T( "\\" )
    else:
        if strString[strString.GetLength() - 1] != _T( '\\' ):
            strString += _T( "\\" )


#////////////////////////////////////////////////////////////////////////
#
# Directory
#
#////////////////////////////////////////////////////////////////////////


def MakeDirectory(strPath) -> "bool":
    strFullPath = strPath
    strFullPath.Replace( _T( "\\" ), _T( "/" ) )
    strFullPath.Replace( _T( "//" ), _T( "\\\\" ) )

    szDrive = [None] * 128  # was TCHAR[128]
    szDir = [None] * 4096  # was TCHAR[4096]
    szFileName = [None] * 1024  # was TCHAR[1024]
    szExt = [None] * 128  # was TCHAR[128]

    if EINVAL == _wsplitpath_s( strFullPath, szDrive, 128, szDir, 4096, szFileName, 1024, szExt, 128 ):
        return False

    szOldPath = [None] * 4096  # was TCHAR[4096]
    if 0 == GetCurrentDirectory( 4096, szOldPath ):
        return False

    if wcslen( szDrive ) > 0:
        if 0 == SetCurrentDirectory( szDrive ):
            SetCurrentDirectory( szOldPath )

            return False

    pTok = wcstok( szDir, _T("/") )

    while pTok:
        if pTok[0] == _T('.'):
            if 0 == SetCurrentDirectory( pTok ):
                SetCurrentDirectory( szOldPath )

                return False
        else:
            CreateDirectory( pTok, None )

            if 0 == SetCurrentDirectory( pTok ):
                SetCurrentDirectory( szOldPath )

                return False

        pTok = wcstok( None, _T("/") )

    if 0 == SetCurrentDirectory( szOldPath ):
        return False

    return True
