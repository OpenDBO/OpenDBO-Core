# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLDownLoadSys.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLDownLoadSys.cpp` (314 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLDownLoadSys.cpp
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : HTTP download of the CT_TW build. Unlike the MFC
* CHttpConnection version it talks to WinInet directly
* and has a "Range:" resume path. The local
* file is deleted before the size check, so in practice the
* resume path is never taken
self mirrors the retail code.
*
*****************************************************************************/


from StdAfx import *  # noqa: F403 (it is fine)
import wininet  # surely this is on PyPI
from afxinet import *  # noqa: F403 (it is fine)
from DLDownLoadSys import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)


# #pragma comment( lib, "wininet.lib" )


DL_RF_ERROR_OPEN_FAILED = (1)
DL_RF_ERROR_QUERYINFO_FAILED = (2)
DL_RF_ERROR_QUERYDATA_FAILED = (3)
DL_RF_ERROR_READFILE_FAILED = (4)
DL_RF_USER_EXIT = (5)
DL_RF_ERROR_SAVEFILEOPEN_FAILED = (6)

DL_DOWNLOAD_BUFFER_SIZE = (64 * 1024)


s_abyDownloadBuffer = [None] * DL_DOWNLOAD_BUFFER_SIZE  # was char[DL_DOWNLOAD_BUFFER_SIZE]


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

        bRet = DoDownload( m_bPendingDestroy, pEvtData.strDownloadServerName, pEvtData.strDownloadServerPath, pEvtData.strDownloadFileName, pEvtData.strClientPath, pEvtData.strClientFileName )

        if bRet:
            pEvtData.eResult = sDL_ED_DO_DOWNLOAD.eRESULT_SUCCESS
        else:
            pEvtData.eResult = m_bPendingDestroy ? sDL_ED_DO_DOWNLOAD.eRESULT_USER_EXIT : sDL_ED_DO_DOWNLOAD.eRESULT_ERROR
    elif eDL_EVENT_USER_EXIT == eMsg:
        m_bPendingDestroy = True

