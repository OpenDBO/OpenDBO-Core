# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlPatchManager.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/NtlPatchManager.cpp` (368 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from DataType import *  # noqa: F403 (it is fine)
from NtlPatchManager import *  # noqa: F403 (it is fine)
from NtlHttpDownLoader import *  # noqa: F403 (it is fine)
from NtlPatchData import *  # noqa: F403 (it is fine)
from NtlRtPatcher import *  # noqa: F403 (it is fine)
from NtlLauncherConfig import *  # noqa: F403 (it is fine)
from NtlPatchServerConfig import *  # noqa: F403 (it is fine)

CNtlPatchManager *CNtlPatchManager.s_pInstance = None
def __init__(self):
    m_pPatchHistory(None),
m_pPatcher(None),
m_bActive(False),
m_ePatchState(PATCH_STATE_NONE),
m_bPendingDestory(False),
m_bAbort(False)


def __del__(self):
    Destroy()

def Create(self) -> "BOOL":
    m_pDownLoader = CNtlHttpDownLoader.GetInstance()
    m_pPatchHistory = CNtlPatchHistory.GetInstance()
    m_pPatcher = CNtlRtPatcher.GetInstance()

    m_pDownLoader.LinkEvent(self, CNtlPatchManager.DownLoaderCallBack)
    m_pPatcher.LinkEvent(self, CNtlPatchManager.PatcherCallBack)
    return True

def Destroy(self) -> None:
    if m_pDownLoader:
        m_pDownLoader.DestroyInstance()
        m_pDownLoader = None

    if m_pPatchHistory:
        m_pPatchHistory.DestroyInstance()
        m_pPatchHistory = None

    if m_pPatcher:
        m_pPatcher.DestroyInstance()
        m_pPatcher = None

    CNtlPatchServerConfig.DeleteInstance()

    list.iterator it
    for it in range(m_listCallBack.begin(), m_listCallBack.end()):
        pCurrWidget = *it
        if pCurrWidget:
            del pCurrWidget
            pCurrWidget = None
    m_listCallBack.clear()

