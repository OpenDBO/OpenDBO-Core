# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLState.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLState.cpp` (985 lines of C++)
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
* File : DLState.cpp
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
from DLState import *  # noqa: F403 (it is fine)
from DBOLauncherDef import *  # noqa: F403 (it is fine)
from DLMessageDef import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)
from DLLauncherDevMaster import *  # noqa: F403 (it is fine)
from DLLocalConfig import *  # noqa: F403 (it is fine)
from DLPatchServerConfig import *  # noqa: F403 (it is fine)
from DLPatchInfo import *  # noqa: F403 (it is fine)
from DLCmdLine import *  # noqa: F403 (it is fine)
from DBOLauncher import *  # noqa: F403 (it is fine)
from DLIntegritySys import *  # noqa: F403 (it is fine)
from MD5ChekSumErrCode import *  # noqa: F403 (it is fine)
from NtlUnzip import *  # noqa: F403 (it is fine)
from DLAutoIntegrity import *  # noqa: F403 (it is fine)
from NtlClientService import *  # noqa: F403 (it is fine)


g_szDLCurrentDirectory = [ 0, ]


#////////////////////////////////////////////////////////////////////////
#
# CDLStateBase
#
#////////////////////////////////////////////////////////////////////////


def DLMessageProc(self, eMsg, pData) -> None:
    if eDL_EVENT_USER_EXIT == eMsg:
        ChangeState( eDL_STATE_END, eDL_EXIT_CODE_SUCCESS )
    elif eDL_EVENT_CHANGE_STATE == eMsg:
        pEvtData = pData

        ChangeState( pEvtData.uiState, pEvtData.pData )


#////////////////////////////////////////////////////////////////////////
#
# CDLStateStart
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    .GetCurrentDirectory( 4096, g_szDLCurrentDirectory )

    g_clDLLaucherDevMaster.Load( DL_LAUNCHER_DEV_MASTER_FILE )

    m_uiGoalTime = GetTickCount() + 500

def Update(self) -> None:
    uiCurTime = GetTickCount()

    if m_uiGoalTime < uiCurTime:
        # 1. 임시 폴더 생성 ( 파일 다운로드 및 복사 용도의 폴더 )
        .CreateDirectory( DL_TEMP_PATH, None )

        # 2. Client가 이미 실행 중인지 검사한다
        if IsMultiOpen( DL_MUTEX_DBO, False ):
            DLSendMessage_ToUser( eDL_MSG_MUTEX_CHECK_CLIENT )

            ChangeState( eDL_STATE_END, eDL_EXIT_CODE_MUTEX_OPEN )

            return

        # 3. Launcher가 이미 실행 중인지 검사한다
        if IsMultiOpen( DL_MUTEX_DBO_LAUNCHER, True ):
            DLSendMessage_ToUser( eDL_MSG_MUTEX_CHECK_LAUNCHER )

            ChangeState( eDL_STATE_END, eDL_EXIT_CODE_MUTEX_OPEN )

            return

        ChangeState( eDL_STATE_SKIN )

def IsMultiOpen(self, strExeName, bCreateMutex) -> "bool":
    if bCreateMutex:
        hMutex = .CreateMutex( None, False, strExeName )

        # NULL 이면 이미 열려있는것이다.
        if None == hMutex or GetLastError() == ERROR_ALREADY_EXISTS:
            return True
    else:
        hMutex = .OpenMutex( None, False, strExeName )

        # NULL이 아니면 이미 열려 있는 것이다.
        if hMutex:
            return True

    return False


