# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLDownLoadSys.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLDownLoadSys.cpp` (306 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLDownLoadSys.cpp
# Author		:
# Copyright		: (주)NTL
# Date			:
# Abstract		:
#
# Desc         : Http Protocol 을 이용한 다운로드 시스템
#


from StdAfx import *  # noqa: F403 (it is fine)
from afxinet import *  # noqa: F403 (it is fine)
from DLDownLoadSys import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLDownLoadSys
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_bPendingDestroy = False

def __del__(self):
    Delete()

def Create(self) -> "bool":
    Delete()

    return True

def Delete(self) -> None:
    pass  # TODO(snake): port the rest of this

def DLMessageProc(self, eMsg, pData) -> None:
    if eDL_EVENT_DO_DOWNLOAD == eMsg:
        pEvtData = pData

        bRet = DoDownload( pEvtData.strDownloadServerName, pEvtData.strDownloadServerPath, pEvtData.strDownloadFileName, pEvtData.strClientPath, pEvtData.strClientFileName )

        if bRet:
            pEvtData.eResult = sDL_ED_DO_DOWNLOAD.eRESULT_SUCCESS
        else:
            if m_bPendingDestroy:
                pEvtData.eResult = sDL_ED_DO_DOWNLOAD.eRESULT_USER_EXIT
            else:
                pEvtData.eResult = sDL_ED_DO_DOWNLOAD.eRESULT_ERROR
    elif eDL_EVENT_USER_EXIT == eMsg:
        m_bPendingDestroy = True

