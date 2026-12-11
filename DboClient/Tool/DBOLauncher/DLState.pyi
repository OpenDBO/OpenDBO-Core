# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLState.h` (258 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLState.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


from DLEventDef import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# eDL_STATE_RESULT
#
#////////////////////////////////////////////////////////////////////////


class eDL_STATE_RESULT(IntEnum):
    eDL_CMD_RESULT_CONTINUE = auto()  # 현재 상태 유지
    eDL_CMD_RESULT_FINISH = auto()  # 현재 상태 종료


#////////////////////////////////////////////////////////////////////////
#
# eDL_STATE
#
#////////////////////////////////////////////////////////////////////////


class eDL_STATE(IntEnum):
    eDL_STATE_START = auto()  # 상태가 처음 시작되면 무조건 이 상태부터 시작함.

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
    self.m_bUserExit: "bool" = None

    self.m_eCurState: "eDL_STATE" = None
    self.m_eNextState: "eDL_STATE" = None

    self.m_pStateTransData: "void" = None

    self.m_eStateResult: "eDL_STATE_RESULT" = None

    # public:  (we are all consenting adults here)
    def __init__(self, eCurState):
        m_bUserExit = False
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
        return

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def IsMultiOpen(self, strExeName, bCreateMutex) -> "bool": ...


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

    # protected:  (we are all consenting adults here)
    def LoadLocalConfig(self) -> "bool": ...
    def LoadServerConfig(self) -> "bool": ...
    def LoadVersionList(self) -> "bool": ...
    def LoadCmdLine(self) -> "bool": ...
    def CreateSkin(self) -> "bool": ...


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
    def __init__(self, eDL_STATE_CLIENT_PATCH):
        return

    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...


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