#////////////////////////////////////////////////////////////////////////
#
# CDLStateSkin
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    # 1. Local configure를 읽어 들인다
    if not LoadLocalConfig():
        DLSendMessage_ToUser( eDL_MSG_ERROR_NOT_PREPARED_LAUNCHER )

        ChangeState( eDL_STATE_END, eDL_EXIT_CODE_LOCAL_CONFIG_OPEN_ERROR )

        return

    # Offline mode (OpenDBO addition, not in the retail build): skip the
    # server config, the version list and every patch step, create the skin
    # and wait for the user, so the launcher works without a patch server.
    if g_clDLLaucherDevMaster.IsOfflineModeEnable():
        g_clDLPatchHistory.LoadCurVersionList( DL_PATCH_CUR_VER_FILE_NAME )

        if not CreateSkin():
            DLSendMessage_ToUser( eDL_MSG_ERROR_NOT_PREPARED_LAUNCHER )

            ChangeState( eDL_STATE_END, eDL_EXIT_CODE_CREATE_SKIN_ERROR )

            return

        ChangeState( eDL_STATE_IDLE )

        return

    # 2. Server configure를 읽어 들인다
    if not LoadServerConfig():
        DLSendMessage_ToUser( eDL_MSG_ERROR_NOT_PREPARED_LAUNCHER )

        ChangeState( eDL_STATE_END, eDL_EXIT_CODE_SERVER_CONFIG_OPEN_ERROR )

        return

    # 3. Version list를 읽어 들인다
    if not LoadVersionList():
        DLSendMessage_ToUser( eDL_MSG_ERROR_NOT_PREPARED_LAUNCHER )

        ChangeState( eDL_STATE_END, eDL_EXIT_CODE_VERSION_LIST_OPEN_ERROR )

        return

    # 4. Skin을 생성한다
    if not CreateSkin():
        DLSendMessage_ToUser( eDL_MSG_ERROR_NOT_PREPARED_LAUNCHER )

        ChangeState( eDL_STATE_END, eDL_EXIT_CODE_CREATE_SKIN_ERROR )

        return

    ChangeState( eDL_STATE_DISPATCH_DECISION )

def LoadLocalConfig(self) -> "bool":
    return g_clDLLocalConfig.Load( DL_LOCAL_CONFIG_FILE_NAME )

def LoadServerConfig(self) -> "bool":
    sData: "sDL_ED_DO_DOWNLOAD" = None

    sData.strDownloadServerName = g_clDLLocalConfig.GetInitConnectionSvrIP()
    sData.strDownloadServerPath = g_clDLLocalConfig.GetInitConnectionSvrPath()
    sData.strDownloadFileName = g_clDLLocalConfig.GetInitConnectionSvrFileName()
    sData.strClientPath = DL_TEMP_PATH
    sData.strClientFileName = g_clDLLocalConfig.GetInitConnectionSvrFileName()

    DLSendEvent( eDL_EVENT_DO_DOWNLOAD, sData )

    if sDL_ED_DO_DOWNLOAD.eRESULT_SUCCESS != sData.eResult:
        return False

    strServerConfigFileName = sData.strClientPath
    AttachBackSlash( strServerConfigFileName )
    strServerConfigFileName += sData.strClientFileName

    bRet = g_clDLPatchServerConfig.LoadServerConfigFile( strServerConfigFileName )

    .SetFileAttributes( strServerConfigFileName, FILE_ATTRIBUTE_NORMAL )
    .DeleteFile( strServerConfigFileName )

    return bRet

def LoadVersionList(self) -> "bool":
    # 현재 로컬에 가지고 있는 버전 정보를 읽어들인다.
    if not g_clDLPatchHistory.LoadCurVersionList( DL_PATCH_CUR_VER_FILE_NAME ):
        return False

    # 서버에서 가지고 있는 버전 정보를 읽어들인다
    sData: "sDL_ED_DO_DOWNLOAD" = None

    sData.strDownloadServerName = g_clDLPatchServerConfig.GetPatchSvrIP()
    sData.strDownloadServerPath = g_clDLPatchServerConfig.GetPatchSvrPath()
    sData.strDownloadFileName = g_clDLPatchServerConfig.GetPatchSvrFileName()
    sData.strClientPath = DL_TEMP_PATH
    sData.strClientFileName = g_clDLPatchServerConfig.GetPatchSvrFileName()

    DLSendEvent( eDL_EVENT_DO_DOWNLOAD, sData )

    if sDL_ED_DO_DOWNLOAD.eRESULT_SUCCESS != sData.eResult:
        return False

    strServerConfigFileName = sData.strClientPath
    AttachBackSlash( strServerConfigFileName )
    strServerConfigFileName += sData.strClientFileName

    bRet = g_clDLPatchHistory.LoadPatchList( strServerConfigFileName, DL_TEMP_PATH, sData.strDownloadServerPath )

    .SetFileAttributes( strServerConfigFileName, FILE_ATTRIBUTE_NORMAL )
    .DeleteFile( strServerConfigFileName )

    return bRet

