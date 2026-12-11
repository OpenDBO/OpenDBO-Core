# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharAdjustMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharAdjustMove.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlBehaviorCharMove import *  # noqa: F403 (it is fine)

#
# \ingroup NtlSimulation
# \brief 이동이 멈춘후에 서버 위치에 맞게 위치 보간을 처리하는 행동 클래스
#
# \date 2009-04-15
# \author agebreak
class CNtlBehaviorCharGroundAdjustMove(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def UpdateData(self) -> None: ...
    def SetAnim(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def IsNotAdjustMove(self) -> "RwBool": ...  #/< Adjust Move를 하지 않는 상태인지 체크한다.

    # protected:  (we are all consenting adults here)
    self.m_MoveStuff: "SMoveStuff" = None
    self.m_sHStuff: "SWorldHeightStuff" = None
    /** world height stuff */
    self.m_bSlidingAdjust: "RwBool" = None
    self.m_vAdjustDir: "RwV3d" = None

#
# \ingroup NtlSimulation
# \brief tw: slides a character to the position of its last server state when a standing
# state (stun, casting, sitting, ...) starts. Held by the char act layer, it idles
# (finished) until a state calls Enter.
class CNtlBehaviorCharBattleAdjustMove(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):

            class AnonymousEnum1289(IntEnum):
                ADJUST_STATE_SLIDE = auto()  #/< near enough, run there
                ADJUST_STATE_WAIT = auto()  #/< too far, jump there the next frame
                ADJUST_STATE_JUMP = auto()

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    # protected:  (we are all consenting adults here)
    def SetAdjustPosition(self, vPos) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_vDest: "RwV3d" = None
    self.m_byAdjustState: "RwUInt8" = None
