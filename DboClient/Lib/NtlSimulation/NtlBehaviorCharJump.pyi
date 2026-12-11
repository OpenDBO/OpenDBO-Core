# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharJump.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharJump.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlBehaviorCharMove import *  # noqa: F403 (it is fine)

#
# \ingroup NtlSimulation
# \brief 캐릭터의 점프 상태에서의 행위 클래스
#
# \date 2009-04-17
# \author agebreak
class CNtlBehaviorCharJump(CNtlBehaviorCharMove):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    # private:  (we are all consenting adults here)
    self.m_sHStuff: "SWorldHeightStuff" = None
    /** world height stuff */

    self.m_fSyncSendTime: "RwReal" = None
    self.m_byJumpState: "RwUInt8" = None
    /** jump state */
    self.m_fJumpTime: "RwReal" = None
    /** jump time */
    self.m_fJumpUpSpeed: "RwReal" = None
    /** 위로 jump 하는 speed */
    self.m_byCollMoveImpossCnt: "RwUInt8" = None
    /** collision move impossible count */
    self.m_bRandingVisualEffect: "RwBool" = None
    /** landing visual effect를 표현 하였는가? */
    self.m_bStandRandingEnd: "RwBool" = None
    self.m_bCreateBubbleEffect: "RwBool" = None
    /** 거품 이펙트를 표현하였는가? */
    self.m_bNoneDirJump: "RwBool" = None  #/< 제자리 점프 여부
    self.m_pWaterBubbleEffect: "CNtlInstanceEffect" = None
    /** 물속으로 빠졌을때 나오는 거품 이펙트 */

    def UpdatePositionMove(self, pMoveStuff, pJumpStuff, vPos, bIncHeight, fElapsed, fSpeedScale=1.0) -> None: ...

    def UpdateJumpStart(self, pMoveStuff, pJumpStuff, fElapsed) -> None: ...
    def UpdateJumpLoop(self, pMoveStuff, pJumpStuff, fElapsed) -> None: ...
    def UpdateJumpStandLanding(self, pMoveStuff, pJumpStuff, fElapsed) -> None: ...
    def UpdateJumpMoveLanding(self, pMoveStuff, pJumpStuff, fElapsed) -> None: ...
    def UpdateJumpWaterLanding(self, pMoveStuff, pJumpStuff, fElapsed) -> None: ...
    def UpdateSendSyncCheck(self, fElapsedTime) -> None: ...
    def UpdateMoveSync(self, vPos, fElapsedTime) -> "RwBool": ...  #/< Udpate function to calculate the current MoveSync value

    def ChangeJumpState(self, byJumpState) -> None: ...