def CreateSkin(self) -> "bool":
    sData: "sDL_ED_CREATE_SKIN" = None
    sData.bResult = False
    sData.uiPublisherID = GetServiceInterface().GetPublisherID()
    DLSendEvent( eDL_EVENT_CREATE_SKIN, sData )

    return sData.bResult


#////////////////////////////////////////////////////////////////////////
#
# CDLStateCJIGridDownloadPrepare
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    m_bRequestGridLoad = False

def Update(self) -> None:
    if not m_bRequestGridLoad:
        m_bRequestGridLoad = True

        sData: "sDL_ED_DO_CJI_GRID_LOAD" = None
        DLSendEvent( eDL_EVENT_DO_CJI_GRID_LOAD, sData )

def Exit(self) -> None:
    .SetCurrentDirectory( g_szDLCurrentDirectory )

def DLMessageProc(self, eMsg, pData) -> None:
    if eDL_EVENT_CJI_GRID_LOAD_SUCCESS_NFY == eMsg:
        sData: "sDL_ED_ACTIVE_CJI_GRID_UPDATE_BTN" = None
        DLSendEvent( eDL_EVENT_ACTIVE_CJI_GRID_UPDATE_BTN, sData )
    elif eDL_EVENT_CJI_GRID_LOAD_FAIL_NFY == eMsg:
        pEvtData = pData

        DLSendMessage_ForDebug( pEvtData.strMsg )

        DLSendMessage_ToUser( eDL_MSG_ERROR_CJI_GRID_DOWNLOAD_FAILED )

        ChangeState( eDL_STATE_END, eDL_EXIT_CODE_CJI_GRID_LOAD_ERROR )
    elif eDL_EVENT_CJI_GRID_UPDATE_START == eMsg:
        ChangeState( eDL_STATE_DISPATCH_DECISION )
    else:
        CDLStateBase.DLMessageProc( eMsg, pData )


#////////////////////////////////////////////////////////////////////////
#
# CDLStateDispatchDecision
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    # 1. Patch 가능 여부를 판단한다
    if not g_clDLPatchServerConfig.GetPatchSvrMasterMode() or not g_clDLLaucherDevMaster.IsNoCheckPatchServerEnable():
        if not g_clDLPatchServerConfig.GetPatchSvrEnable():
            DLSendMessage_ToUser( eDL_MSG_PREPARE_NEW_PATCH )

            ChangeState( eDL_STATE_END, eDL_EXIT_CODE_DISABLE_PATCH )

            return

    # 2. 런처 패치 모드로 동작 중인 경우
    if g_clDLCmdLine.GetCmdTypeCnt( CDLCmdLine.eDL_CMD_TYPE_LAUNCHER_PATCH ) > 0:
        ChangeState( eDL_STATE_LAUNCHER_PATCH )

        return

    # 3. 패치 해야할 런처가 존재하는 경우
    if g_clDLPatchHistory.GetNewVerLauncherRtFull():
        ChangeState( eDL_STATE_END, eDL_EXIT_CODE_EXECUTE_COPY_LAUNCHER )

        return

    # 4. 기존 다운로드 런처 존재시 제거
    DeleteFile( DL_LAUNCHER_PATCH_EXE_FILE_NAME )

    # 5. 이전 패치가 실패했다면 무결성 검사부터, 아니면 클라이언트 패치
    if g_clDLAutoIntegrity.IsAutoIntegrity():
        ChangeState( eDL_STATE_INTEGRITY_CHECK )
    else:
        ChangeState( eDL_STATE_CLIENT_PATCH )


