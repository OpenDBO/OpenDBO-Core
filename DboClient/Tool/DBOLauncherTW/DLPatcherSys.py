# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLPatcherSys.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLPatcherSys.cpp` (244 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLPatcherSys.cpp
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주)NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : Patch Data를 Patch를 한다. ( Download가 아님 )
*
*****************************************************************************/


from StdAfx import *  # noqa: F403 (it is fine)
from DLPatcherSys import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLPatcherSys
#
#////////////////////////////////////////////////////////////////////////

BYTE CDLPatcherSys.s_byPatchCurState = CDLPatcherSys.ePATCH_SYS_CUR_STATE_NORMAL
bool CDLPatcherSys.s_bPendingDestroy = False


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    Delete()

def Create(self) -> "bool":
    Delete()

    return True

def Delete(self) -> None:
    pass  # TODO(snake): port the rest of this

def DLMessageProc(self, eMsg, pData) -> None:
    if eDL_EVENT_DO_PATCH == eMsg:
        pEvtData = pData

        CDLPatcherSys.s_byPatchCurState = CDLPatcherSys.ePATCH_SYS_CUR_STATE_NORMAL

        bRet = DoPatch( pEvtData.strPatchDestPath, pEvtData.strPatchSrcPath )

        match CDLPatcherSys.s_byPatchCurState:
            case CDLPatcherSys::
                ePATCH_SYS_CUR_STATE_WARNING:
                    pass  # TODO(snake): port the rest of this
                pEvtData.eResult = sDL_ED_DO_PATCH.eRESULT_WARNING
            break

            case CDLPatcherSys::
                ePATCH_SYS_CUR_STATE_ERROR:
                    pass  # TODO(snake): port the rest of this
                pEvtData.eResult = sDL_ED_DO_PATCH.eRESULT_ERROR
            break

            case _:
                if bRet:
                    pEvtData.eResult = sDL_ED_DO_PATCH.eRESULT_SUCCESS
                else:
                    if s_bPendingDestroy:
                        pEvtData.eResult = sDL_ED_DO_PATCH.eRESULT_USER_EXIT
                    else:
                        pEvtData.eResult = sDL_ED_DO_PATCH.eRESULT_ERROR
            break
    elif eDL_EVENT_USER_EXIT == eMsg:
        CDLPatcherSys.s_bPendingDestroy = True

def DoPatch(self, strDestPatchPath, strCurFullPatchFileName) -> "bool":
    szDestPatchPath = [None] * 4096  # was char[4096]
    if 0 == .WideCharToMultiByte( GetACP(), CP_ACP, strDestPatchPath, -1, szDestPatchPath, 4096, None, None ):
        return False

    szCurFullPatchFileName = [None] * 4096  # was char[4096]
    if 0 == .WideCharToMultiByte( GetACP(), CP_ACP, strCurFullPatchFileName, -1, szCurFullPatchFileName, 4096, None, None ):
        return False

    szDestPatchFullPath = [None] * 4096  # was char[4096]
    .GetCurrentDirectoryA( len( szDestPatchFullPath ), szDestPatchFullPath )
    strcat_s( szDestPatchFullPath, szDestPatchPath )

    szCmdLine = [None] * 1024  # was char[1024]
    sprintf_s( szCmdLine, "\"%s\" \"%s\" -i", szCurFullPatchFileName, szDestPatchFullPath )

    uiRetVal = RTPatchApply32( szCmdLine, CDLPatcherSys.CallBack, True )

    # Success
    if 0 == uiRetVal:
        return True
    # User Abort
    elif 0x8001 == uiRetVal:
        return False
    # Error
    else:
        return False

    return True

def CallBack(self, Id, lpParm) -> "LPVOID":
    lpRetVal = ""

    match Id:
        case 1:  # Warning message header
            case 2:  # Warning message text
                pstrMsg = lpParm
                szMessage = [None] * 4096  # was TCHAR[4096]
                if 0 != .MultiByteToWideChar( CP_ACP, 0, pstrMsg, -1, szMessage, 4096 ):
                    CString strDebug; strDebug.Format( _T( "Patch is failed. %s, %s, %d" ), szMessage, __FILEW__, __LINE__ )
                    DLSendMessage_ForDebug( strDebug )

                CDLPatcherSys.s_byPatchCurState = CDLPatcherSys.ePATCH_SYS_CUR_STATE_WARNING
        break

        case 3:  # Error message header
            case 4:  # Error message text
                pstrMsg = lpParm
                szMessage = [None] * 4096  # was TCHAR[4096]
                if 0 != .MultiByteToWideChar( CP_ACP, 0, pstrMsg, -1, szMessage, 4096 ):
                    CString strDebug; strDebug.Format( _T( "Patch is failed. %s, %s, %d" ), szMessage, __FILEW__, __LINE__ )
                    DLSendMessage_ForDebug( strDebug )

                CDLPatcherSys.s_byPatchCurState = CDLPatcherSys.ePATCH_SYS_CUR_STATE_ERROR
        break

        case 5:  # Percent complete this file
        break

        case 6:  # Number of files to patch
            sEvtData: "sDL_ED_PATCH_START_NFY" = None
            sEvtData.uiPatchFileCnt = *lpParm

            DLSendEvent( eDL_EVENT_PATCH_START_NFY, sEvtData )

            return lpRetVal
        break

        case 7:  # File Patch Start
            pstrMsg = lpParm
            szMessage = [None] * 4096  # was TCHAR[4096]
            if 0 != .MultiByteToWideChar( CP_ACP, 0, pstrMsg, -1, szMessage, 4096 ):
                sEvtData: "sDL_ED_PATCH_UPDATE_NFY" = None
                sEvtData.strPatchFileName = szMessage

                DLSendEvent( eDL_EVENT_PATCH_UPDATE_NFY, sEvtData )

            return lpRetVal
        break

        case 8:  # Current file patch complete
            sEvtData: "sDL_ED_PATCH_COMPLETE_NFY" = None

            DLSendEvent( eDL_EVENT_PATCH_COMPLETE_NFY, sEvtData )

            return lpRetVal
        break

        case 9:  # Progress message
        break

        case _:
            pass  # TODO(snake): port the rest of this
        break

    sEvtData: "sDL_ED_PATCH_ETC_UPDATE_NFY" = None

    DLSendEvent( eDL_EVENT_PATCH_ETC_UPDATE_NFY, sEvtData )

    if CDLPatcherSys.s_bPendingDestroy:
        return None

    return lpRetVal
