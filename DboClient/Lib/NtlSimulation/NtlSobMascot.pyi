# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMascot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMascot.h` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobMascot.h
# Author		: Alejandro-HUB
# Copyright	: (C)NTL
# Date			: 2024. 11. 10
# Abstract		: Simulation object mascot
#
# Desc         : A summoned mascot is not a server object. The client creates
# one for every player whose mascot tblidx is valid; it follows
# its owner and reacts to the owner's state with the animation
# set every mascot model ships with.

# #ifndef __NTL_SOBMASCOT_H__  (preprocessor? i barely know her)
__NTL_SOBMASCOT_H__ = True

from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)

CNtlSobPlayer = object  # forward declaration (python: "what is a forward declaration")
CNtlSobMascotAttr = object  # forward declaration (python: "what is a forward declaration")
CNtlSobMascotProxy = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobMascot(CNtlSobActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    class EMascotState(IntEnum):
        MASCOT_STATE_SPAWN = auto()  #/< hidden for a moment, then fades in with the appear animation
        MASCOT_STATE_IDLE = auto()  #/< hovers next to the owner's head, plays the idle variants
        MASCOT_STATE_MOVE = auto()
        MASCOT_STATE_ACTION = auto()  #/< emotion, skill or other direct animation, does not follow
        MASCOT_STATE_SLEEP = auto()  #/< owner is sitting

    # private:  (we are all consenting adults here)

    self.m_hOwner: "SERIAL_HANDLE" = None
    self.m_eState: "EMascotState" = None
    self.m_bFinish: "RwBool" = None

    self.m_uiAnimKey: "RwUInt32" = None
    self.m_bAnimLoop: "RwBool" = None
    self.m_fActionTime: "RwReal" = None  #/< time a one shot animation has played
    self.m_fActionLength: "RwReal" = None

    self.m_uiOwnerStateId: "RwUInt32" = None
    self.m_vLastOwnerPos: "RwV3d" = None
    self.m_fOwnerSpeed: "RwReal" = None

    self.m_fSpawnTime: "RwReal" = None
    self.m_bSpawnAppear: "RwBool" = None  #/< the appear animation started

    self.m_fFollowTick: "RwReal" = None  #/< the follow check runs twice a second

    self.m_fIdleTime: "RwReal" = None
    self.m_fNextIdleAction: "RwReal" = None
    self.m_uiIdleActionCount: "RwUInt32" = None  #/< idle variants played since the mascot stopped
    self.m_byIdleAction: "RwUInt8" = None  #/< idle variant playing: 0 none, 1 NML_IDLE_01, 2 NML_IDLE_02
    self.m_byLastIdleAction: "RwUInt8" = None

    self.m_pEmotionEffect: "CNtlPLEntity" = None  #/< GME_Mascot_* over the mascot
    self.m_fEmotionEffectTime: "RwReal" = None
    self.m_fBoredTime: "RwReal" = None  #/< idle time, the mascot gets bored after a while

    self.m_pSkillRangeEffect: "CNtlPLEntity" = None  #/< area of an auto looting skill, on the ground around the owner
    self.m_fSkillRangeTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...
    def IsFinish(self) -> "RwBool":
        return m_bFinish

    def SetOwner(self, hOwner) -> None:
        m_hOwner = hOwner
    def GetOwner(self) -> "SERIAL_HANDLE":
        return m_hOwner

    def SetMascotTblidx(self, mascotTblidx) -> "RwBool": ...
    def GetMascotTblidx(self) -> "TBLIDX": ...

    def GetMascotAttr(self) -> "CNtlSobMascotAttr": ...
    def GetMascotProxy(self) -> "CNtlSobMascotProxy": ...

    #/ place the mascot next to its owner, optionally playing the appear animation
    def Spawn(self, bPlayAppear) -> None: ...

    #/ play a one shot animation (emotion, skill), ignored while the owner sits or faints
    def PlayAction(self, uiAnimKey) -> None: ...

    #/ play an animation for a while (looping) or once, ignored while the owner sits or faints
    def PlayTimedAction(self, uiAnimKey, bLoop, fLoopTime) -> None: ...

    #/ emotion animation and effect, eMASCOT_EMOTION
    def PlayEmotion(self, byEmotion, skillTblidx) -> None: ...

    def Finish(self) -> None:
        m_bFinish = True

    # private:  (we are all consenting adults here)

    def GetOwnerPlayer(self) -> "CNtlSobPlayer": ...

    def UpdateOwnerState(self, pOwner) -> None: ...
    def UpdateVisible(self, pOwner) -> None: ...
    def UpdateSpawn(self, pOwner, fElapsed) -> None: ...
    def UpdateAnimation(self, fElapsed) -> None: ...
    def UpdateFollow(self, pOwner, fElapsed) -> None: ...
    def CheckFollow(self, pOwner) -> None: ...
    def IsOwnerMoving(self) -> "RwBool": ...
    def UpdateMove(self, pOwner, fElapsed) -> None: ...
    def UpdateHover(self, pOwner, fElapsed) -> None: ...

    def ChangeAnim(self, uiAnimKey, bLoop) -> None: ...
    def EnterIdle(self) -> None: ...
    def StartMove(self) -> None: ...

    def GetFollowPos(self, pOwner, vPos) -> None: ...
    def GetFloatHeight(self, pOwner) -> "RwReal": ...  #/< height the mascot floats at next to its owner
    def SnapToOwner(self, pOwner) -> None: ...

    def CreateEmotionEffect(self, byEmotion) -> None: ...
    def CreateSkillRangeEffect(self, skillTblidx) -> None: ...
    def UpdateEffects(self, fElapsed) -> None: ...
    def DeleteEffects(self) -> None: ...
    def UpdateBored(self, fElapsed) -> None: ...

# #endif
