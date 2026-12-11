# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptDBC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptDBC.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldConceptController import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)

CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")

ListSobItem = list

#
# \ingroup NtlSimulation
# \brief 용신 소환및 드래곤볼 보상 상태를 제어하는 컨트롤러
# \date 2007-06-14
# \author agebreak
class CNtlWorldConceptDBC(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsedTime) -> None: ...  #/< 각 컨셉에 맞는 내용들의 Update처리 함수
    def IsEnableAction(self, eAction) -> "RwBool": ...  #/< Avatar의 Action이 현재 처리 가능한지를 각 컨셉에 따라 판별한다.
    def ChangeState(self, iState) -> None: ...  #/< State 상태를 변경한다.

    # DragonBall List
    def AddDragonBall(self, pItem) -> None: ...  #/< 리스트에 드래곤볼 아이템을 추가한다.
    def RemoveDragonBall(self, pItem) -> None: ...  #/< 리스트에서 드래곤볼 아이템을 제거한다.
    def GetDBList(self) -> "ListSobItem":
        return &m_listDragonBall

    # Property
    def SetDBKind(self, eDBKind) -> None:  #/< 현재 진행중인 드래곤볼의 종류를 설정한다.
        m_eDragonBallKind = eDBKind
    def GetDBKind(self) -> "eDRAGON_BALL_TYPE":  #/< 현재 진행중인 드래곤볼의 종류를 반환한다.
        return m_eDragonBallKind

    def SetAltarSerialID(self, nSerialID) -> None:
        m_uiAltarID = nSerialID
    def GetAltarSerialID(self) -> "RwUInt32":
        return m_uiAltarID

    def ResetRemainTime(self) -> None: ...  #/< 남은 제한시간을 설정한다.
    def GetReaminTime(self) -> "RwUInt32": ...  #/< 남은 제한시간을 가져온다.

    def SetMyDragon(self, bMyDragon) -> None:  #/< 자신이 소환한 용신인지를 설정한다.
        m_bMyDragon = bMyDragon
    def IsMyDragon(self) -> "RwBool":  #/< 자신용 소환한 용신인지 여부를 반환한다.
        return m_bMyDragon

    # protected:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
    self.m_uiAltarID: "RwUInt32" = None  #/< 제단의 Serial ID
    self.m_eDragonBallKind: "eDRAGON_BALL_TYPE" = None  #/< 현재 진행중인 드래곤볼 연출의 종류
    self.m_uiRemainTime: "RwUInt32" = None  #/< 남은 제한시간
    self.m_listDragonBall: "ListSobItem" = None  #/< 드래곤볼 아이템들
    self.m_bMyDragon: "RwBool" = None  #/< 자기가 소환한 용신인지를 확인하기 위한 플래그
    self.m_bUpdateRemainTime: "RwBool" = None  #/< 제한 시간 업데이트 유무 플래그
    self.m_hBGMHandle: "SOUND_HANDLE" = None  #/< 용신 나오는 사운드의 핸들