#////////////////////////////////////////////////////////////////////////
#
# CDLStateLauncherPatch
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    pLauncherPatchData = g_clDLPatchHistory.GetNewVerLauncherRtFull()

    if pLauncherPatchData:
        sDLData: "sDL_ED_DO_DOWNLOAD" = None

        sDLData.strDownloadServerName = g_clDLPatchServerConfig.GetPatchSvrIP()
        sDLData.strDownloadServerPath = g_clDLPatchServerConfig.GetPatchSvrPath()
        sDLData.strDownloadFileName = pLauncherPatchData.GetServerFileName()
        sDLData.strClientPath = DL_TEMP_PATH
        sDLData.strClientFileName = pLauncherPatchData.GetClientFileName()

        DLSendEvent( eDL_EVENT_DO_DOWNLOAD, sDLData )

        if sDL_ED_DO_DOWNLOAD.eRESULT_ERROR == sDLData.eResult:
            DLSendMessage_ToUser( eDL_MSG_ERROR_DOWNLOAD_FAILED )

            ChangeState( eDL_STATE_END, eDL_EXIT_CODE_LAUNCHER_DOWNLOAD_ERROR )

            return
        elif sDL_ED_DO_DOWNLOAD.eRESULT_USER_EXIT == sDLData.eResult:
            return

        sPatchData: "sDL_ED_DO_PATCH" = None

        sPatchData.strPatchSrcPath = pLauncherPatchData.GetClientFullPathFileName()
        sPatchData.strPatchDestPath = DL_CUR_PATH

        DLSendEvent( eDL_EVENT_DO_PATCH, sPatchData )

        match sPatchData.eResult:
            case sDL_ED_DO_PATCH::
                eRESULT_WARNING:
                    pass  # TODO(snake): port the rest of this
            case sDL_ED_DO_PATCH::
                eRESULT_ERROR:
                    pass  # TODO(snake): port the rest of this
                DLSendMessage_ToUser( eDL_MSG_ERROR_PATCH_FAILED )

                ChangeState( eDL_STATE_END, eDL_EXIT_CODE_LAUNCHER_PATCH_ERROR )
            return

            case sDL_ED_DO_PATCH::
                eRESULT_USER_EXIT:
                    pass  # TODO(snake): port the rest of this
            return

        g_clDLPatchHistory.SetCurVerLauncher( pLauncherPatchData.GetVersion() )

        sUpdateData: "sDL_ED_UPDATE_VERSION_NFY" = None
        sUpdateData.strClinetVer = g_clDLPatchHistory.GetCurVerClient().Get()
        sUpdateData.strDate = g_clDLPatchHistory.GetPatchFileDate()
        sUpdateData.strLauncherVer = g_clDLPatchHistory.GetCurVerLauncher().Get()
        DLSendEvent( eDL_EVENT_UPDATE_VERSION_NFY, sUpdateData )

    ChangeState( eDL_STATE_END, eDL_EXIT_CODE_EXECUTE_NEW_LAUNCHER )


#////////////////////////////////////////////////////////////////////////
#
# CDLStateClientPatch
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    m_nPatchStep = ePATCH_STEP_RT_PATCH

def Update(self) -> None:
    match m_nPatchStep:
        case ePATCH_STEP_RT_PATCH:
            m_nPatchStep = ePATCH_STEP_RT_PATCH_DONE

            DoRtPatch()
        break

        case ePATCH_STEP_CJI_GRID_PREPARE:
            m_nPatchStep = ePATCH_STEP_CJI_GRID_DOWNLOADING

            BuildCJIGridPatchList()

            if m_defCJIGridPatchList.empty():
                ChangeState( g_clDLAutoIntegrity.IsAutoIntegrity() ? eDL_STATE_INTEGRITY_CHECK : eDL_STATE_IDLE )
            else:
                RequestCJIGridDownload()
        break

        case ePATCH_STEP_CJI_GRID_DOWNLOADED:
            m_nPatchStep = ePATCH_STEP_CJI_GRID_PATCHING

            .SetCurrentDirectory( g_szDLCurrentDirectory )

            DoCJIGridPatch()
        break

def Exit(self) -> None:
    .SetCurrentDirectory( g_szDLCurrentDirectory )

