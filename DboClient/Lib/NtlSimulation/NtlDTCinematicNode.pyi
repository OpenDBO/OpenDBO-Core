# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlDTCinematicNode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlDTCinematicNode.h` (785 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlDTCinematicNode.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2007. 06. 27
# Abstract		: direct cinematic node
#
# Desc         : cinematic 연출을 위한 node
#

# #ifndef __NTL_DTCINEMATICNODE_H__  (preprocessor? i barely know her)
__NTL_DTCINEMATICNODE_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)

class CNtlDTCinematicNode:
    # private:  (we are all consenting adults here)

    self.m_bFinish: "RwBool" = None

    # protected:  (we are all consenting adults here)

    def Finish(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def InteractiveDirectFinish(self) -> None: ...

    def Break(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicViewNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_bViewClose: "RwBool" = None
    self.m_bShow: "RwBool" = None
    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, bShow, fDelayTime) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicBalloon(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    class AnonymousEnum6025(IntEnum):
        CTCI_BALLON_PLAY_BEGIN = auto()
        CTCI_BALLON_PLAY_PROGRESS = auto()
        CTCI_BALLON_PLAY_END = auto()
        CTCI_BALLON_PLAY_SINGLE = auto()

    class AnonymousEnum5292(IntEnum):
        DTCI_BALLON_DEALY = auto()
        DTCI_BALLON_IDLE = auto()
        DTCI_BALLON_DESTROY = auto()

    self.m_byState: "RwUInt8" = None
    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None
    self.m_hSerialId: "SERIAL_HANDLE" = None
    self.m_uiQuestTextTblId: "RwUInt32" = None
    self.m_byBalloonType: "RwUInt8" = None
    self.m_byEmotionType: "RwUInt8" = None
    self.m_byPlayType: "RwUInt8" = None

    # private:  (we are all consenting adults here)

    def GetBallonPlayType(self) -> "RwUInt8": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None: ...
    def SetDataBegin(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime) -> None: ...
    def SetDataProgress(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime) -> None: ...
    def SetDataEnd(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None: ...
    def SetDataSingle(self, hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicFlash(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    class AnonymousEnum2609(IntEnum):
        DTCI_FLASH_DEALY = auto()
        DTCI_FLASH_IDLE = auto()
        DTCI_FLASH_DESTROY = auto()

    self.m_byState: "RwUInt8" = None
    self.m_strFileName: "str" = None
    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None
    self.m_bLoop: "RwBool" = None

    # private:  (we are all consenting adults here)

    def PlayFlash(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, pFileName, bLoop, fLifeTime, fDelayTime) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicPauseNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_fLifeTime: "RwReal" = None
    self.m_fCurrLifeTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, fLifeTime) -> None: ...


#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicSobNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    class AnonymousEnum5147(IntEnum):
        DTCI_SOB_CRTATE = auto()
        DTCI_SOB_DELETE = auto()
        DTCI_SOB_MOVE = auto()
        DTCI_SOB_SPLINE_MOVE = auto()
        DTCI_SOB_TRIGGER_OBJECT_STATE = auto()
        DTCI_SOB_DIRECT_PLAY = auto()
        DTCI_SOB_ANIM_PLAY = auto()
        DTCI_SOB_ANIM_PLAY_POSITION_SETTING = auto()
        DTCI_SOB_POSITION_SETTING = auto()
        DTCI_SOB_DIRECT_SETTING = auto()
        DTCI_SOB_SCALE = auto()

    class AnonymousEnum8103(IntEnum):
        DTCI_SOB_CREATE_MOB = auto()
        DTCI_SOB_CREATE_NPC = auto()

    @dataclass  # was a struct
    class SCinematicSobStuff:
        self.bySobCmd: "RwUInt8" = None
        self.bySubCmd: "RwUInt8" = None
        self.hSerialId: "SERIAL_HANDLE" = None
        self.uiTblId: "RwUInt32" = None
        self.uiAnimId: "RwUInt32" = None
        self.byTriggerObjMainState: "RwUInt8" = None
        self.byTriggerObjSubState: "RwUInt8" = None
        self.fAngleY: "RwReal" = None
        self.vLoc: "RwV3d" = None
        self.vDir: "RwV3d" = None
        self.vMoveDest: "RwV3d" = None
        self.bSplineGroundMove: "RwBool" = None
        self.bRunMove: "RwBool" = None
        self.strSpline: "str" = None
        self.bTimeLoop: "RwBool" = None
        self.fLoopTime: "RwReal" = None
        self.bShow: "RwBool" = None

        self.fScaling: "float" = None
        self.fScaleTime: "float" = None

    self.m_bDelayCheckStep: "RwBool" = None
    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_sStuff: "SCinematicSobStuff" = None


    # private:  (we are all consenting adults here)

    def CreateMob(self) -> None: ...
    def CreateNpc(self) -> None: ...

    def PositionSetting(self) -> None: ...
    def DirectSetting(self) -> None: ...

    def UpdateSobCreate(self, fElapsed) -> None: ...
    def UpdateSobDelete(self, fElapsed) -> None: ...
    def UpdateSobMove(self, fElapsed) -> None: ...
    def UpdateSobSplineMove(self, fElapsed) -> None: ...
    def UpdateSobTriggetObjectState(self, fElapsed) -> None: ...
    def UpdateSobDirectPlay(self, fElapsed) -> None: ...
    def UpdateSobAnimPlay(self, fElapsed) -> None: ...
    def UpdateSobPositionSetting(self, fElapsed) -> None: ...
    def UpdateSobDirectSetting(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetDataMobCreate(self, hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime) -> None: ...
    def SetDataNpcCreate(self, hSerialId, uiTblId, vLoc, fAngleY, bShow, fDelayTime) -> None: ...
    def SetDataSobDelete(self, hSerialId, fDelayTime) -> None: ...
    def SetDataSobMove(self, hSerialId, vDest, fDelayTime) -> None: ...
    def SetDataSobSplineMove(self, hSerialId, vPos, bGroundMove, bRunMove, pKey, fDelayTime) -> None: ...
    def SetDataSobTriggerObjectState(self, uiTblId, byMainState, bySubState, fDelayTime) -> None: ...
    def SetDataSobDirectPlay(self, hSerialId, uiTblId, bTimeLoop, fLoopTime, fDelayTime) -> None: ...
    def SetDataSobAnimPlay(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime, fDelayTime) -> None: ...
    def SetDataSobAnimPlayPositionSetting(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime, vPos, fDelayTime) -> None: ...
    def SetDataSobPositionSetting(self, hSerialId, vPos, fDelayTime) -> None: ...
    def SetDataSobDirectSetting(self, hSerialId, vDir, fDelayTime) -> None: ...
    def SetDataSobScale(self, hSerialId, fScale, fScaleTime, fDelayTime) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicPLEffectNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    class AnonymousEnum1553(IntEnum):
        CN_PLEFFECT_TYPE_ACTOR_BONE = auto()
        CN_PLEFFECT_TYPE_ACTOR_OFFSET = auto()
        CN_PLEFFECT_TYPE_WORLD = auto()

    # private:  (we are all consenting adults here)

    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None

    self.m_hInstance: "SERIAL_HANDLE" = None
    self.m_byEffectType: "RwUInt8" = None
    self.m_hSerialId: "SERIAL_HANDLE" = None
    self.m_vWorld: "RwV3d" = None
    self.m_vOffset: "RwV3d" = None
    self.m_strBond: "str" = None
    self.m_strKey: "str" = None

    # private:  (we are all consenting adults here)

    def CreatePLEffect(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, hInstance, pKey, hSerialId, pBoneName, fDelayTime) -> None: ...
    def SetData(self, hInstance, pKey, hSerialId, vOffset, fDelayTime) -> None: ...
    def SetData(self, hInstance, pKey, vWorld, fDelayTime) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicCameraNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):

        class AnonymousEnum2669(IntEnum):
            CN_CAMERA_SOFT_ACTOR_DIST = auto()
            CN_CAMERA_SOFT_ACTOR_DYNAMIC_LOOKAT_DIST = auto()
            CN_CAMERA_SOFT_CURRENT_ROTATE_X = auto()
            CN_CAMERA_SOFT_CURRENT_ROTATE_Y = auto()
            CN_CAMERA_SOFT_CURRENT_ROTATE_Z = auto()
            CN_CAMERA_SOFT_CURRENT_FOV = auto()
            CN_CAMERA_SOFT_PAUSE = auto()
            CN_CAMERA_SPLINE_CURRENT_DYNAMIC_LOOKAT = auto()
            CN_CAMERA_SPLINE_SELF = auto()
            CN_CAMERA_SPLINE_SELF_ACTOR = auto()
            CN_CAMERA_LOCK_UNLOCK = auto()

    @dataclass  # was a struct
    class SCNCameraSoftActorDist:
        self.hSerialId: "SERIAL_HANDLE" = None
        self.fHeightOffset: "RwReal" = None
        self.fAngleX: "RwReal" = None
        self.fAngleY: "RwReal" = None
        self.fDistance: "RwReal" = None
        self.fLifeTime: "RwReal" = None
        self.vLookAt: "RwV3d" = None

    @dataclass  # was a struct
    class SCNCameraSoftActorDynamicLookAtDist:
        self.hSerialId: "SERIAL_HANDLE" = None
        self.fHeightOffset: "RwReal" = None
        self.fAngleX: "RwReal" = None
        self.fAngleY: "RwReal" = None
        self.fDistance: "RwReal" = None
        self.fLifeTime: "RwReal" = None

    @dataclass  # was a struct
    class SCNCameraSoftCurrentRotate:
        self.fLastAngle: "RwReal" = None
        self.fInterTime: "RwReal" = None
        self.fLifeTime: "RwReal" = None

    @dataclass  # was a struct
    class SCNCameraSoftCurrentFov:
        self.fLastFov: "RwReal" = None
        self.fInterTime: "RwReal" = None

    @dataclass  # was a struct
    class SCNCameraSoftPause:
        self.fLifeTime: "RwReal" = None
        self.bLoop: "RwBool" = None

    @dataclass  # was a struct
    class SCNCameraSplineCurrentDynamicLookAt:
        self.hSerialId: "SERIAL_HANDLE" = None
        self.fHeightOffset: "RwReal" = None
        self.chPropKey = [None] * 32  # was RwChar[32]
        self.fLifeTime: "RwReal" = None

    @dataclass  # was a struct
    class SCNCameraSplineSelf:
        self.vPos: "RwV3d" = None
        self.fAngleX: "RwReal" = None
        self.fAngleY: "RwReal" = None
        self.fAngleZ: "RwReal" = None
        self.chPropKey = [None] * 32  # was RwChar[32]

    @dataclass  # was a struct
    class SCNCameraSplineSelfActor:
        self.hSerialId: "SERIAL_HANDLE" = None
        self.fHeightRate: "RwReal" = None
        self.fAngleX: "RwReal" = None
        self.fAngleY: "RwReal" = None
        self.fAngleZ: "RwReal" = None
        self.chPropKey = [None] * 32  # was RwChar[32]

    @dataclass  # was a struct
    class SCNCameraLockUnLock:
        self.bLock: "RwBool" = None

    class UCNCameraStuff:
        self.sSoftActorDist: "SCNCameraSoftActorDist" = None
        self.sSoftActorDynaLookAtDist: "SCNCameraSoftActorDynamicLookAtDist" = None
        self.sSoftCurrRot: "SCNCameraSoftCurrentRotate" = None
        self.sSoftCurrFov: "SCNCameraSoftCurrentFov" = None
        self.sSoftPause: "SCNCameraSoftPause" = None
        self.sSplineCurrDynaLookAt: "SCNCameraSplineCurrentDynamicLookAt" = None
        self.sSplineSelf: "SCNCameraSplineSelf" = None
        self.sSplineSelfActor: "SCNCameraSplineSelfActor" = None
        self.sLockUnLock: "SCNCameraLockUnLock" = None

    # private:  (we are all consenting adults here)

    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_bCreateCamera: "RwBool" = None

    self.m_byDTType: "RwUInt8" = None
    self.m_uCameraStuff: "UCNCameraStuff" = None

    self.m_bAsync: "RwBool" = None

    def CreateCameraDTNode(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetDataSoftActorDist(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, fDelayTime, bAsync) -> None: ...
    def SetDataSoftActorDynamicLookAtDist(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, fDelayTime, bAsync) -> None: ...
    def SetDataSoftCurrentRotateX(self, fLastAngle, fInterTime, fLifeTime, fDelayTime, bAsync) -> None: ...
    def SetDataSoftCurrentRotateY(self, fLastAngle, fInterTime, fLifeTime, fDelayTime, bAsync) -> None: ...
    def SetDataSoftCurrentRotateZ(self, fLastAngle, fInterTime, fLifeTime, fDelayTime, bAsync) -> None: ...
    def SetDataSoftCurrentFov(self, fLastFov, fInterTime, fDelayTime, bAsync) -> None: ...
    def SetDataSoftPause(self, fLifeTime, bLoop, fDelayTime, bAsync) -> None: ...
    def SetDataSplineCurrentDynamicLookAt(self, hSerialId, fHeightOffset, pPropKey, fLifeTime, fDelayTime, bAsync) -> None: ...
    def SetDataSPlineSelf(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, fDelayTime, bAsync) -> None: ...
    def SetDataSPlineSelfActor(self, hSerialId, fHeightRate, fAngleX, fAngleY, fAngleZ, pPropKey, fDelayTime, bAsync) -> None: ...
    def SetDataLockUnLock(self, bLock, fDelayTime) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicCameraShakeNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    class AnonymousEnum2743(IntEnum):
        CN_CAMERA_SHAKE = auto()
        CN_CAMERA_SHAKE_FACTOR = auto()
        CN_CAMERA_SHAKE_FACTOR_RESET = auto()

    self.m_byShakeType: "RwUInt8" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fDelayTime: "RwReal" = None
    self.m_fWeightValue: "RwReal" = None
    self.m_fHeightValue: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, fWeightValue, fHeightValue, fDelayTime) -> None: ...
    def SetDataShakeFactor(self, fWeightValue, fHeightValue) -> None: ...
    def SetDataShakeFactorReset(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicFadeInOutNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_byFadeType: "RwUInt8" = None
    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None

    self.m_bFadeIn: "RwBool" = None
    self.m_byRed: "RwUInt8" = None
    self.m_byGreen: "RwUInt8" = None
    self.m_byBlue: "RwUInt8" = None

    self.m_bSend: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, byFadeType, bFadeIn, fLifeTime, byRed, byGreen, byBlue, fDelayTime) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicSoundNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_fCurrTime: "RwReal" = None
    self.m_fDelayTime: "RwReal" = None
    self.m_byChannelGroup: "RwUInt8" = None
    self.m_strFileName: "str" = None
    self.m_vPos: "RwV3d" = None
    self.m_bLoop: "RwBool" = None

    # private:  (we are all consenting adults here)

    def PlaySound(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, byChannelGroup, pFileName, pV3dPos, fDelayTime, bLoop=False) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicBGMStop(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicCharacterOptNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    class AnonymousEnum1690(IntEnum):
        CINEMATIC_CHAROPT_SHADOW = auto()
        CINEMATIC_CHAROPT_SHOW = auto()

    # private:  (we are all consenting adults here)

    self.m_byOpt: "RwUInt8" = None
    self.m_bOnOff: "RwBool" = None
    self.m_hSerialId: "SERIAL_HANDLE" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetDataShoadow(self, bOnOff) -> None: ...
    def SetDataShow(self, hSerialId, bOnOff) -> None: ...


#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicSceneNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    class AnonymousEnum7461(IntEnum):
        CINEMATIC_MOONOPT_SHOW = auto()
        CINEMATIC_RAIN_BLOOM_LIGHT = auto()
        CINEMATIC_RAIN_SKY_LIGHT = auto()

    # private:  (we are all consenting adults here)

    self.m_byOpt: "RwUInt8" = None
    self.m_bOnOff: "RwBool" = None
    self.m_fFadeInTime: "RwReal" = None
    self.m_fFadeOutTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetDataMoon(self, bOnOff) -> None: ...
    def SetRainBloomLight(self, fFadeInTime, fFadeOutTime) -> None: ...
    def SetRainSkyLight(self, fFadeInTime, fFadeOutTime) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicGuiCmdNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_strCmdKey: "str" = None
    self.m_bShow: "RwBool" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fDelayTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self, pCmdKey, bShow, fDelayTime) -> None: ...


#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicServerAckNode(CNtlDTCinematicNode):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetData(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlDTCinematicNodeChain:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    ListChild = list

    self.m_pNode: "CNtlDTCinematicNode" = None
    self.m_pParent: "CNtlDTCinematicNodeChain" = None
    self.m_listSibling: "ListChild" = None
    self.m_listChild: "ListChild" = None

    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetNode(self, pNode) -> None: ...

    def SetParentChain(self, pChain) -> None: ...

    def AddSiblingChain(self, pChain) -> None: ...

    def AddChildChain(self, pChain) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def GetNode(self) -> "CNtlDTCinematicNode": ...

    def GetParentChain(self) -> "CNtlDTCinematicNodeChain": ...

# #endif
