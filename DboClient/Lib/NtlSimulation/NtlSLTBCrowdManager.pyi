# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLTBCrowdManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLTBCrowdManager.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlFileSerializer import *  # noqa: F403 (it is fine)
from NtlSlEvent import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

CNtlFileSerializer = object  # forward declaration (python: "what is a forward declaration")
CNtlSLTBCrowdController = object  # forward declaration (python: "what is a forward declaration")
CNtlSobNpc = object  # forward declaration (python: "what is a forward declaration")

dDIRECTION_FILE_EXT = "dtf"

dDIRECTION_FILE_BUFFER = 1024*1024 // 기본 버퍼를 1메가로 잡는다.
dDIRECTION_FILE_GLOW = 1024*1024

dDIRECTION_GAME_DATA_FILE = ".\\property\\TenkaichiDirection.dtf"

#/ 관중의상태
class ETBCrowdStepType(IntEnum):
    E_STEP_BASIC = auto()
    E_STEP_MATCH_READY = auto()
    E_STEP_STAGE_READY = auto()
    E_STEP_STAGE_RUN = auto()
    E_STEP_STAGE_FINISH = auto()
    E_STEP_MATCH_FINISH = auto()
    E_STEP_AWARD = auto()
    E_STEP_BATTLE_END = auto()
    E_STEP_HTB = auto()
    E_STEP_KNOCKDOWN = auto()
    E_STEP_KO = auto()
    E_STEP_FINAL_DIRECTION = auto()

    E_STEP_COUNT = auto()
    E_STEP_NONE = 0xff

#
# \ingroup NtlSimulation
# \brief 관중 연출을 관리하는 매니저 클래스
#
# \date 2008-07-21
# \author agebreak


class CNtlSLTBCrowdManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    MAP_CONTROLLER = dict
    ITER_MAP_CONTROLLER = dict.iterator

    LIST_CONTROLLER = list
    ITER_LIST_CONTROLLER = list.iterator

    self.ms_bDirectionToolMode: "RwBool" = None

    def GetInstance(self) -> "CNtlSLTBCrowdManager": ...
    def DeleteInstance(self) -> None: ...

    def Update(self, fElapsedTime) -> None: ...
    def Save(self, szFileName) -> "RwBool": ...
    def Load(self, szFileName) -> "RwBool": ...
    def Load(self, rSerializer) -> "RwBool": ...
    def HandleEvents(self, pMsg) -> None: ...

    def AddController(self, pController) -> None: ...
    def RemoveController(self, keyName) -> None: ...

    def AddPlayController(self, pController) -> None: ...
    def AddPlayController(self, keyName) -> None: ...
    def RemovePlayController(self, keyName) -> None: ...

    def AddStep(self, eStep) -> None: ...
    def ChangeStep(self, eStep) -> None: ...  #/< 스텝 상태를 변경한다.
    def ReserveStep(self, eStep) -> None: ...  #/< 다음 상태를 추가로 예약한다.

    def GetRefreeActor(self) -> "CNtlSobNpc": ...  #/< 심판 객체를 반환한다.

    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> None: ...
    def Destroy(self) -> None: ...
    def ConvertServerState(self, pData) -> "ETBCrowdStepType": ...  #/< 서버 스테이트를 클라이언트 스테이트로 변경한다.
    def ConvertServerState(self, pData) -> "ETBCrowdStepType": ...  #/< 서버 스테이트를 클라이언트 스테이트로 변경한다.
    def ConvertServerState(self, pData) -> "ETBCrowdStepType": ...  #/< 서버 스테이트를 클라이언트 스테이트로 변경한다.
    def GetLuaFuncName(self, eStep, pcLuaFuncName, iBufferSize) -> None: ...
    def CreateSobRefree(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CNtlSLTBCrowdManager" = None

    self.m_mapControllerContainer: "MAP_CONTROLLER" = None

    self.m_listCurController: "LIST_CONTROLLER" = None
    self.m_eReservatedStep: "ETBCrowdStepType" = None

    self.m_pRefreeActor: "CNtlSobNpc" = None  #/< 심판 객체 (매니저에서만 생성해서 공용으로 사용)

    self.m_bToolMode: "RwBool" = None

def GetNtlSLCrowdManager() -> "CNtlSLTBCrowdManager":
    return CNtlSLTBCrowdManager.GetInstance()

def DeleteNtlSLCrowdManager() -> None:
    CNtlSLTBCrowdManager.DeleteInstance()