def UnLinkEvent(self, handle) -> None:
    pWidget = CNtlCallbackParam2(handle)

    list.iterator it
    for it in range(m_listCallBack.begin(), m_listCallBack.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            del pCurrWidget
            pCurrWidget = None

            m_listCallBack.erase(it)
            break

def SendEvent(self, uiEventID, pParam) -> None:
    list.iterator it
    for it in range(m_listCallBack.begin(), m_listCallBack.end()):
        (*it).Call(uiEventID, pParam)

def DoAction(self) -> None:
    CreateDirectory(PATCH_CLIENT_FILE_TEMP_PATH,None)  # 임시 폴더를 생성한다.

    # 패치가 가능한 상태인지 확인한다.
    if not CheckPatchEnable():
        SetAbort(True)
        SendEvent(EVENT_PM_PENDING_DESTROY, None)
        return

    SetActive(True)
    m_setErrFiles.clear()

    #현재 Version 파일을 읽어 들인다.
    m_pPatchHistory.LoadCurVersion(PATCH_CUR_VER_FILE_NAME)

    SendEvent(EVENT_PM_START, None)

    LastUpdateInfoMsg: "EventPMLastUpdateInfoMsg" = None
    LastUpdateInfoMsg.pClientVersion = m_pPatchHistory.GetCurVerClient().Get()
    LastUpdateInfoMsg.pLauncherVersion = m_pPatchHistory.GetCurVerLauncher().Get()
    SendEvent(EVENT_PM_LAST_UPDATE_INFO, LastUpdateInfoMsg)



    if m_pDownLoader.RequestFile( CNtlLauncherConfig.GetInstance().GetPatchServerName(), CNtlLauncherConfig.GetInstance().GetPatchServerFilePath(), PATCH_VER_LIST_FILE_NAME, PATCH_CLIENT_FILE_TEMP_PATH, PATCH_VER_LIST_FILE_NAME):
        strPatchListFileName = PATCH_CLIENT_FILE_TEMP_PATH
        strPatchListFileName += "/"
        strPatchListFileName += PATCH_VER_LIST_FILE_NAME

        m_pPatchHistory.LoadPatchList(strPatchListFileName)
        if GetPatchState() == PATCH_STATE_NONE:
            pLauncherPatchData = m_pPatchHistory.GetNewVerLauncherRtFull()
            if pLauncherPatchData != None:
                SetPatchState(PATCH_STATE_NEW_LAUNCHER)
                SetAbort(True)

        if GetPatchState() == PATCH_STATE_LAUNCHER:
            pPatchData = m_pPatchHistory.GetNewVerLauncherRtFull()

            if pPatchData != None:
                if m_pDownLoader.RequestFile( CNtlLauncherConfig.GetInstance().GetPatchServerName(), CNtlLauncherConfig.GetInstance().GetPatchServerFilePath(), pPatchData.GetServerFileName(), PATCH_CLIENT_FILE_TEMP_PATH, pPatchData.GetClientFileName() ) == False:
                    if m_pDownLoader.GetPendingDestroy() == False:
                        ASSERT(0)
                else:
                    if m_pPatcher.DoAction(PATCH_CLIENT_FILE_PATH, pPatchData.GetClientFullPathFileName() ) == True:
                        if m_pPatcher.GetPendingDestroy() == False:
                            m_pPatchHistory.SetCurVerLauncher(pPatchData.GetVersion())

                        SetAbort(True)
            else:
                AfxMessageBox("LAUNCHER PATCH DATA IS NONE!")
                SetAbort(True)

        if GetPatchState() == PATCH_STATE_NONE:
            pPatchData = m_pPatchHistory.GetNewVerClientRtDiff()

            # 실제 패치작업을 실행한다.
            while pPatchData != None:
                # 1. 패치 파일(rtp)을 다운 받는다.
                if m_pDownLoader.RequestFile( CNtlLauncherConfig.GetInstance().GetPatchServerName(), CNtlLauncherConfig.GetInstance().GetPatchServerFilePath(), pPatchData.GetServerFileName(), PATCH_CLIENT_FILE_TEMP_PATH, pPatchData.GetClientFileName() ) == False:
                    if m_pDownLoader.GetPendingDestroy() == False:
                        ASSERT(0)
                    break
                else:
                    if m_pDownLoader.GetPendingDestroy() == True:
                        break

                # 2. 다운받은 패치 파일을 패치한다.
                if m_pPatcher.DoAction(PATCH_CLIENT_FILE_PATH, pPatchData.GetClientFullPathFileName() ) == True:
                    if m_pPatcher.GetPendingDestroy() == False:
                        m_pPatchHistory.SetPatchFileDate(pPatchData.GetDate())
                        m_pPatchHistory.SetCurVerClient(pPatchData.GetVersion())  # 이때 저장한다.
                else:
                    # 패치에 실패하면 풀 버전을 다운받아서 패치한다.
                    pPatchData = m_pPatchHistory.GetNewVerClientRtFull()
                    if pPatchData != None:
                        if m_pDownLoader.RequestFile( CNtlLauncherConfig.GetInstance().GetPatchServerName(), CNtlLauncherConfig.GetInstance().GetPatchServerFilePath(), pPatchData.GetServerFileName(), PATCH_CLIENT_FILE_TEMP_PATH, pPatchData.GetServerFileName()) == False:
                            ASSERT(0)
                            break

                        if m_pDownLoader.GetPendingDestroy() == True:
                            break

                        if m_pPatcher.DoAction(PATCH_CLIENT_FILE_PATH, pPatchData.GetClientFullPathFileName() ) == True:
                            if m_pPatcher.GetPendingDestroy() == False:
                                m_pPatchHistory.SetCurVerClient(pPatchData.GetVersion())
                    else:
                        ASSERT(0)
                pPatchData = m_pPatchHistory.GetNewVerClientRtDiff()

    if not m_bAbort and not m_setErrFiles.empty():  # 패치중에 에러난 파일들이 있으면...
        # 에러난 파일들을 풀버전이 있는 서버에서 다운받는다.
        #ProcessMissingFiles();

    SetActive(False)

    SendEvent(EVENT_PM_COMPLETE, None)

    LastUpdateInfoMsg.pClientVersion = m_pPatchHistory.GetCurVerClient().Get()
    LastUpdateInfoMsg.pLauncherVersion = m_pPatchHistory.GetCurVerLauncher().Get()
    SendEvent(EVENT_PM_LAST_UPDATE_INFO, LastUpdateInfoMsg)

    if GetAbort() == True or m_pDownLoader.GetPendingDestroy() == True or m_pPatcher.GetPendingDestroy() == True:
        SetPendingDestory(True)
        SendEvent(EVENT_PM_PENDING_DESTROY, None)

def CheckPatchEnable(self) -> "BOOL":
    if m_pDownLoader.RequestFile( CNtlLauncherConfig.GetInstance().GetPatchServerName(), CNtlLauncherConfig.GetInstance().GetPatchServerFilePath(), PATCH_SERVER_CONFIG_FILE_NAME, PATCH_CLIENT_FILE_TEMP_PATH, PATCH_SERVER_CONFIG_FILE_NAME):
        strPath = PATCH_CLIENT_FILE_TEMP_PATH
        strPath += "/"
        strPath += PATCH_SERVER_CONFIG_FILE_NAME

        if CNtlPatchServerConfig.GetInstance().LoadServerConfigFile(strPath):
            if CNtlPatchServerConfig.GetInstance().GetPatchEnable():
                return True
            else:
                # 메세지 박스를 뛰운다.
                AfxMessageBox(CNtlPatchServerConfig.GetInstance().GetPatchErrMsg().c_str())
    else:
        AfxMessageBox("Can't Connect DBO Patch Server...")

    return False

def SetAbort(self, bAbort) -> None:
    m_pDownLoader.SetAbort(True)
    m_pPatcher.SetAbort(True)
    m_bAbort = True

def GetAbort(self) -> "BOOL":
    return m_bAbort

def GetActive(self) -> "BOOL":
    return m_bActive

def DownLoaderCallBack(self, uiEventID, pParam) -> "int":
    SendEvent(uiEventID, pParam)
    return True

def PatcherCallBack(self, uiEventID, pParam) -> "int":
    match uiEventID:
        case EVENT_PH_RT_FILE_PATCH_START:  # 파일당 패치가 시작될때마다 들어오는 메시지
            pMsg = pParam
            m_strCurrentPatchFileName = pMsg.pszMessage  # 에러났을경우 파일명을 알기위해서 저장해둔다. (에러메시지에서는 파일명을 알수가 없다)
        break
        case EVENT_PH_RT_WARNING_MESSAGE_HEADER:  # 파일이 에러난 경우 Set안에 넣는다. (파일명이 중복되지 않게)
            m_setErrFiles.insert(m_strCurrentPatchFileName)  # 여러 패치들 중간에 Add가 있으면 그 후로 정상적으로 패치가 되는데 이때는 에러 리스트에서 제거해야 한다.
        break

    SendEvent(uiEventID, pParam)
    return True

def ProcessMissingFiles(self) -> "BOOL":
    m_bReturn = True
    for each(str strErrFileName in m_setErrFiles)
        if not m_pDownLoader.RequestFile(CNtlPatchServerConfig.GetInstance().GetFullVerServerIP().c_str(), CNtlPatchServerConfig.GetInstance().GetFullVerServerFolder().c_str(), strErrFileName.c_str(), "", strErrFileName.c_str()):
            m_bReturn = False

    return m_bReturn
