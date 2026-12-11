# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlHttpDownLoader.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/NtlHttpDownLoader.cpp` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from afxinet import *  # noqa: F403 (it is fine)
from NtlHttpDownLoader import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def RequestFile(self, pszServerName, pszServerPath, pszServerFileName, pszClientPath, pszClientFileName) -> "BOOL":
    SetActive(True)

    INetSession: "CInternetSession" = None
    pHttpConnection = None
    pFile = None
    pSaveFile = None

    nFileSize = 0
    nFileSaveSize = 0
    bSuccess = True

    strServerFullPathFileName = pszServerPath
    strServerFullPathFileName += "/"
    strServerFullPathFileName += pszServerFileName
    strServerFullPathFileName.Replace("\\", "/")  # HTTP에서는 \을 쓰지않는다. RTPatch 내부에서 나온 파일명이 \으로 경로를 표시하기때문에 /으로 변경해준다.

    strClientFullPathFileName = pszClientPath
    if strClientFullPathFileName.GetLength():
        strClientFullPathFileName += "/"
    strClientFullPathFileName += pszClientFileName
    strClientFullPathFileName.Replace("\\", "/")

    try:
        pHttpConnection = INetSession.GetHttpConnection(pszServerName)
        pFile = pHttpConnection.OpenRequest( CHttpConnection.HTTP_VERB_GET,strServerFullPathFileName)
        pFile.SendRequest()

        dwRet: "DWORD" = None
        pFile.QueryInfoStatusCode(dwRet)

        downBuffer = [None] * 1024  # was BYTE[1024]
        szBuf = [0,]
        if dwRet == HTTP_STATUS_OK:
            pSaveFile = CFile

            #Directory가 없는 경우 File이 생성 안됨, 외부에서 Directory를 생성해 주고 있음
            CreateDirectoryFromFullPath(strClientFullPathFileName)

            ex: "CFileException" = None
            if not pSaveFile.Open( strClientFullPathFileName, CFile.modeCreate | CFile.modeWrite, ex ):
                bResult = False
                szBuf = [0,]
                ex.GetErrorMessage(szBuf, len(szBuf))

                if ex.m_cause == CFileException.accessDenied:
                    # 파일이 읽기전용이어서 열리지 않을수도 있다. 그래서 파일을 미리 읽기전용을 해제한다.
                    fileStatus: "CFileStatus" = None
                    fileStatus.m_attribute = 0x00
                    CFile.SetStatus(strClientFullPathFileName, fileStatus)
                    if pSaveFile.Open( strClientFullPathFileName, CFile.modeCreate | CFile.modeWrite, ex ):
                        bResult = True

                if not bResult:
                    INetSession.Close()
                    SetActive(False)
                    return False

            chQueryBuffer = [None] * 1024  # was TCHAR[1024]
            nQueryBuffer = 1024
            pFile.QueryInfo( HTTP_QUERY_CONTENT_LENGTH, chQueryBuffer, nQueryBuffer, None)
            nFileSize = _tstoi( chQueryBuffer )

            nRead = 0
            nRead = pFile.Read(downBuffer, 1024)
            while nRead > 0:
                nFileSaveSize += nRead
                pSaveFile.Write( downBuffer, nRead)

                #Current 상태를 보낸다.
                sDLCompleteThisFileMsg: "EventDLCompleteThisFileMsg" = None
                sDLCompleteThisFileMsg.pszFileName = pszServerFileName
                sDLCompleteThisFileMsg.uiFileSize = nFileSize
                sDLCompleteThisFileMsg.uiComplete = nFileSaveSize
                SendEvent(EVENT_DL_COMPLETE_THIS_FILE, sDLCompleteThisFileMsg)

                SendEvent(EVENT_DL_DEAFULT_MSG_PUMP, None)

                if GetAbort() == True:
                    break
                nRead = pFile.Read(downBuffer, 1024)

            if GetAbort() == False:
                ASSERT( nFileSize == nFileSaveSize )
                #파일을 제대로 받지 못했음
                if nFileSize != nFileSaveSize:
                    sTextMsg: "EventDLTextMsg" = None
                    sTextMsg.pszMessage = pszServerFileName
                    SendEvent(EVENT_DL_ERROR_SERVER_FILE_DOWN, sTextMsg)
                    bSuccess = False

            pSaveFile.Close()
            if pSaveFile != None:
                del pSaveFile
                pSaveFile = None
        else:
            sTextMsg: "EventDLTextMsg" = None
            sTextMsg.pszMessage = pszServerFileName
            SendEvent(EVENT_DL_ERROR_SERVER_FILE_DOWN, sTextMsg)
            bSuccess = False

        pFile.Close()
        del pFile

        pHttpConnection.Close()
        del pHttpConnection
    except Exception:  # was catch(CInternetException *pEx)
        #pEx->ReportError();
        SendEvent(EVENT_DL_ERROR_SERVER_CONNECT, None)
        pEx.Delete()
        bSuccess = False

    INetSession.Close()
    SetActive(False)

    if GetAbort() == True:
        SetPendingDestroy(True)
        bSuccess = True

    return bSuccess
