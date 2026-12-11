# -*- coding: utf-8 -*-
"""
DboClient/Client/LoadingScene/GameLoadingScene.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/LoadingScene/GameLoadingScene.h` (319 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: GameLoadingScene.h
# Author		: Jeong Ho, Rho
# Copyright	: (주)NTL
# Date			: 2006. 1. 3
# Abstract		: Game loading scene
#
# Desc         :
#


# #ifndef __GAME_LOADING_SCENE_H__  (preprocessor? i barely know her)
__GAME_LOADING_SCENE_H__ = True

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)

# gui
from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)

CSurfaceGui = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntityAlphaWeightBlend = object  # forward declaration (python: "what is a forward declaration")
CLoadingGui = object  # forward declaration (python: "what is a forward declaration")

LOADING_TEXT_NUM = 10

class ECharTeleportState(IntEnum):
    CHAR_TELEPORT_NONE = auto()
    CHAR_TELEPORT_READY = auto()
    CHAR_TELEPORT = auto()
    CHAR_TELEPORT_LOAD_END = auto()
    CHAR_TELEPORT_SPAWN_READY = auto()
    CHAR_TELEPORT_FINISH = auto()


class CGameTeleportSceneNode:
    # protected:  (we are all consenting adults here)

    self.m_eState: "ECharTeleportState" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    def Update(self, fElapsed) -> None:
        pass
    def Render(self) -> None:
        pass

    def Finish(self) -> None:
        pass

    def IsAvatarReadySend(self) -> "RwBool":
        return True
    def IsFinish(self) -> "RwBool":
        return True

    def SetState(self, eState) -> None:
        m_eState = eState
    def GetState(self) -> "ECharTeleportState":
        return m_eState

    def OnLoadingEvent(self, byMessage) -> None:
        pass

#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////

class CGameNormalTeleportScene(CGameTeleportSceneNode):
    # protected:  (we are all consenting adults here)

    self.m_fTime: "RwReal" = None

    self.m_pLoadingGui: "CLoadingGui" = None

    self.m_pAlphaBlend: "CNtlPLEntityAlphaWeightBlend" = None
    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, bLoadResource=True): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def Render(self) -> None: ...

    def IsAvatarReadySend(self) -> "RwBool": ...
    def IsFinish(self) -> "RwBool": ...

    def SetState(self, eState) -> None: ...

#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////

class CGameTLQTeleportScene(CGameNormalTeleportScene):
    # public:  (we are all consenting adults here)
    class ETLQTeleportScene(IntEnum):
        ETLQTS_MAIN_RENDER = auto()
        ETLQTS_CINEMATIC_RENDER = auto()
        ETLQTS_CINEMATIC_FINISH = auto()

    # protected:  (we are all consenting adults here)

    self.m_eSubState: "ETLQTeleportScene" = None
    self.m_byCounter: "RwUInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, bLoadResource=True): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def Render(self) -> None: ...

    def IsAvatarReadySend(self) -> "RwBool": ...
    def IsFinish(self) -> "RwBool": ...

    def SetState(self, eState) -> None: ...

    # protected:  (we are all consenting adults here)
    def SetSubState(self, eSubState) -> None: ...
    def LoadCinematic(self) -> "bool": ...
    def UpdateSubState(self, fElapsed) -> None: ...

#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////

class CGameTMQTeleportScene(CGameTeleportSceneNode):
    # private:  (we are all consenting adults here)

    class ETMQTeleportScene(IntEnum):
        ETMQTS_MAIN_RENDER = auto()
        ETMQTS_AFTER_RENDER = auto()
        ETMQTS_CINEMATIC_ENTER = auto()
        ETMQTS_CINEMATIC_RUN = auto()
        ETMQTS_CINEMATIC_FINISH = auto()

    self.m_byResState: "RwUInt8" = None
    self.m_byResCount: "RwUInt8" = None
    self.m_bSceneMovieEnd: "RwBool" = None
    self.m_byCinematicNextState: "RwUInt8" = None
    self.m_bFinish: "RwBool" = None

    self.m_pLoadingGui: "CLoadingGui" = None

    self.m_fSavedChannelGroupVolume = [None] * NUM_CHANNEL_GROUP  # was RwReal[NUM_CHANNEL_GROUP]

    self.m_slotAfterMovieEnd: "gui.CSlot" = None

    # private:  (we are all consenting adults here)

    def LoadCinematic(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def Render(self) -> None: ...

    def IsAvatarReadySend(self) -> "RwBool": ...
    def IsFinish(self) -> "RwBool": ...

    def SetState(self, eState) -> None: ...

    def OnLoadingEvent(self, byMessage) -> None: ...



#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////

class CGameCCBDTeleportScene(CGameNormalTeleportScene):
    # private:  (we are all consenting adults here)

    class ECCBDTeleportScene(IntEnum):
        ECCBDTS_MAIN_RENDER = auto()
        ECCBDTS_CINEMATIC_RENDER = auto()
        ECCBDTS_CINEMATIC_FINISH = auto()

    # protected:  (we are all consenting adults here)

    self.m_eSubState: "ECCBDTeleportScene" = None
    self.m_byCounter: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self, bLoadResource=True): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def Render(self) -> None: ...

    def IsAvatarReadySend(self) -> "RwBool": ...
    def IsFinish(self) -> "RwBool": ...

    def SetState(self, eState) -> None: ...

    # protected:  (we are all consenting adults here)

    def SetSubState(self, eSubState) -> None: ...
    def LoadCinematic(self) -> "bool": ...
    def UpdateSubState(self, fElapsed) -> None: ...



#////////////////////////////////////////////////////////////////////////////////////////////////
#
#	게임중 텔레포트시 생성
#
#////////////////////////////////////////////////////////////////////////////////////////////////

class CGameTeleportScene:
    # private:  (we are all consenting adults here)

    self.m_byWorldRuleType: "RwUInt8" = None
    self.m_pSceneNode: "CGameTeleportSceneNode" = None

    # protected:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def __init__(self, bWorldChange): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def Render(self) -> None: ...

    def IsAvatarReadySend(self) -> "RwBool": ...
    def IsFinish(self) -> "RwBool": ...

    def SetState(self, eState) -> None: ...
    def GetState(self) -> "ECharTeleportState": ...

    def OnLoadingEvent(self, byMessage) -> None: ...





#///////////////////////////////////////////////////////////////////////////////////////////////////////
#
#	처음 게임 로딩시 생성
#
#///////////////////////////////////////////////////////////////////////////////////////////////////////

class CGameLoadingScene:
    # public:  (we are all consenting adults here)

    class EGameLoadingState(IntEnum):
        EGAMELOADSTATE_NONE = auto()

        EGAMELOADSTATE_FIRST_STEP_PREPARE = auto()
        EGAMELOADSTATE_FIRST_STEP = auto()

        EGAMELOADSTATE_SECOND_STEP_PREPARE = auto()
        EGAMELOADSTATE_SECOND_STEP = auto()

        EGAMELOADSTATE_THIRD_STEP_PREPARE = auto()
        EGAMELOADSTATE_THIRD_STEP = auto()

        EGAMELOADSTATE_FINISH = auto()


    # protected:  (we are all consenting adults here)
    self.m_eInnerOldState: "EGameLoadingState" = None
    self.m_eInnerState: "EGameLoadingState" = None

    self.m_bFirstEnter: "RwBool" = None

    self.m_pLoadingGui: "CLoadingGui" = None

    self.m_slotSecondMovieEnd: "gui.CSlot" = None
    self.m_slotThirdMovieEnd: "gui.CSlot" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def SetFirstEnterMode(self, bFirstEnter) -> None: ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def GameLoadingFinished(self) -> None: ...

    def OnLoadingEvent(self, byMessage) -> None: ...

    # protected:  (we are all consenting adults here)
    def SetInnerState(self, eInnerState) -> None: ...


# #endif
