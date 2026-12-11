# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLState.h` (338 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLState.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : State machine of the CT_TW launcher build.
*
* START . SKIN . DISPATCH_DECISION . LAUNCHER_PATCH / CLIENT_PATCH
* . IDLE <. INTEGRITY_CHECK . END
*
* SKIN loads the local/server configs and the version list and
* creates the skin (the retail build moved self out of
* DISPATCH_DECISION). CJI_GRID_DOWNLOAD_PREPARE and the grid
* steps of CLIENT_PATCH belong to the CJ Internet grid
* delivery and are never entered by self build.
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


from DLEventDef import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# Working folder of the launcher, saved by CDLStateStart::Enter
#
#////////////////////////////////////////////////////////////////////////


g_szDLCurrentDirectory = [None] * 4096  # was TCHAR[4096]


#////////////////////////////////////////////////////////////////////////
#
# State 정의
#
#////////////////////////////////////////////////////////////////////////


class eDL_STATE_RESULT(IntEnum):
    eDL_CMD_RESULT_CONTINUE = auto()  # 현재 상태 유지
    eDL_CMD_RESULT_FINISH = auto()  # 현재 상태 종료


class eDL_STATE(IntEnum):
    eDL_STATE_START = auto()  # 상태가 처음 시작되면 무조건 이 상태부터 시작함.
    eDL_STATE_SKIN = auto()  # 설정 로딩 및 Skin 생성 상태
    eDL_STATE_CJI_GRID_DOWNLOAD_PREPARE = auto()  # CJI grid download 준비 상태
    eDL_STATE_DISPATCH_DECISION = auto()  # 분기 결정 상태
    eDL_STATE_LAUNCHER_PATCH = auto()  # 런처 패치 상태
    eDL_STATE_CLIENT_PATCH = auto()  # 클라이언트 패치 상태
    eDL_STATE_IDLE = auto()  # 사용자의 입력을 대기하는 상태
    eDL_STATE_INTEGRITY_CHECK = auto()  # 무결성 검사 상태
    eDL_STATE_END = auto()  # 종료 상태

    eDL_STATE_INVALID = auto()


#////////////////////////////////////////////////////////////////////////
#
# CDLStateBase
#
#////////////////////////////////////////////////////////////////////////


class CDLStateBase:
    # protected:  (we are all consenting adults here)
    self.m_eCurState: "eDL_STATE" = None
    self.m_eNextState: "eDL_STATE" = None
    self.m_pStateTransData: "void" = None
    self.m_eStateResult: "eDL_STATE_RESULT" = None

    # public:  (we are all consenting adults here)
    def __init__(self, eCurState):
        m_eNextState = eDL_STATE_INVALID
        m_pStateTransData = None
        m_eStateResult = eDL_CMD_RESULT_CONTINUE
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def GetStateResult(self) -> "eDL_STATE_RESULT":
        return m_eStateResult

    def GetCurState(self) -> "eDL_STATE":
        return m_eCurState

    def SetNextState(self, eState) -> None:
        m_eNextState = eState
    def GetNextState(self) -> "eDL_STATE":
        return m_eNextState

    def GetStateTransData(self) -> None:
        return m_pStateTransData
    def SetStateTransData(self, pStateTransData) -> None:
        m_pStateTransData = pStateTransData

    def ChangeState(self, eState, pStateTransData=None) -> None:
        m_eNextState = eState
        m_pStateTransData = pStateTransData
        m_eStateResult = eDL_CMD_RESULT_FINISH

    def Enter(self) -> None:
        return
    def Update(self) -> None:
        return
    def Exit(self) -> None:
        return

    def DLMessageProc(self, eMsg, pData) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateStart
#
#////////////////////////////////////////////////////////////////////////


class CDLStateStart(CDLStateBase):
    # protected:  (we are all consenting adults here)
    self.m_uiGoalTime: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_START):
        m_uiGoalTime = 0

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def IsMultiOpen(self, strExeName, bCreateMutex) -> "bool": ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateSkin
#
#////////////////////////////////////////////////////////////////////////