def DoDownload(self, pbPendingDestroy, strServerName, strServerPath, strServerFileName, strClientPath, strClientFileName) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    #
    # 경로 설정
    #
    #////////////////////////////////////////////////////////////////////////

    strURL = _T( "http://" )
    strURL += strServerName
    if strURL.IsEmpty() or strURL[strURL.GetLength() - 1] != _T( '\\' ):
        strURL += _T( "\\" )
    strURL += strServerPath
    if strURL.IsEmpty() or strURL[strURL.GetLength() - 1] != _T( '\\' ):
        strURL += _T( "\\" )
    strURL += strServerFileName

    # HTTP에서는 \을 쓰지않는다.
    strURL.Replace( _T( "\\" ), _T( "/" ) )

    strClientFullPathFileName = strClientPath
    if strClientFullPathFileName.GetLength() > 0 and strClientFullPathFileName[strClientFullPathFileName.GetLength() - 1] != _T( '\\' ):
        strClientFullPathFileName += _T( "\\" )
    strClientFullPathFileName += strClientFileName
    strClientFullPathFileName.Replace( _T( "\\" ), _T( "/" ) )

    hInternet = None
    hURL = None
    pSaveFile = None

    try:
        if *pbPendingDestroy:
            raise Exception(CInternetException( DL_RF_USER_EXIT ))

        hInternet = .InternetOpen( _T( "HTTP" ), INTERNET_OPEN_TYPE_PRECONFIG, None, None, 0 )
        if None == hInternet:
            raise Exception(CInternetException( DL_RF_ERROR_OPEN_FAILED ))

        hURL = .InternetOpenUrl( hInternet, strURL, None, 0, INTERNET_FLAG_RELOAD, 0 )
        if None == hURL:
            raise Exception(CInternetException( DL_RF_ERROR_OPEN_FAILED ))

        szContentLength = [ 0, ]
        dwBufferLength = MAX_PATH
        dwIndex = 0
        if not .HttpQueryInfo( hURL, HTTP_QUERY_CONTENT_LENGTH, szContentLength, dwBufferLength, dwIndex ):
            raise Exception(CInternetException( DL_RF_ERROR_QUERYINFO_FAILED ))

        # 저장할 파일이 이미 존재하면 지운다
        if -1 != _waccess( strClientFullPathFileName, 0 ):
            .SetFileAttributes( strClientFullPathFileName, FILE_ATTRIBUTE_NORMAL )
            .DeleteFile( strClientFullPathFileName )

        uiDownloadFileSize = _wtoi( szContentLength )
        uiFileSaveSize = 0

        pExistFile = None
        _wfopen_s( pExistFile, strClientFullPathFileName, _T( "r" ) )

        if pExistFile:
            # 이어 받기
            fseek( pExistFile, 0, SEEK_END )
            uiFileSaveSize = ftell( pExistFile )
            fclose( pExistFile )

            .InternetCloseHandle( hURL )
            hURL = None
            .InternetCloseHandle( hInternet )

            hInternet = .InternetOpen( _T( "HTTP" ), INTERNET_OPEN_TYPE_PRECONFIG, None, None, 0 )
            if None == hInternet:
                raise Exception(CInternetException( DL_RF_ERROR_OPEN_FAILED ))

            strRange: "CString" = None
            strRange.Format( _T( "Range:bytes=%d-" ), uiFileSaveSize )

            hURL = .InternetOpenUrl( hInternet, strURL, strRange, strRange.GetLength(), INTERNET_FLAG_RELOAD, 0 )
            if None == hURL:
                raise Exception(CInternetException( DL_RF_ERROR_OPEN_FAILED ))

            pSaveFile = CFile
            if not pSaveFile.Open( strClientFullPathFileName, CFile.modeCreate | CFile.modeNoTruncate | CFile.modeWrite | CFile.shareDenyWrite ):
                raise Exception(CInternetException( DL_RF_ERROR_SAVEFILEOPEN_FAILED ))

            pSaveFile.SeekToEnd()
        else:
            pSaveFile = CFile
            if not pSaveFile.Open( strClientFullPathFileName, CFile.modeCreate | CFile.modeWrite | CFile.shareDenyWrite ):
                raise Exception(CInternetException( DL_RF_ERROR_SAVEFILEOPEN_FAILED ))

        #////////////////////////////////////////////////////////////////////////
        #
        # 파일 다운로드 및 저장
        #
        #////////////////////////////////////////////////////////////////////////

        dwRead = 0

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            dwAvailable = 0
            if not .InternetQueryDataAvailable( hURL, dwAvailable, 0, 0 ):
                raise Exception(CInternetException( DL_RF_ERROR_QUERYDATA_FAILED ))

            if dwAvailable > DL_DOWNLOAD_BUFFER_SIZE:
                dwAvailable = DL_DOWNLOAD_BUFFER_SIZE

            if not .InternetReadFile( hURL, s_abyDownloadBuffer, dwAvailable, dwRead ):
                raise Exception(CInternetException( DL_RF_ERROR_READFILE_FAILED ))

            if dwRead > 0:
                pSaveFile.Write( s_abyDownloadBuffer, dwRead )

                uiFileSaveSize += dwRead

                sDownloadNfy: "sDL_ED_DOWNLOADING_NFY" = None
                sDownloadNfy.strFileName = strServerFileName
                sDownloadNfy.uiFileSize = uiDownloadFileSize
                sDownloadNfy.uiCurUpdateSize = uiFileSaveSize
                sDownloadNfy.bShowComplete = True
                DLSendEvent( eDL_EVENT_DOWNLOADING_NFY, sDownloadNfy )

            if *pbPendingDestroy:
                raise Exception(CInternetException( DL_RF_USER_EXIT ))
        while dwRead > 0:

            sDownloadNfy: "sDL_ED_DOWNLOADING_NFY" = None
        sDownloadNfy.strFileName = strServerFileName
        sDownloadNfy.uiFileSize = uiDownloadFileSize
        sDownloadNfy.uiCurUpdateSize = uiFileSaveSize
        sDownloadNfy.bShowComplete = True
        DLSendEvent( eDL_EVENT_DOWNLOADING_NFY, sDownloadNfy )

        pSaveFile.Close()
        del pSaveFile
        pSaveFile = None

        .InternetCloseHandle( hURL )
        .InternetCloseHandle( hInternet )
    except Exception:  # was catch(CInternetException* pEx)
        if pSaveFile:
            pSaveFile.Abort()
            del pSaveFile

        if hInternet:
            .InternetCloseHandle( hInternet )

        if hURL:
            .InternetCloseHandle( hURL )

        if DL_RF_USER_EXIT != pEx.m_dwError:
            strDebug: "CString" = None
            strDebug.Format( _T( "Downloading the file is failed. %d, %s, %s, %s, %d" ), pEx.m_dwError, strURL, strClientFullPathFileName, __FILEW__, __LINE__ )
            DLSendMessage_ForDebug( strDebug )

        pEx.Delete()

        return False

    return True
