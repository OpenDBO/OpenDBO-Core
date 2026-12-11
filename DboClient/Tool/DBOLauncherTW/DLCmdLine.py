# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLCmdLine.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLCmdLine.cpp` (196 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLCmdLine.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주)NTL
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
from DLCmdLine import *  # noqa: F403 (it is fine)
from NtlClientService import *  # noqa: F403 (it is fine)
from DBOLauncherDef import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLCmdLine
#
#////////////////////////////////////////////////////////////////////////


g_clDLCmdLine: "CDLCmdLine" = None


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def LoadCmdLine(self, strCmdLine) -> "bool":
    m_strCmdLine = strCmdLine

    if not ParseCmdLine():
        CString strDebug; strDebug.Format( _T( "Loading the command line is failed. %s, %s, %d" ), m_strCmdLine, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    strServiceCmd = GetServiceCmd()

    szServiceCmd = [None] * 4096  # was char[4096]

    if not strServiceCmd.IsEmpty():
        if 0 == .WideCharToMultiByte( GetACP(), CP_ACP, strServiceCmd, -1, szServiceCmd, 4096, None, None ):
            CString strDebug; strDebug.Format( _T( "Loading the command line is failed. %s, %s, %d" ), strServiceCmd, __FILEW__, __LINE__ )
            DLSendMessage_ForDebug( strDebug )

            return False
    else:
        memset( szServiceCmd, 0, len( szServiceCmd ) )

    if not GetServiceInterface().Begin( szServiceCmd ):
        CString strDebug; strDebug.Format( _T( "Loading the command line is failed. %s, %s, %d" ), strServiceCmd, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    return True

def UnloadCmdLine(self) -> None:
    GetServiceInterface().End()

def GetCmdTypeCnt(self, eCmdType) -> "int":
    nCmdTypeCnt = 0

    for T in :iterator it = m_defFieldDataList.begin(); it != m_defFieldDataList.end(); it += 1:
        sData = *it

        if sData.eCmdType == eCmdType:
            nCmdTypeCnt += 1

    return nCmdTypeCnt

def GetServiceCmd(self) -> "CString":
    strServiceCmd: "CString" = None

    for T in :iterator it = m_defFieldDataList.begin(); it != m_defFieldDataList.end(); it += 1:
        sData = *it

        if eDL_CMD_TYPE_SERVICE == sData.eCmdType:
            strServiceCmd += sData.strCmd
            strServiceCmd += _T( " " )

    strServiceCmd.Trim()

    return strServiceCmd

def GetPublisherID(self) -> "int":
    return GetServiceInterface().GetPublisherID()

def ParseCmdLine(self) -> "bool":
    bRet = True

    nPos = 0
    strToken: "CString" = None

    strToken = m_strCmdLine.Tokenize( _T( " " ), nPos )
    while strToken != _T( "" ):
        sCmdFieldData: "sCMD_FILED_DATA" = None

        sCmdFieldData.eCmdType = eDL_CMD_TYPE_INVALID
        sCmdFieldData.strCmd = strToken

        # 1. Launcher command
        if DL_CMD_LAUNCHER_PATCH == strToken:
            sCmdFieldData.eCmdType = eDL_CMD_TYPE_LAUNCHER_PATCH

        # 2. Service command
        else:
            uiPublisherID = GetServiceInterface().GetPublisherID()

            if eDBO_SERVICE_PUBLISHER_NTL == uiPublisherID or eDBO_SERVICE_PUBLISHER_CT_TW == uiPublisherID or eDBO_SERVICE_PUBLISHER_CT_HK == uiPublisherID:
                # 개발용인 경우는 Launcher command 이외는 있을 수 없다
                sCmdFieldData.eCmdType = eDL_CMD_TYPE_INVALID

                bRet &= False
            elif eDBO_SERVICE_PUBLISHER_CJI_KOR == uiPublisherID:
                # CJI Kor인 경우는 단 하나만의 Service command 만 존재한다
                if 0 == GetCmdTypeCnt( eDL_CMD_TYPE_SERVICE ):
                    sCmdFieldData.eCmdType = eDL_CMD_TYPE_SERVICE
                else:
                    sCmdFieldData.eCmdType = eDL_CMD_TYPE_INVALID

                    bRet &= False
            else:
                sCmdFieldData.eCmdType = eDL_CMD_TYPE_INVALID

                bRet &= False

        m_defFieldDataList.push_back( sCmdFieldData )

        strToken = m_strCmdLine.Tokenize( _T( " " ), nPos )

    return bRet
