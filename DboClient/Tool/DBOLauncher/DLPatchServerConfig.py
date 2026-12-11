# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLPatchServerConfig.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLPatchServerConfig.cpp` (305 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLPatchServerConfig.cpp
# Author		: agebreak
# Copyright		: (주)NTL
# Date			: 2007. 10. 4.
# Abstract		:
#
# Desc          : Patch Server에 존재하는 PatchServerConfig.XML 파일의 내용을
# 읽어서 분석하는 클래스
#


from StdAfx import *  # noqa: F403 (it is fine)
from DLPatchServerConfig import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)


NODE_SERVER_CAPTION_NAME = _T( "PATCH_SERVER_CONFIG/PATCH_CAPTION_NAME" )

NODE_SERVER_WEB_PATCH_HISTORY_PATH = _T( "PATCH_SERVER_CONFIG/PATCH_WEB_PATCH_HISTORY_PATH" )

NODE_SERVER_LANGUAGE_SVR_IP = _T( "PATCH_SERVER_CONFIG/PATCH_LANGUAGE_SVR_IP" )
NODE_SERVER_LANGUAGE_SVR_PATH = _T( "PATCH_SERVER_CONFIG/PATCH_LANGUAGE_SVR_PATH" )
NODE_SERVER_LANGUAGE_SVR_FILENAME = _T( "PATCH_SERVER_CONFIG/PATCH_LANGUAGE_SVR_FILENAME" )

NODE_SERVER_PATCH_SVR_MASTER_MODE = _T( "PATCH_SERVER_CONFIG/PATCH_PATCH_SVR_MASTER_MODE" )
NODE_SERVER_PATCH_SVR_ENABLE = _T( "PATCH_SERVER_CONFIG/PATCH_PATCH_SVR_ENABLE" )
NODE_SERVER_PATCH_SVR_IP = _T( "PATCH_SERVER_CONFIG/PATCH_PATCH_SVR_IP" )
NODE_SERVER_PATCH_SVR_PATH = _T( "PATCH_SERVER_CONFIG/PATCH_PATCH_SVR_PATH" )
NODE_SERVER_PATCH_SVR_FILENAME = _T( "PATCH_SERVER_CONFIG/PATCH_PATCH_SVR_FILENAME" )

NODE_SERVER_INTEGRITY_SVR_ENABLE = _T( "PATCH_SERVER_CONFIG/PATCH_INTEGRITY_SVR_ENABLE" )
NODE_SERVER_INTEGRITY_SVR_IP = _T( "PATCH_SERVER_CONFIG/PATCH_INTEGRITY_SVR_IP" )
NODE_SERVER_INTEGRITY_SVR_PATH = _T( "PATCH_SERVER_CONFIG/PATCH_INTEGRITY_SVR_PATH" )
NODE_SERVER_INTEGRITY_SVR_FILENAME = _T( "PATCH_SERVER_CONFIG/PATCH_INTEGRITY_SVR_FILENAME" )


#////////////////////////////////////////////////////////////////////////
#
# CDLPatchServerConfig
#
#////////////////////////////////////////////////////////////////////////


g_clDLPatchServerConfig: "CDLPatchServerConfig" = None


def __init__(self):
    m_bPatchMasterMode = False
    m_bPatchSvrEnable = False
    m_bIntegritySvrEnable = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def LoadServerConfigFile(self, strPath) -> "bool":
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
    #	Caption name
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( NODE_SERVER_CAPTION_NAME, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_CAPTION_NAME, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strCaptionName = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	런처에서 웹페이지에 패치 정보를 출력하기 위해 사용되는 정보
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( NODE_SERVER_WEB_PATCH_HISTORY_PATH, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_WEB_PATCH_HISTORY_PATH, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strWebPatchHistoryPath = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	런처에서 출력되는 문자열을 관리하기 위한 정보
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( NODE_SERVER_LANGUAGE_SVR_IP, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_LANGUAGE_SVR_IP, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strLanguageSvrIP = szBuffer

    if not doc.GetDataWithXPath( NODE_SERVER_LANGUAGE_SVR_PATH, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_LANGUAGE_SVR_PATH, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strLanguageSvrPath = szBuffer

    if not doc.GetDataWithXPath( NODE_SERVER_LANGUAGE_SVR_FILENAME, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_LANGUAGE_SVR_FILENAME, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strLanguageSvrFileName = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	패치 관련 정보
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( NODE_SERVER_LANGUAGE_SVR_IP, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_LANGUAGE_SVR_IP, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strLanguageSvrIP = szBuffer

    if not doc.GetDataWithXPath( NODE_SERVER_LANGUAGE_SVR_PATH, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_LANGUAGE_SVR_PATH, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strLanguageSvrPath = szBuffer

    if not doc.GetDataWithXPath( NODE_SERVER_LANGUAGE_SVR_FILENAME, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_LANGUAGE_SVR_FILENAME, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strLanguageSvrFileName = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	패치 관련 정보
    #
    #////////////////////////////////////////////////////////////////////////

    if doc.GetDataWithXPath( NODE_SERVER_PATCH_SVR_MASTER_MODE, szBuffer, 4096 ):
        CString strMasterMode( szBuffer )

        strMasterMode.MakeUpper()

        if strMasterMode == _T("TRUE"):
            m_bPatchMasterMode = True
        else:
            m_bPatchMasterMode = False
    else:
        m_bPatchMasterMode = False

    if not doc.GetDataWithXPath( NODE_SERVER_PATCH_SVR_ENABLE, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_PATCH_SVR_ENABLE, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_bPatchSvrEnable = _tstoi( szBuffer ) ? True : False

    if not doc.GetDataWithXPath( NODE_SERVER_PATCH_SVR_IP, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_PATCH_SVR_IP, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strPatchSvrIP = szBuffer

    if not doc.GetDataWithXPath( NODE_SERVER_PATCH_SVR_PATH, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_PATCH_SVR_PATH, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strPatchSvrPath = szBuffer

    if not doc.GetDataWithXPath( NODE_SERVER_PATCH_SVR_FILENAME, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_PATCH_SVR_FILENAME, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strPatchSvrFileName = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	무결성 관련 정보
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( NODE_SERVER_INTEGRITY_SVR_ENABLE, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_INTEGRITY_SVR_ENABLE, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_bIntegritySvrEnable = _tstoi( szBuffer ) ? True : False

    if not doc.GetDataWithXPath( NODE_SERVER_INTEGRITY_SVR_IP, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_INTEGRITY_SVR_IP, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strIntegritySvrIP = szBuffer

    if not doc.GetDataWithXPath( NODE_SERVER_INTEGRITY_SVR_PATH, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_INTEGRITY_SVR_PATH, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strIntegritySvrPath = szBuffer

    if not doc.GetDataWithXPath( NODE_SERVER_INTEGRITY_SVR_FILENAME, szBuffer, 4096 ):
        CString strDebug; strDebug.Format( _T( "Can not find the node or attributes. %s, %s, %s, %d" ), strPath, NODE_SERVER_INTEGRITY_SVR_FILENAME, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    m_strIntegritySvrFileName = szBuffer

    return True