def DLMessageProc(self, eMsg, pData) -> None:
    if eDL_EVENT_CJI_GRID_DOWNLOAD_COMPLETE_NFY == eMsg:
        m_nPatchStep = ePATCH_STEP_CJI_GRID_DOWNLOADED
    elif eDL_EVENT_CJI_GRID_DOWNLOAD_FAIL_NFY == eMsg:
        DLSendMessage_ToUser( eDL_MSG_ERROR_DOWNLOAD_FAILED )

        ChangeState( eDL_STATE_END, eDL_EXIT_CODE_CLIENT_DOWNLOAD_ERROR )
    else:
        CDLStateBase.DLMessageProc( eMsg, pData )

def DoRtPatch(self) -> None:
    sDLData: "sDL_ED_DO_DOWNLOAD" = None
    sPatchData: "sDL_ED_DO_PATCH" = None

    pPatchData = g_clDLPatchHistory.GetNewVerClientRtDiff()

    while pPatchData:
        sDLData.strDownloadServerName = g_clDLPatchServerConfig.GetPatchSvrIP()
        sDLData.strDownloadServerPath = g_clDLPatchServerConfig.GetPatchSvrPath()
        sDLData.strDownloadFileName = pPatchData.GetServerFileName()
        sDLData.strClientPath = DL_TEMP_PATH
        sDLData.strClientFileName = pPatchData.GetClientFileName()

        DLSendEvent( eDL_EVENT_DO_DOWNLOAD, sDLData )

        if sDL_ED_DO_DOWNLOAD.eRESULT_ERROR == sDLData.eResult:
            DLSendMessage_ToUser( eDL_MSG_ERROR_DOWNLOAD_FAILED )

            ChangeState( eDL_STATE_END, eDL_EXIT_CODE_CLIENT_DOWNLOAD_ERROR )

            return
        elif sDL_ED_DO_DOWNLOAD.eRESULT_USER_EXIT == sDLData.eResult:
            return

        sPatchData.strPatchSrcPath = pPatchData.GetClientFullPathFileName()
        sPatchData.strPatchDestPath = DL_CUR_PATH

        # The patch is only applied when the downloaded file really exists;
        # otherwise an integrity check is scheduled instead.
        if -1 != _waccess( sPatchData.strPatchSrcPath, 0 ):
            DLSendEvent( eDL_EVENT_DO_PATCH, sPatchData )

            match sPatchData.eResult:
                case sDL_ED_DO_PATCH::
                    eRESULT_WARNING:
                        pass  # TODO(snake): port the rest of this
                case sDL_ED_DO_PATCH::
                    eRESULT_ERROR:
                        pass  # TODO(snake): port the rest of this
                    g_clDLAutoIntegrity.MakeAutoIntegrity( True )
                break

                case sDL_ED_DO_PATCH::
                    eRESULT_USER_EXIT:
                        pass  # TODO(snake): port the rest of this
                return
        else:
            g_clDLAutoIntegrity.MakeAutoIntegrity( True )

        g_clDLPatchHistory.SetPatchFileDate( pPatchData.GetDate() )
        g_clDLPatchHistory.SetCurVerClient( pPatchData.GetVersion() )

        sUpdateData: "sDL_ED_UPDATE_VERSION_NFY" = None
        sUpdateData.strClinetVer = g_clDLPatchHistory.GetCurVerClient().Get()
        sUpdateData.strDate = g_clDLPatchHistory.GetPatchFileDate()
        sUpdateData.strLauncherVer = g_clDLPatchHistory.GetCurVerLauncher().Get()
        DLSendEvent( eDL_EVENT_UPDATE_VERSION_NFY, sUpdateData )

        pPatchData = g_clDLPatchHistory.GetNewVerClientRtDiff()

    if g_clDLAutoIntegrity.IsAutoIntegrity():
        ChangeState( eDL_STATE_INTEGRITY_CHECK )
    else:
        ChangeState( eDL_STATE_IDLE )

