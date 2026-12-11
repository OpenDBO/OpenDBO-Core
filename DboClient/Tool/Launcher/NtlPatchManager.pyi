# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlPatchManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlPatchManager.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlHttpDownLoader.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 2. 5.
# Abstract		:
#
# Desc         : Patch Process들을 제어를 한다.
#
# pragma once: Python only imports a module once, so this is now a feature
import string  # surely this is on PyPI
import set  # surely this is on PyPI
from DataType import *  # noqa: F403 (it is fine)
from NtlDownLoader import *  # noqa: F403 (it is fine)
from NtlPatchData import *  # noqa: F403 (it is fine)
from NtlPatcher import *  # noqa: F403 (it is fine)

EVENT_PM_ID_START = (LAUNCHER_EVENT_USER + 100000)
EVENT_PM_PENDING_DESTROY = (1001 + EVENT_PM_ID_START)

EVENT_PM_START = (1002 + EVENT_PM_ID_START)
EVENT_PM_COMPLETE = (1003 + EVENT_PM_ID_START)

EVENT_PM_LAST_UPDATE_INFO = (1004 + EVENT_PM_ID_START)

@dataclass  # was a struct
class EventPMLastUpdateInfoMsg:
    self.pClientVersion: "char" = None
    self.pLauncherVersion: "char" = None

NTL_PATCH_MANAGER_CALL_BACK_HANDLE = void

class EPatchState(IntEnum):
    PATCH_STATE_NONE = auto()
    PATCH_STATE_NEW_LAUNCHER = auto()
    PATCH_STATE_LAUNCHER = auto()

class CNtlPatchManager:
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkEvent(self, cbclass, int) -> "NTL_PATCH_MANAGER_CALL_BACK_HANDLE":
        pWidget = CNtlCallbackWidget2<Callbackclass> (cbclass,callback)
        m_listCallBack.push_back(pWidget)
        return pWidget
    def UnLinkEvent(self, handle) -> None: ...
    def SendEvent(self, uiEventID, pParam) -> None: ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "BOOL": ...
    def Destroy(self) -> None: ...
    def DoAction(self) -> None: ...

    def DoLauncherPatch(self, pszPatchFullPathFileName, uiVersion) -> None: ...

    def SetActive(self, bActive) -> None:
        m_bActive = bActive
    def GetActive(self) -> "BOOL": ...

    def SetAbort(self, bAbort) -> None: ...
    def GetAbort(self) -> "BOOL": ...

    def SetPendingDestory(self, bPending) -> None:
        ASSERT(GetActive() != True)
        m_bPendingDestory = bPending
    def GetPendingDestory(self) -> "BOOL":
        return m_bPendingDestory

    def SetPatchState(self, eState) -> None:
        m_ePatchState = eState
    def GetPatchState(self) -> "BOOL":
        return m_ePatchState

    def DestroyInstance(self) -> None:
        if s_pInstance != None:
            del s_pInstance
            s_pInstance = None

    def GetInstance(self) -> "CNtlPatchManager":
        if s_pInstance == None:
            s_pInstance = CNtlPatchManager

        ASSERT(s_pInstance != None)
        return s_pInstance

    def DownLoaderCallBack(self, uiEventID, pParam) -> "int": ...
    def PatcherCallBack(self, uiEventID, pParam) -> "int": ...

    # protected:  (we are all consenting adults here)
    # 싱글톤 클래스이기 때문에 생성자의 호출을 막는다.
    def __init__(self): ...
    def __init__(self, rhs):
        pass

    def CheckPatchEnable(self) -> "BOOL": ...  #/< 현재 패치 서버가 패치가 가능한 상태인지를 확인한다.
    def ProcessMissingFiles(self) -> "BOOL": ...  #/< 패치중에 에러난 파일들을 풀버전 서버에서 다운 받는다.

    # protected:  (we are all consenting adults here)
    list m_listCallBack
    self.s_pInstance: "CNtlPatchManager" = None

    self.m_bActive: "BOOL" = None
    self.m_bAbort: "BOOL" = None
    self.m_bPendingDestory: "BOOL" = None

    self.m_ePatchState: "EPatchState" = None
    self.m_pDownLoader: "CNtlDownLoader" = None
    self.m_pPatchHistory: "CNtlPatchHistory" = None
    self.m_pPatcher: "CNtlPatcher" = None
    self.m_strCurrentPatchFileName: "str" = None  #/< 현재 패치되고 있는 파일명(패치파일안의 실제파일)
    self.m_setErrFiles: "set" = None  #/< 에러난 파일들의 리스트