def DoDownload(self, strServerName, strServerPath, strServerFileName, strClientPath, strClientFileName) -> "bool":
    DL_RF_ERROR_CONNECTION_FAILED = (1)
    DL_RF_ERROR_OPENREQUEST_FAILED = (2)
    DL_RF_ERROR_SENDREQUEST_FAILED = (3)
    DL_RF_ERROR_QUERYINFOSTATUS_FAILED = (4)
    DL_RF_ERROR_QUERYINFOSTATUS_RESULT_FAILED = (5)
    DL_RF_ERROR_QURERYINFO_FAILED = (6)
    DL_RF_ERROR_SAVEFILEOPEN_FAILED = (7)
    DL_RF_ERROR_NOT_SAME_FILESIZE = (8)
    DL_RF_USER_EXIT = (9)

    #////////////////////////////////////////////////////////////////////////
    #
    # 경로 설정
    #
    #////////////////////////////////////////////////////////////////////////

    strServerFullPathFileName = strServerPath
    AttachBackSlash( strServerFullPathFileName )
    strServerFullPathFileName += strServerFileName

    # HTTP에서는 \을 쓰지않는다. RTPatch 내부에서 나온 파일명이 \으로 경로를 표시하기때문에 /으로 변경해준다.
    strServerFullPathFileName.Replace( _T( "\\" ), _T( "/" ) )

    strClientFullPathFileName = strClientPath
    if strClientFullPathFileName.GetLength() > 0:
        AttachBackSlash( strClientFullPathFileName )
    strClientFullPathFileName += strClientFileName

    # Server full path file name 규약과 맞춰준다
    strClientFullPathFileName.Replace( _T( "\\" ), _T( "/" ) )

    INetSession: "CInternetSession" = None
    pHTTPConnection = None
    pHTTPFile = None

    try:
        if m_bPendingDestroy:
            raise Exception(CInternetException( DL_RF_USER_EXIT ))

        #////////////////////////////////////////////////////////////////////////
        #
        # HTTP 연결
        #
        #////////////////////////////////////////////////////////////////////////

        pHTTPConnection = INetSession.GetHttpConnection( strServerName, INTERNET_FLAG_DONT_CACHE, INTERNET_INVALID_PORT_NUMBER, None, None )

        if None == pHTTPConnection:
            raise Exception(CInternetException( DL_RF_ERROR_CONNECTION_FAILED ))

        pHTTPFile = pHTTPConnection.OpenRequest( CHttpConnection.HTTP_VERB_GET, strServerFullPathFileName )

        if None == pHTTPFile:
            raise Exception(CInternetException( DL_RF_ERROR_OPENREQUEST_FAILED ))

        if not pHTTPFile.SendRequest():
            raise Exception(CInternetException( DL_RF_ERROR_SENDREQUEST_FAILED ))

        dwRet: "DWORD" = None
        if not pHTTPFile.QueryInfoStatusCode( dwRet ):
            raise Exception(CInternetException( DL_RF_ERROR_QUERYINFOSTATUS_FAILED ))

        if HTTP_STATUS_OK == dwRet:
            #////////////////////////////////////////////////////////////////////////
            #
            # 저장할 파일을 위한 선행 작업
            #
            #////////////////////////////////////////////////////////////////////////

            # 저장할 파일이 이미 존재하면 속성을 Normal로 바꾼다
            SetFileAttributes( strClientFullPathFileName, FILE_ATTRIBUTE_NORMAL )

            #////////////////////////////////////////////////////////////////////////
            #
            # 파일 다운로드 및 저장
            #
            #////////////////////////////////////////////////////////////////////////

            strQueryBuffer: "CString" = None

            if not pHTTPFile.QueryInfo( HTTP_QUERY_CONTENT_LENGTH, strQueryBuffer, None ):
                raise Exception(CInternetException( DL_RF_ERROR_QURERYINFO_FAILED ))

            uiDownloadFileSize = _tstoi( strQueryBuffer )

            pSaveFile = CFile

            if not pSaveFile.Open( strClientFullPathFileName, CFile.modeCreate | CFile.modeWrite ):
                raise Exception(CInternetException( DL_RF_ERROR_SAVEFILEOPEN_FAILED ))

            downBuffer = [None] * 4096  # was char[4096]
            uiFileSaveSize = 0

            uiFileRead = pHTTPFile.Read( downBuffer, 4096 )

            while uiFileRead > 0:
                uiFileSaveSize += uiFileRead
                pSaveFile.Write( downBuffer, uiFileRead )

                sDownloadNfy: "sDL_ED_DOWNLOADING_NFY" = None
                sDownloadNfy.strFileName = strServerFileName
                sDownloadNfy.uiFileSize = uiDownloadFileSize
                sDownloadNfy.uiCurUpdateSize = uiFileSaveSize

                DLSendEvent( eDL_EVENT_DOWNLOADING_NFY, sDownloadNfy )

                if m_bPendingDestroy:
                    pSaveFile.Close()

                    del pSaveFile

                    raise Exception(CInternetException( DL_RF_USER_EXIT ))

                uiFileRead = pHTTPFile.Read( downBuffer, 4096 )

            pSaveFile.Close()

            del pSaveFile

            if uiDownloadFileSize != uiFileSaveSize:
                raise Exception(CInternetException( DL_RF_ERROR_NOT_SAME_FILESIZE ))
        else:
            raise Exception(CInternetException( DL_RF_ERROR_QUERYINFOSTATUS_RESULT_FAILED ))

        pHTTPFile.Close()
        del pHTTPFile

        pHTTPConnection.Close()
        del pHTTPConnection
    except Exception:  # was catch(CInternetException* pEx)
        if pHTTPFile:
            pHTTPFile.Close()
            del pHTTPFile

        if pHTTPConnection:
            pHTTPConnection.Close()
            del pHTTPConnection

        INetSession.Close()

        strDebug: "CString" = None

        match pEx.m_dwError:
            case DL_RF_ERROR_CONNECTION_FAILED:
                case DL_RF_ERROR_OPENREQUEST_FAILED:
                    case DL_RF_ERROR_SENDREQUEST_FAILED:
                        case DL_RF_ERROR_QUERYINFOSTATUS_FAILED:
                            case DL_RF_ERROR_QUERYINFOSTATUS_RESULT_FAILED:
                                case DL_RF_ERROR_QURERYINFO_FAILED:
                                    case DL_RF_ERROR_SAVEFILEOPEN_FAILED:
                                        case DL_RF_ERROR_NOT_SAME_FILESIZE:
                                            strDebug.Format( _T( "Downloading the file is failed. %d, %s, %s, %s, %d" ), pEx.m_dwError, strServerFullPathFileName, strClientFullPathFileName, __FILEW__, __LINE__ )

                                            DLSendMessage_ForDebug( strDebug )
            break

            case DL_RF_USER_EXIT:
                pass  # TODO(snake): port the rest of this
            break

            case _:
                szError = [None] * 4096  # was TCHAR[4096]
                pEx.GetErrorMessage( szError, 4096 )

                strDebug.Format( _T( "Downloading the file is failed. %s, %s, %s, %s, %d" ), szError, strServerFullPathFileName, strClientFullPathFileName, __FILEW__, __LINE__ )

                DLSendMessage_ForDebug( strDebug )
            break

        pEx.Delete()

        return False

    INetSession.Close()

    return True