def BuildCJIGridPatchList(self) -> None:
    m_defCJIGridPatchList.clear()

    pPatchData = g_clDLPatchHistory.GetNewVerClientRtDiff()

    if None == pPatchData:
        return

    sData: "sCJI_GRID_PATCH_DATA" = None

    sData.strVersion = pPatchData.GetVersion().Get()
    sData.strDate = pPatchData.GetDate()
    sData.strClientFullPathFileName = pPatchData.GetClientFullPathFileName()

    sData.sAttachFile.strDownloadServerName = g_clDLPatchServerConfig.GetPatchSvrIP()
    sData.sAttachFile.strDownloadServerPath = g_clDLPatchServerConfig.GetPatchSvrPath()
    sData.sAttachFile.strDownloadFileName = pPatchData.GetServerFileName()
    sData.sAttachFile.strClientPath = DL_TEMP_PATH
    sData.sAttachFile.strClientFileName = pPatchData.GetClientFileName()

    m_defCJIGridPatchList.push_back( sData )

def RequestCJIGridDownload(self) -> None:
    for T in :iterator it = m_defCJIGridPatchList.begin(); it != m_defCJIGridPatchList.end(); it += 1:
        DLSendEvent( eDL_EVENT_CJI_GRID_ATTACH_FILE, it.sAttachFile )

    sData: "sDL_ED_CJI_GRID_DO_DOWNLOAD" = None
    DLSendEvent( eDL_EVENT_CJI_GRID_DO_DOWNLOAD, sData )

def DoCJIGridPatch(self) -> None:
    for T in :iterator it = m_defCJIGridPatchList.begin(); it != m_defCJIGridPatchList.end(); it += 1:
        sData = *it

        if -1 == _waccess( sData.strClientFullPathFileName, 0 ):
            g_clDLAutoIntegrity.MakeAutoIntegrity( True )
            continue

        sPatchData: "sDL_ED_DO_PATCH" = None
        sPatchData.strPatchSrcPath = sData.strClientFullPathFileName
        sPatchData.strPatchDestPath = DL_CUR_PATH

        DLSendEvent( eDL_EVENT_DO_PATCH, sPatchData )

        if sDL_ED_DO_PATCH.eRESULT_USER_EXIT == sPatchData.eResult:
            return
        elif sDL_ED_DO_PATCH.eRESULT_SUCCESS != sPatchData.eResult:
            g_clDLAutoIntegrity.MakeAutoIntegrity( True )

    ChangeState( g_clDLAutoIntegrity.IsAutoIntegrity() ? eDL_STATE_INTEGRITY_CHECK : eDL_STATE_IDLE )


#////////////////////////////////////////////////////////////////////////
#
# CDLStateIdle
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    sEvtDataAS: "sDL_ED_ACTIVE_START" = None
    sEvtDataAS.bOn = True
    DLSendEvent( eDL_EVENT_ACTIVE_START, sEvtDataAS )

    sEvtDataAI: "sDL_ED_ACTIVE_INTEGRITY" = None
    sEvtDataAI.bOn = True
    DLSendEvent( eDL_EVENT_ACTIVE_INTEGRITY, sEvtDataAI )

    sEvtDataAO: "sDL_ED_ACTIVE_OPTION" = None
    sEvtDataAO.bOn = True
    DLSendEvent( eDL_EVENT_ACTIVE_OPTION, sEvtDataAO )

def Exit(self) -> None:
    sEvtDataAS: "sDL_ED_ACTIVE_START" = None
    sEvtDataAS.bOn = False
    DLSendEvent( eDL_EVENT_ACTIVE_START, sEvtDataAS )

    sEvtDataAI: "sDL_ED_ACTIVE_INTEGRITY" = None
    sEvtDataAI.bOn = False
    DLSendEvent( eDL_EVENT_ACTIVE_INTEGRITY, sEvtDataAI )

    sEvtDataAO: "sDL_ED_ACTIVE_OPTION" = None
    sEvtDataAO.bOn = False
    DLSendEvent( eDL_EVENT_ACTIVE_OPTION, sEvtDataAO )