class CDLStateSkin(CDLStateBase):
    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_SKIN):
        return

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def LoadLocalConfig(self) -> "bool": ...
    def LoadServerConfig(self) -> "bool": ...
    def LoadVersionList(self) -> "bool": ...
    def CreateSkin(self) -> "bool": ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateCJIGridDownloadPrepare
#
#////////////////////////////////////////////////////////////////////////


class CDLStateCJIGridDownloadPrepare(CDLStateBase):
    # protected:  (we are all consenting adults here)
    self.m_bRequestGridLoad: "bool" = None

    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_CJI_GRID_DOWNLOAD_PREPARE):
        m_bRequestGridLoad = False

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self) -> None: ...
    def Exit(self) -> None: ...

    def DLMessageProc(self, eMsg, pData) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateDispatchDecision
#
#////////////////////////////////////////////////////////////////////////


class CDLStateDispatchDecision(CDLStateBase):
    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_DISPATCH_DECISION):
        return

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateLauncherPatch
#
#////////////////////////////////////////////////////////////////////////


class CDLStateLauncherPatch(CDLStateBase):
    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_LAUNCHER_PATCH):
        return

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateClientPatch
#
#////////////////////////////////////////////////////////////////////////


class CDLStateClientPatch(CDLStateBase):
    # public:  (we are all consenting adults here)
    class ePATCH_STEP(IntEnum):
        ePATCH_STEP_RT_PATCH = auto()  # RTPatch 다운로드 및 패치
        ePATCH_STEP_RT_PATCH_DONE = auto()
        ePATCH_STEP_CJI_GRID_PREPARE = auto()  # CJI grid 다운로드 목록 구성
        ePATCH_STEP_CJI_GRID_DOWNLOADING = auto()
        ePATCH_STEP_CJI_GRID_DOWNLOADED = auto()  # eDL_EVENT_CJI_GRID_DOWNLOAD_COMPLETE_NFY
        ePATCH_STEP_CJI_GRID_PATCHING = auto()

    @dataclass  # was a struct
    class sCJI_GRID_PATCH_DATA:
        self.strVersion: "CString" = None
        self.strDate: "CString" = None
        self.strClientFullPathFileName: "CString" = None
        self.sAttachFile: "sDL_ED_CJI_GRID_ATTACH_FILE" = None

    vecdef_CJI_GRID_PATCH_DATA_LIST = list

    # protected:  (we are all consenting adults here)
    self.m_nPatchStep: "int" = None
    self.m_defCJIGridPatchList: "vecdef_CJI_GRID_PATCH_DATA_LIST" = None

    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_CLIENT_PATCH):
        m_nPatchStep = ePATCH_STEP_RT_PATCH

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self) -> None: ...
    def Exit(self) -> None: ...

    def DLMessageProc(self, eMsg, pData) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoRtPatch(self) -> None: ...

    def BuildCJIGridPatchList(self) -> None: ...
    def RequestCJIGridDownload(self) -> None: ...
    def DoCJIGridPatch(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateIdle
#
#////////////////////////////////////////////////////////////////////////


class CDLStateIdle(CDLStateBase):
    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_IDLE):
        return

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateIntegrityCheck
#
#////////////////////////////////////////////////////////////////////////


class CDLStateIntegrityCheck(CDLStateBase):
    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_INTEGRITY_CHECK):
        return

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def UnZip(self, strSrcPath, strDestPath, strFileName) -> "bool": ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateEnd
#
#////////////////////////////////////////////////////////////////////////


class CDLStateEnd(CDLStateBase):
    # public:  (we are all consenting adults here)
    def __init__(self, eDL_STATE_END):
        return

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DeleteSkin(self) -> None: ...
    def DeleteFolder(self, strFolderName) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CDLStateFactory
#
#////////////////////////////////////////////////////////////////////////


class CDLStateFactory:
    # public:  (we are all consenting adults here)
    def CreateState(self, eState) -> "CDLStateBase": ...
