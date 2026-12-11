# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharAirMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharAirMove.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlBehaviorCharMove import *  # noqa: F403 (it is fine)


# Based on TW client observations, looks correct.
MAX_ALLOWED_FLY_HEIGHT = 160

class CNtlBehaviorCharAirMove(CNtlBehaviorCharMove):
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
    def UpdateData(self) -> None: ...


    # protected:  (we are all consenting adults here)

    # move stuff
    self.m_MoveStuff: "SMoveStuff" = None
    self.m_sHStuff: "SWorldHeightStuff" = None
    /** world height stuff */

    self.m_pPLAirEffect: "CNtlPLEntity" = None
    self.m_vEffectOffset: "RwV3d" = None

    # tw: tilting the flight with the up/down key, the avatar sends the heading every few degrees
    self.m_bAirTiltSync: "RwBool" = None
    self.m_fAirTiltStartY: "RwReal" = None
    self.m_fAirTiltTime: "RwReal" = None

    # tw: the flying avatar sends its position to the server every AIR_MOVE_SYNC_SEND_TIME
    self.m_fSyncSendTime: "RwReal" = None

    # protected:  (we are all consenting adults here)

    def SetAnim(self, byMoveFlags) -> None: ...

    def CreateAirEffect(self, effectName) -> None: ...
    def DestroyAirEffect(self) -> None: ...


    def UpdateAirEffect(self, vDir) -> None: ...

    def UpdateAirTilt(self, pMoveStuff, fElapsed) -> None: ...
    def BeginAirTiltSync(self, fDirY) -> None: ...

    def UpdateSendSync(self, fElapsed) -> None: ...
    def ApplyMoveSync(self, vLoc, vDir) -> None: ...

    # private:  (we are all consenting adults here)

    def UpdatePositionMove(self, pMoveStuff, vPos, bIncHeight, fElapsed, fSpeed) -> "RwBool": ...

    def UpdateAirStart(self, pMoveStuff, fElapsed) -> "RwBool": ...
    def UpdateAirFly(self, pMoveStuff, fElapsed) -> "RwBool": ...
    def UpdateAirDash(self, pMoveStuff, fElapsed) -> "RwBool": ...
    def UpdateAirAccel(self, pMoveStuff, fElapsed) -> "RwBool": ...

    def UpdateMoveSync(self, vPos, fElapsedTime) -> "RwBool": ...  #/< Udpate function to calculate the current MoveSync value

    def SetFalling(self) -> None: ...