#////////////////////////////////////////////////////////////////////////
#
# CDLStateIntegrityCheck
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    .SetCurrentDirectory( g_szDLCurrentDirectory )

    # Integrity check 파일 구성
    if True:  # scoped block (python does not have those, so here is an if)
        sDLData: "sDL_ED_DO_DOWNLOAD" = None
        sDLData.strDownloadServerName = g_clDLPatchServerConfig.GetIntegritySvrIP()
        sDLData.strDownloadServerPath = g_clDLPatchServerConfig.GetIntegritySvrPath()
        sDLData.strDownloadFileName = g_clDLPatchServerConfig.GetIntegritySvrFileName() + _T(".zip")
        sDLData.strClientPath = DL_TEMP_PATH
        sDLData.strClientFileName = g_clDLPatchServerConfig.GetIntegritySvrFileName() + _T(".zip")

        DLSendEvent( eDL_EVENT_DO_DOWNLOAD, sDLData )

        if sDL_ED_DO_DOWNLOAD.eRESULT_SUCCESS != sDLData.eResult:
            DLSendMessage_ToUser( eDL_MSG_ERROR_DOWNLOAD_FAILED )

            ChangeState( eDL_STATE_IDLE )

            return

        SetFileAttributes( CString( _T("./") + g_clDLPatchServerConfig.GetIntegritySvrFileName() ), FILE_ATTRIBUTE_NORMAL )

        if not UnZip( sDLData.strClientPath, _T("./"), sDLData.strClientFileName ):
            DLSendMessage_ToUser( eDL_MSG_ERROR_PATCH_FAILED )

            ChangeState( eDL_STATE_IDLE )

            return

    # Integrity check를 한다
    if True:  # scoped block (python does not have those, so here is an if)
        sIntegrityData: "sDL_ED_DO_CHECK_INTEGRITY" = None
        sIntegrityData.strIntegrityFileName = DL_CUR_PATH
        AttachBackSlash( sIntegrityData.strIntegrityFileName )
        sIntegrityData.strIntegrityFileName += g_clDLPatchServerConfig.GetIntegritySvrFileName()

        DLSendEvent( eDL_EVENT_DO_CHECK_INTEGRITY, sIntegrityData )

        if CHECKSUM_USER_BREAK == sIntegrityData.nRet:
            ChangeState( eDL_STATE_END, sIntegrityData.nRet )

            return
        elif CHECKSUM_SUCCESS != sIntegrityData.nRet:
            DLSendMessage_ToUser( eDL_MSG_ERROR_INTEGRITY_CHECK_FAILED )

            ChangeState( eDL_STATE_IDLE )

            return

        # Integrity가 깨진 파일들을 다운로드 한다

        sDLData: "sDL_ED_DO_DOWNLOAD" = None

        pErrorList = GetIntegritySys().GetErrorFileList()

        it = pErrorList.begin()
        while True:  # was: for(; it != pErrorList->end(); ++it)  TODO(snake): figure out what this loop does
            sFileInfo = *it

            sDLData.strDownloadServerName = g_clDLPatchServerConfig.GetIntegritySvrIP()
            sDLData.strDownloadServerPath = g_clDLPatchServerConfig.GetIntegritySvrPath()
            AttachBackSlash( sDLData.strDownloadServerPath )
            sDLData.strDownloadServerPath += sFileInfo.strPath
            sDLData.strDownloadFileName = sFileInfo.strFileName + _T(".zip")

            sDLData.strClientPath = DL_TEMP_PATH
            sDLData.strClientFileName = sFileInfo.strFileName + _T(".zip")

            DLSendEvent( eDL_EVENT_DO_DOWNLOAD, sDLData )

            if sDL_ED_DO_DOWNLOAD.eRESULT_SUCCESS != sDLData.eResult:
                DLSendMessage_ToUser( eDL_MSG_ERROR_DOWNLOAD_FAILED )

                ChangeState( eDL_STATE_IDLE )

                return

            strDestPath = _T("./") + sFileInfo.strPath

            MakeDirectory( strDestPath )

            SetFileAttributes( CString( strDestPath + sFileInfo.strFileName ), FILE_ATTRIBUTE_NORMAL )

            if not UnZip( sDLData.strClientPath, strDestPath, sDLData.strClientFileName ):
                DLSendMessage_ToUser( eDL_MSG_ERROR_NOT_PREPARED_LAUNCHER )

                ChangeState( eDL_STATE_IDLE )

                return

    g_clDLAutoIntegrity.MakeAutoIntegrity( False )

    ChangeState( eDL_STATE_IDLE )

