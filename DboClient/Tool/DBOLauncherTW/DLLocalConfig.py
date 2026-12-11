# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLLocalConfig.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLLocalConfig.cpp` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLLocalConfig.cpp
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
from DLLocalConfig import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLLocalConfig
#
#////////////////////////////////////////////////////////////////////////


LAUNCHER_INIT_CONNECTION_SERVER_IP = _T( "CONFIG/INIT_CONNECTION_SVR_IP" )
LAUNCHER_INIT_CONNECTION_SERVER_PATH = _T( "CONFIG/INIT_CONNECTION_SVR_PATH" )
LAUNCHER_INIT_CONNECTION_SERVER_FILENAME = _T( "CONFIG/INIT_CONNECTION_SVR_FILENAME" )


g_clDLLocalConfig: "CDLLocalConfig" = None


def Load(self, strPath) -> "bool":
    doc: "CNtlXMLDoc" = None
    if not doc.Create():
        CString strDebug; strDebug.Format( _T( "Loading the configure is failed. %s, %s, %d" ), strPath, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    pPath = strPath

    if not doc.Load( pPath ):
        CString strDebug; strDebug.Format( _T( "Loading the configure is failed. %s, %s, %d" ), strPath, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    szBuffer = [ 0, ]

    #////////////////////////////////////////////////////////////////////////
    #
    #	런처 초기 접속 서버 IP
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( LAUNCHER_INIT_CONNECTION_SERVER_IP, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, LAUNCHER_INIT_CONNECTION_SERVER_IP, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strInitConnectionIP = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	런처 초기 접속 서버 Path
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( LAUNCHER_INIT_CONNECTION_SERVER_PATH, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, LAUNCHER_INIT_CONNECTION_SERVER_PATH, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strInitConnectionPath = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	런처 초기 접속 서버 FileName
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( LAUNCHER_INIT_CONNECTION_SERVER_FILENAME, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, LAUNCHER_INIT_CONNECTION_SERVER_FILENAME, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strInitConnectionFileName = szBuffer

    return True

def GetInitConnectionSvrIP(self) -> "CString":
    return m_strInitConnectionIP

def GetInitConnectionSvrPath(self) -> "CString":
    return m_strInitConnectionPath

def GetInitConnectionSvrFileName(self) -> "CString":
    return m_strInitConnectionFileName