def UnZip(self, strSrcPath, strDestPath, strFileName) -> "bool":
    sztSrcTemp = [None] * 4096  # was TCHAR[4096]
    sztDestTemp = [None] * 4096  # was TCHAR[4096]

    AttachBackSlash( strSrcPath )
    strSrcPath += strFileName

    GetFullPathName( strSrcPath, 4096, sztSrcTemp, 0 )
    GetFullPathName( strDestPath, 4096, sztDestTemp, 0 )

    szSrcTemp = [None] * 4096  # was char[4096]
    szDestTemp = [None] * 4096  # was char[4096]

    .WideCharToMultiByte( GetACP(), 0, sztSrcTemp, -1, szSrcTemp, 4096, None, None )
    .WideCharToMultiByte( GetACP(), 0, sztDestTemp, -1, szDestTemp, 4096, None, None )

    if not CNtlUnzip.Unzip( szSrcTemp, szDestTemp ):
        CString strDebug; strDebug.Format( _T( "Unzipping the file is failed. %s, %s, %s, %d" ), strSrcPath, strDestPath, __FILEW__, __LINE__ )
        DLSendMessage_ForDebug( strDebug )

        return False

    return True


#////////////////////////////////////////////////////////////////////////
#
# CDLStateEnd
#
#////////////////////////////////////////////////////////////////////////


def Enter(self) -> None:
    # 1. Exit code 등록
    # #pragma warning ( disable : 4311 )
    theApp.SetExitCode( m_pStateTransData )

    # 2. Skin 제거
    DeleteSkin()

    # 3. 임시 폴더 제거
    DeleteFolder( DL_TEMP_PATH )

    # 4. 종료 상태로 전이
    ChangeState( eDL_STATE_INVALID )

def DeleteSkin(self) -> None:
    sData: "sDL_ED_DELETE_SKIN" = None
    DLSendEvent( eDL_EVENT_DELETE_SKIN, sData )

def DeleteFolder(self, strFolderName) -> None:
    AttachBackSlash( strFolderName )

    FindFileData: "WIN32_FIND_DATA" = None
    hFind = INVALID_HANDLE_VALUE

    hFind = FindFirstFile( strFolderName + _T( "*.*" ), FindFileData )

    if INVALID_HANDLE_VALUE == hFind:
        return

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and (FindFileData.cFileName[0] == _T( '.' ) ):
            continue
        else:
            if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                strFolder = strFolderName
                AttachBackSlash( strFolder )
                strFolder += FindFileData.cFileName

                DeleteFolder( strFolder )
            else:
                strFileName = strFolderName
                AttachBackSlash( strFileName )
                strFileName += FindFileData.cFileName

                SetFileAttributes( strFileName, FILE_ATTRIBUTE_NORMAL )

                .DeleteFile( strFileName )
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    while .RemoveDirectory( strFolderName ):
        pass


#////////////////////////////////////////////////////////////////////////
#
# CDLStateFactory
#
#////////////////////////////////////////////////////////////////////////


def CreateState(self, eState) -> "CDLStateBase":
    match eState:
        case eDL_STATE_START:
            return CDLStateStart
        case eDL_STATE_SKIN:
            return CDLStateSkin
        case eDL_STATE_CJI_GRID_DOWNLOAD_PREPARE:
            return CDLStateCJIGridDownloadPrepare
        case eDL_STATE_DISPATCH_DECISION:
            return CDLStateDispatchDecision
        case eDL_STATE_LAUNCHER_PATCH:
            return CDLStateLauncherPatch
        case eDL_STATE_CLIENT_PATCH:
            return CDLStateClientPatch
        case eDL_STATE_IDLE:
            return CDLStateIdle
        case eDL_STATE_INTEGRITY_CHECK:
            return CDLStateIntegrityCheck
        case eDL_STATE_END:
            return CDLStateEnd

    return None
