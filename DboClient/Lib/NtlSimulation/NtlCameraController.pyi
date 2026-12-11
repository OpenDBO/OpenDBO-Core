# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlCameraController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlCameraController.h` (1315 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlCameraController.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 8. 08
# Abstract		: simulation layer camera controller
#
# Desc         :
#

# #ifndef __NTL_CAMERA_CONTROLLER_H__  (preprocessor? i barely know her)
__NTL_CAMERA_CONTROLLER_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

class ECameraControlType(IntEnum):
    CAMERA_CONTROL_NORMAL = auto()
    CAMERA_CONTROL_SHAKE = auto()
    CAMERA_CONTROL_DASH = auto()
    CAMERA_CONTROL_NPC = auto()
    CAMERA_CONTROL_DRAGONBALL = auto()
    CAMERA_CONTROL_TIMEMACHINE = auto()
    CAMERA_CONTROL_DT = auto()
    /**	direct control */ = auto()
    CAMERA_CONTROL_FREE = auto()
    /** Free Camera Control */ = auto()
    CAMERA_CONTROL_EXPLOSION = auto()
    /** Explosion camera control */ = auto()
    CAMERA_CONTROL_TIMEMACHINE_ARRIVE = auto()
    /** Timemachine arrive camera control */ = auto()
    CAMERA_CONTROL_KNOCKDOWN_MATRIX = auto()
    /** knockdown matrix 연출 camera control */ = auto()
    CAMERA_CONTROL_FPS = auto()
    /** 1인칭 카메라 컨트롤러 */ = auto()
    CAMERA_CONTROL_BUS = auto()
    /** bus camera control */ = auto()
    CAMERA_CONTROL_TURORIAL = auto()
    /** tutorial camera control */ = auto()
    CAMERA_CONTROL_OBSERVER = auto()  #/< 천하제일 무도회에서 사용하는 구경용 카메라

# controller flags
NTL_CAMERA_CONTROL_NORMAL_PAUSE = 0x01
NTL_CAMERA_CONTROL_NOT_ROTATE = 0x02
NTL_CAMERA_CONTROL_NOT_ZOOM = 0x04

CNtlCamera = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtl2DTimeSequence = object  # forward declaration (python: "what is a forward declaration")
CNtl3DTimeSequence = object  # forward declaration (python: "what is a forward declaration")

#/ 카메라 위치 정보를 담기위한 구조체
@dataclass  # was a struct
class SCameraData:
    self.fTime: "RwReal" = None  #/< 시간
    self.vPos: "RwV3d" = None  #/< 카메라 위치
    self.vTargetPos: "RwV3d" = None  #/< 카메라 타겟 위치

VecCamaraData = list


class CNtlCameraController:
    # protected:  (we are all consenting adults here)

    self.m_bPause: "RwBool" = None
    self.m_bFinish: "RwBool" = None
    self.m_byType: "RwUInt8" = None
    self.m_byFlags: "RwUInt8" = None
    self.m_matTrans: "RwMatrix" = None  # camera trans matrix
    self.m_fTargetHeightRatio: "RwReal" = None

    self.m_fHeightRatioBonus: "float" = None

    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def UpdateCameraTrans(self, pCamPos, pLookAt, fDistOffset=0.0) -> None: ...
    def SetVisibleAllObject(self, bVisible) -> None: ...  #< 객체들의 보임을 설정한다.
    def GetActorOffset(self, pActor) -> "RwReal": ...


    # public:  (we are all consenting adults here)
    def __del__(self): ...
    def Enter(self) -> None:
        pass
    def Exit(self) -> None:
        pass
    def Update(self, fElapsed) -> None:
        pass
    def UpdateData(self, bUpdate=True) -> None:
        pass
    def ZoomInOut(self, fDelta) -> None:
        pass
    def MoveSmoothing(self, bEnable) -> None:
        pass
    def SetActiveActor(self, pActor) -> None:
        pass
    def IsCollisionCheck(self) -> "RwBool":
        return True
    def IsInterpCheck(self) -> "RwBool":
        return True
    def UserCameraControlEnable(self, bEnable) -> None:
        pass
    def ResetCamera(self) -> None:
        pass

    def SetType(self, byType) -> None: ...
    def GetType(self) -> "RwUInt8": ...

    def SetFlags(self, byFlags) -> None: ...
    def GetFlags(self) -> "RwUInt8": ...

    def Pause(self, bPause) -> None: ...
    def IsPause(self) -> "RwBool": ...

    def Finish(self) -> None: ...
    def IsFinish(self) -> "RwBool": ...

    def SetTargetHeightRatio(self, fRatio) -> None:  #/< Sets the height ratio of the camera target.
        m_fTargetHeightRatio = fRatio

    def SetTargetHeightRatioBonus(self, fRatio) -> None:
        m_fHeightRatioBonus = fRatio

def SetType(self, byType) -> None:
    m_byType = byType

def GetType(self) -> "RwUInt8":
    return m_byType

def SetFlags(self, byFlags) -> None:
    m_byFlags = byFlags

def GetFlags(self) -> "RwUInt8":
    return m_byFlags

def Pause(self, bPause) -> None:
    m_bPause = bPause

def IsPause(self) -> "RwBool":
    return m_bPause

def Finish(self) -> None:
    m_bFinish = True

def IsFinish(self) -> "RwBool":
    return m_bFinish


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlCameraNormalController(CNtlCameraController):

    # private:  (we are all consenting adults here)

    class ECameraNormalFlag(IntEnum):
        CAMERA_NORAML_NONE = 0x00
        CAMERA_NORAML_ROTATE = 0x01
        CAMERA_NORAML_ZOOM_INOUT = 0x02

    class ECameraSMootingFlg(IntEnum):
        CAMERA_NORAML_SMOOTHING_NONE = 0x00
        CAMERA_NORAML_SMOOTHING_LERP = 0x01
        CAMERA_NORAML_SMOOTHING_FOLLOW_START = 0x02
        CAMERA_NORAML_SMOOTHING_FOLLOW_ADJUST = 0x03
        CAMERA_NORAML_SMOOTHING_FOLLOW = 0x04
        CAMERA_NORAML_SMOOTHING_STOP = 0x05

    self.m_byUpdateFlags: "RwUInt8" = None  # camera의 update를 나타내는 flag.
    self.m_bySmoothingFlag: "RwUInt8" = None  # camera의 update smoothing 보간.
    self.m_fSmoothTime: "RwReal" = None  # smooth time.
    self.m_fSmoothDist: "RwReal" = None  # smooth distance
    self.m_bSmoothLookAtEnable: "RwBool" = None  # smooth look at enable
    self.m_vSmoothLookAt: "RwV3d" = None  # smooth look at position
    self.m_vPrevActorPos: "RwV3d" = None  # previous actor position.

    self.m_fDesiredDist: "RwReal" = None  # 스프링 효과를 위해 썼다.
    self.m_fDeltaDist: "RwReal" = None  # 마우스 wheel delta distance.
    self.m_vLerpPos: "RwV3d" = None  # 카메라 보정 offset.
    self.m_fLerpSpeed: "RwReal" = None  # 카메라 보정 speed.

    self.m_pActor: "CNtlSobActor" = None

    # private:  (we are all consenting adults here)

    def EnableRotate(self, bEnable) -> None: ...
    def EnableZoomInOut(self, bEnable) -> None: ...
    def EnableSmoothingLerp(self, bEnable) -> None: ...

    def GetLookAt(self, pActor) -> "RwV3d": ...
    def UpdateSmoothLookAt(self, vLookAt, fElapsed, fSpeed) -> "RwBool": ...

    def UpdateZoomInOut(self, fElapsed) -> None: ...
    def UpdateSmoothSmoothNone(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None: ...
    def UpdateSmoothLerp(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None: ...
    def UpdateSmoothFollowStart(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None: ...
    def UpdateSmoothFollowAdjust(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None: ...
    def UpdateSmoothSmoothFollow(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None: ...
    def UpdateSmoothSmoothStop(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def UpdateData(self, bUpdate=True) -> None: ...
    def ZoomInOut(self, fDelta) -> None: ...
    def MoveSmoothing(self, bEnable) -> None: ...
    def ResetCamera(self) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def GetActiveActor(self) -> "CNtlSobActor": ...

#////////////////////////////////////////////////////////////////////////
# Create by agebreak 2008.02.11
# 1인칭 카메라 컨트롤러
class CNtlCameraFPSController(CNtlCameraController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False
    def ZoomInOut(self, fDelta) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def SetLookAtDir(self, vCurrLookAt, vTargetLookAt) -> None: ...
    def EnableZoomInOut(self, bEnable) -> None: ...  #/< 줌이 가능한지 설정한다 (스카우터는 줌이 안된다)
    def AddPitch(self, fDeltaPitch) -> None: ...
    def AddYaw(self, fDeltaYaw) -> None: ...
    # protected:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
    self.m_pActor: "CNtlSobActor" = None  #/< 메인이 되는 Actor
    self.m_bEnableZoom: "RwBool" = None  #/< 줌 가능 플래그
    self.m_fOldDist: "RwReal" = None  #/< 이전 카메라 distance
    self.m_vStartPos: "RwV3d" = None  #/< 원래 카메라 위치
    self.m_vTargetPos: "RwV3d" = None  #/< 변화될 1인칭 카메라 위치
    self.m_vCurrLookAt: "RwV3d" = None  #/< 원래 보고 있는 방향
    self.m_vTargetLookAt: "RwV3d" = None  #/< 변경될 보고 있는 방향
    self.m_fInterTime: "RwReal" = None  #/< 보간되는 시간 누적
    self.m_bInter: "RwBool" = None  #/< 현재 보간중인지 여부 플래그
    self.m_fOrgPitch: "RwReal" = None  #/< 원래 카메라 Pitch 값
    self.m_fOrgYaw: "RwReal" = None  #/< 원래 카메라 Yaw 값
    self.m_uiMoveFlag: "RwUInt32" = None  #/< 키보드 이동 Flag

#////////////////////////////////////////////////////////////////////////
#/ Create by agebreak 2007.11.27
#/ 자유롭게 이동할 수 있는 프리 카메라 컨트롤러 (DT 에디터에서 사용한다.)
class CNtlFreeCameraController(CNtlCameraController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":  #/< 충돌체크를 하지 않는다.
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False


    def Move(self, moveType, fSpeed) -> None: ...  #/< 카메라를 이동시킨다.
    def Stop(self) -> None: ...
    def UpdateRotate(self, vCamPos) -> None: ...

    def SetMoveSpeed(self, fSpeed) -> None:  #/< 카메라 이동 속도를 세팅한다.
        m_fMoveSpeed = fSpeed
    def GetMoveSpeed(self) -> "RwReal":  #/< 카메라 이동 속도를 반환한다.
        return m_fMoveSpeed

    # protected:  (we are all consenting adults here)
    self.m_vPrevMoveFlag: "RwUInt32" = None  #/< 이전 무브 플래그를 저장한다. (키를 눌러도 지속적으로 플래그가 날라오지 않기때문에)
    self.m_fPrevSpeed: "RwReal" = None  #/< 이전 속도를 저장한다.
    self.m_fMoveSpeed: "RwReal" = None  #/< 카메라 이동 속도
    self.m_box: "RwBBox" = None  #/< 카메라 이동 한계

#////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class SObserverCameraData:
    self.nIndex: "RwInt32" = None
    self.vPos: "RwV3d" = None
    self.vTarget: "RwV3d" = None

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlCameraShakeController(CNtlCameraController):
    # private:  (we are all consenting adults here)

    self.m_fShakeElapsedTime: "RwReal" = None
    self.m_fShakeFactor: "RwReal" = None
    self.m_fShakeMaxHeightFactor: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def SetShakeFactor(self, fWeightValue, fHeightValue) -> None: ...
    def GetShakeFactor(self, fWeightValue, fHeightValue) -> None: ...
    def ResetShakeFactor(self) -> None: ...

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlCameraDashController(CNtlCameraController):
    class ECameraDashState(IntEnum):
        CAMERA_DASH_STATE_START = auto()
        CAMERA_DASH_STATE_LOOP = auto()
        CAMERA_DASH_STATE_END = auto()

    # private:  (we are all consenting adults here)

    self.m_byCameraDashState: "RwUInt8" = None

    self.m_fTime: "RwReal" = None
    self.m_fStartTime: "RwReal" = None
    self.m_fDashSpeed: "RwReal" = None
    self.m_bArrival: "RwBool" = None

    self.m_vStartPos: "RwV3d" = None
    self.m_vDestPos: "RwV3d" = None

    self.m_pActor: "CNtlSobActor" = None

    # private:  (we are all consenting adults here)

    def ResetData(self) -> None: ...

    def CalcCameraTrans(self, fSpeed, fLimitLen, fElapsed) -> None: ...
    def CalcCameraEndTrans(self, fElapsed) -> None: ...

    def UpdateStart(self, fElapsed) -> None: ...
    def UpdateLoop(self, fElapsed) -> None: ...
    def UpdateEnd(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def UpdateData(self, bUpdate=True) -> None: ...

    def SetActiveActor(self, pActor) -> None: ...

    # public:  (we are all consenting adults here)

    def SetDashSpeed(self, fDashSpeed) -> None: ...

    def SetDashDest(self, pDest) -> None: ...

def SetDashSpeed(self, fDashSpeed) -> None:
    m_fDashSpeed = fDashSpeed

def SetDashDest(self, pDest) -> None:
    RwV3dAssignMacro(m_vDestPos, pDest)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \ingroup NtlSimulation
# \brief 상인 NPC를 클릭할 때 사용되는 카메라
#
# \date 2009-08-18
# \author agebreak
class CNtlCameraNpcController(CNtlCameraController):
    class ECameraNpcState(IntEnum):
        CAMERA_NPC_STATE_NONE = auto()
        CAMERA_NPC_STATE_START = auto()
        CAMERA_NPC_STATE_LOOP = auto()
        CAMERA_NPC_STATE_END = auto()

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def UpdateData(self, bUpdate=True) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False

    # private:  (we are all consenting adults here)
    def UpdateStart(self, fElapsed) -> None: ...
    def UpdateLoop(self, fElapsed) -> None: ...
    def UpdateEnd(self, fElapsed) -> None: ...
    def ChangeState(self, iState) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_eState: "ECameraNpcState" = None
    self.m_hLookAtSerialId: "SERIAL_HANDLE" = None
    self.m_pSeq: "CNtl2DTimeSequence" = None
    self.m_vStartPos: "RwV3d" = None
    self.m_vIdleOffsetPos: "RwV3d" = None

    self.m_vDir: "RwV3d" = None
    self.m_matRot: "RwMatrix" = None
    self.m_fTime: "RwReal" = None

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# 그래픽팀으로 받은 데이터를 이용하는 카메라 컨트롤러 추상 클래스.
# 관련 함수들이 구현되어 있다.
class CNtlCameraFromArtData(CNtlCameraController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    @abstractmethod
    def Enter(self) -> None: ...
    @abstractmethod
    def Exit(self) -> None: ...
    @abstractmethod
    def Update(self, fElapsed) -> None: ...
    @abstractmethod
    def ChangeState(self, iState) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False

    # protected:  (we are all consenting adults here)
    def AddCameraData(self, fTime, posX, posY, posZ, targetX, targetY, targetZ, pVecCameraData) -> None: ...
    def CreateSequenceData(self, ppSeqPos, ppSeqTarget, pVecCamaraData) -> None: ...  #/< 시퀀스 데이터를 생성한다.
    def UpdateCameraTrans(self, pCamPos, pLookAt, fDistOffset=0.0) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_fTime: "RwReal" = None
    self.m_pActor: "CNtlSobActor" = None
    self.m_matDir: "RwMatrix" = None
    self.m_ActPos: "RwV3d" = None


class CNtlCameraDragonBallController(CNtlCameraFromArtData):
    # public:  (we are all consenting adults here)
    class ECameraDBState(IntEnum):
        CAMERA_DB_STATE_NONE = auto()
        CAMERA_DB_STATE_START = auto()
        CAMERA_DB_STATE_LOOP = auto()
        CAMERA_DB_STATE_SCATTER = auto()
        CAMERA_DB_STATE_END = auto()

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def ChangeState(self, iState) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateStart(self, fElapsed) -> None: ...
    def UpdateLoop(self, fElapsed) -> None: ...
    def UpdateScatter(self, fElapsed) -> None: ...  #/< 카메라 흩어질때의 카메라 연출
    def UpdateEnd(self, fElapsed) -> None: ...
    def CreateScatterData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_eState: "ECameraDBState" = None
    self.m_pSeqPos: "CNtl3DTimeSequence" = None
    self.m_pSeqTarget: "CNtl3DTimeSequence" = None
    self.m_vecData: "VecCamaraData" = None
    self.m_pScatterSeqPos: "CNtl3DTimeSequence" = None
    self.m_pScatterSeqTarget: "CNtl3DTimeSequence" = None
    self.m_vecScatterData: "VecCamaraData" = None
    self.m_DataIdle: "SCameraData" = None

    self.m_fOrgFov: "RwReal" = None  #/< 원래 FOV값

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# 타임머신 연출용 카메라 컨트롤러
class CNtlCameraTimeMachineController(CNtlCameraFromArtData):
    # public:  (we are all consenting adults here)
    class ECameraTMState(IntEnum):
        CAMERA_TM_STATE_NONE = auto()
        CAMERA_TM_STATE_START = auto()
        CAMERA_TM_STATE_END = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False
    def ChangeState(self, iState) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateStart(self, fElapsed) -> None: ...
    def UpdateEnd(self, fElspase) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_eState: "ECameraTMState" = None
    self.m_vecCameraData: "VecCamaraData" = None
    self.m_pSeqPos: "CNtl3DTimeSequence" = None
    self.m_pSeqTarget: "CNtl3DTimeSequence" = None

#////////////////////////////////////////////////////////////////////////


CNtlDTNodeBase = object  # forward declaration (python: "what is a forward declaration")
CNtlDTProp = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobCameraNode(CNtlSob):
    # protected:  (we are all consenting adults here)

    ListChildNode = list

    self.m_hCinematic: "CINEMATIC_HANDLE" = None
    self.m_listChildNode: "ListChildNode" = None

    # protected:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def Enter(self) -> None: ...

    def Exit(self) -> None:
        pass

    def IsFinish(self) -> "RwBool": ...

    def SetCinematicInstance(self, hCinematic) -> None: ...

    def AddChildNode(self, pChildNode) -> None: ...

class CNtlSobCameraActorDist(CNtlSobCameraNode):
    # private:  (we are all consenting adults here)

    self.m_fCurrTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None

    self.m_bDynamicLookAt: "RwBool" = None
    self.m_hLookAtSerialId: "SERIAL_HANDLE" = None
    self.m_fHeightOffset: "RwReal" = None
    self.m_fAngleX: "RwReal" = None
    self.m_fAngleY: "RwReal" = None
    self.m_fDistance: "RwReal" = None
    self.m_vLookAt: "RwV3d" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def Enter(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def SetData(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt) -> None: ...
    def SetDynamicLookAtData(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime) -> None: ...

class CNtlSobCameraRotate(CNtlSobCameraNode):
    # private:  (we are all consenting adults here)

    class AnonymousEnum970(IntEnum):
        CAMERA_DT_AXIS_X_ROTATE = 0x01
        CAMERA_DT_AXIS_Y_ROTATE = 0x02
        CAMERA_DT_AXIS_Z_ROTATE = 0x04

    self.m_byRotType: "RwUInt8" = None

    self.m_fCurrTime: "RwReal" = None
    self.m_fInterTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None

    self.m_fCurrAngleX: "RwReal" = None
    self.m_fCurrAngleY: "RwReal" = None
    self.m_fCurrAngleZ: "RwReal" = None
    self.m_fLastAngleX: "RwReal" = None
    self.m_fLastAngleY: "RwReal" = None
    self.m_fLastAngleZ: "RwReal" = None
    self.m_fIncAngleX: "RwReal" = None
    self.m_fIncAngleY: "RwReal" = None
    self.m_fIncAngleZ: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def SetAxisXData(self, fLastAngleX, fInterTime, fLifeTime) -> None: ...
    def SetAxisYData(self, fLastAngleY, fInterTime, fLifeTime) -> None: ...
    def SetAxisZData(self, fLastAngleZ, fInterTime, fLifeTime) -> None: ...

    def SetAxisXYZData(self, fLastAngleX, fLastAngleY, fLastAngelZ, fInterTime, fLifeTime) -> None: ...

class CNtlSobCameraFov(CNtlSobCameraNode):
    # private:  (we are all consenting adults here)

    self.m_fCurrTime: "RwReal" = None
    self.m_fInterTime: "RwReal" = None

    self.m_fCurrFov: "RwReal" = None
    self.m_fIncFov: "RwReal" = None
    self.m_fLastFov: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def SetFovData(self, fLastFov, fInterTime) -> None: ...

class CNtlSobCameraPauseNode(CNtlSobCameraNode):
    # private:  (we are all consenting adults here)

    self.m_fCurrTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None

    self.m_bLoop: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def SetData(self, fLifeTime, bLoop=False) -> None: ...


class CNtlSobCameraSplineNode(CNtlSobCameraNode):
    # public:  (we are all consenting adults here)

    class EDTSplineMode(IntEnum):
        DT_SPLINE_POS_CAMERA_LOOKAT_ACTOR = auto()
        DT_SPLINE_POS_ACTOR_LOOKAT_ACTOR = auto()
        DT_SPLINE_POS_ACTOR_LOOKAT_TWO_ACTOR = auto()
        DT_SPLINE_POS_LOOKAT_ACTOR = auto()
        DT_SPLINE_SELF = auto()
        DT_SPLINE_ACTOR_REF = auto()  # 명령이 동작되는 시점의 actor의 정보.

    @dataclass  # was a struct
    class SSplineNodeLookAtActor:
        self.hLookAtSerialId: "SERIAL_HANDLE" = None
        self.fLookAtHeightOffset: "RwReal" = None

    # private:  (we are all consenting adults here)

    self.m_strPropKey: "str" = None
    self.m_pDTNode: "CNtlDTNodeBase" = None
    self.m_pDTProp: "CNtlDTProp" = None

    self.m_fCurrTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None

    self.m_eMode: "EDTSplineMode" = None
    self.m_hPosSerialId: "SERIAL_HANDLE" = None
    self.m_sLookAtActor: "SSplineNodeLookAtActor" = None
    self.m_vStartPos: "RwV3d" = None
    self.m_fAngleX: "RwReal" = None
    self.m_fAngleY: "RwReal" = None
    self.m_fAngleZ: "RwReal" = None

    # private:  (we are all consenting adults here)

    def UpdateLookAtActorMode(self, fElapsed) -> None: ...

    def EnterPosCameraLookAtActorMode(self) -> None: ...
    def EnterPosActorLookAtActorMode(self) -> None: ...
    def EnterPosActorLookAtTwoActorMode(self) -> None: ...
    def EnterPosLookAtActorMode(self) -> None: ...
    def EnterSelfMode(self) -> None: ...
    def EnterSelfModeActorRef(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def Enter(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def SetPosition(self, pPos) -> None: ...
    def SetDirection(self, pDir) -> None: ...

    def SetDataPosCameraLookAtActor(self, hSerialId, fHeightOffset, pPropKey, fLifeTime) -> None: ...
    def SetDataPosActorLookAtActor(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime) -> None: ...
    def SetDataPosActorLookAtTwoActor(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime) -> None: ...
    def SetDataPosLookAtActor(self, vPos, fAngleY, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime) -> None: ...
    def SetDataSelf(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, fLifeTime) -> None: ...
    def SetDataSelfBeginActorRef(self, hSerialId, pPropKey, fLifeTime) -> None: ...
    def SetDataSelfActorRef(self, hSerialId, pPropKey, fLifeTime) -> None: ...


class CNtlCameraDTController(CNtlCameraController):
    # private:  (we are all consenting adults here)

    ListNode = list
    ListPauseNode = list

    self.m_fCurrFov: "RwReal" = None
    self.m_bAttributeRestore: "RwBool" = None

    self.m_listNode: "ListNode" = None
    self.m_listLoopPause: "ListPauseNode" = None

    # private:  (we are all consenting adults here)

    def AddListNode(self, pNode, AttachNode) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...

    def Exit(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def UpdateData(self, bUpdate=True) -> None: ...

    def IsCollisionCheck(self) -> "RwBool":  #/< 충돌체크를 하지 않는다.
        return False

    def IsInterpCheck(self) -> "RwBool":
        return False

    def SetActiveActor(self, pActor) -> None: ...

    # public:  (we are all consenting adults here)

    def SetAttributeRestore(self, bRestore) -> None: ...

    def AddDTSoftActorDistNode(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, AttachNode, hCinematic) -> None: ...
    def AddDTSoftActorDynamicLookAtDistNode(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, AttachNode, hCinematic) -> None: ...
    def AddDTSoftCurrentRotateX(self, fLastAngle, fInterTime, fLifeTime, AttachNode, hCinematic) -> None: ...
    def AddDTSoftCurrentRotateY(self, fLastAngle, fInterTime, fLifeTime, AttachNode, hCinematic) -> None: ...
    def AddDTSoftCurrentRotateZ(self, fLastAngle, fInterTime, fLifeTime, AttachNode, hCinematic) -> None: ...
    def AddDTSoftCurrentRotateXYZ(self, fLastAngleX, fLastAngleY, fLastAngleZ, fInterTime, fLifeTime, AttachNode, hCinematic) -> None: ...
    def AddDTSoftCurrentFov(self, fLastFov, fInterTime, AttachNode, hCinematic) -> None: ...
    def AddDTSoftPauseNode(self, fLifeTime, bLoop, AttachNode, hCinematic) -> None: ...
    def AddDTSplineCurrentDynamicLookAtNode(self, hSerialId, fHeightOffset, pPropKey, fLifeTime, bAttach, hCinematic) -> None: ...
    def AddDTSplineActorPositionDynamicLookAtNode(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, bAttach, hCinematic) -> None: ...
    def AddDTSplineActorPositionDynamicLookAtCenterNode(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, bAttach, hCinematic) -> None: ...
    def AddDTSplinePositionDynamicLookAtNode(self, vPos, fAngleY, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, bAttach, hCinematic) -> None: ...
    def AddSplineSelfNode(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, bAttach, hCinematic) -> None: ...
    def AddSplineSelfNodeBeginActorRef(self, hSerialId, pPropKey, bAttach, hCinematic) -> None: ...
    def AddSplineSelfNodeActorRef(self, hSerialId, pPropKey, bAttach, hCinematic) -> None: ...
    def ClearLoopPauseNode(self) -> None: ...


#
# \ingroup NtlSimulation
# \brief 천하제일 무도회에서 사용하는 옵저버용 고정 카메라 컨트롤러
#
# \date 2008-09-02
# \author agebreak
class CNtlCameraObserver(CNtlCameraDTController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":  #/< 충돌체크를 하지 않는다.
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False

    def SetIndex(self, nType, nIndex) -> None: ...  #/< 카메라의 인덱스를 설정한다.

    # protected:  (we are all consenting adults here)
    def LoadObserverCameraData(self) -> "RwBool": ...  #/< XML 파일로부터 카메라 데이터를 로드한다.

    # protected:  (we are all consenting adults here)
    self.m_nIndex: "RwInt32" = None
    dict m_mapPos  #/< 옵저버 카메라 위치 정보 벡터




class CNtlSobCameraExplosion(CNtlCameraController):

    # Declarations
    # public:  (we are all consenting adults here)
    EXPLOSION_MIN_DISTANCE = (25.)
    EXPLOSION_MAX_DISTANCE = (60.)

    class EXPLOSION_AXIS_TYPE(IntEnum):
        EXPLOSION_AXIS_TYPE_X = auto()
        EXPLOSION_AXIS_TYPE_Y = auto()
        EXPLOSION_AXIS_TYPE_Z = auto()

        EXPLOSION_AXIS_TYPE_COUNT = auto()
        EXPLOSION_AXIS_TYPE_INVALID = 0xffffffff

    class CExplosionAlgorithm:
        # protected:  (we are all consenting adults here)
        self.eAxisType: "EXPLOSION_AXIS_TYPE" = None

        # public:  (we are all consenting adults here)
        def __init__(self, eAxisType):
            return
        def __del__(self):
            return

        # public:  (we are all consenting adults here)
        @abstractmethod
        def IsActive(self) -> "bool": ...
        @abstractmethod
        def GetResult(self, matResult) -> None: ...
        @abstractmethod
        def Update(self, fElapsed) -> "bool": ...

    class CExplosionAlgorithm_Sin(CExplosionAlgorithm):
        # public:  (we are all consenting adults here)
        # Parameters
        self.fLifeTime: "RwReal" = None
        self.fFrequancy: "RwReal" = None
        self.fPhase: "RwReal" = None
        self.fAmp: "RwReal" = None
        self.fDescFactor: "RwReal" = None

        # protected:  (we are all consenting adults here)
        # Updated Informations
        self.bActive: "bool" = None
        self.fCurTime: "RwReal" = None
        self.fCurResult: "RwReal" = None

        # public:  (we are all consenting adults here)
        def __init__(self, eAxisType):
            super().__init__()  # was a C++ initializer list: CExplosionAlgorithm( eAxisType )
            fLifeTime = 0.
            fFrequancy = 1.
            fPhase = 0.
            fAmp = 1.
            fDescFactor = 1.

            bActive = True
            fCurTime = 0.
            fCurResult = 0.

        def IsActive(self) -> "bool":
            return bActive

        def GetResult(self, matResult) -> None:
            if not IsActive():
                return

            match eAxisType:
                case EXPLOSION_AXIS_TYPE_X:
                    matResult.pos.x += fCurResult
                break
                case EXPLOSION_AXIS_TYPE_Y:
                    matResult.pos.y += fCurResult
                break
                case EXPLOSION_AXIS_TYPE_Z:
                    matResult.pos.z += fCurResult
                break

        def Update(self, fElapsed) -> "bool":
            if not IsActive():
                return False

            if fCurTime + fElapsed <= fLifeTime:
                fCurTime += fElapsed

                CalculateSinExplosionAlgorithm()
            else:
                bActive = False

            return bActive

        # protected:  (we are all consenting adults here)

        def CalculateSinExplosionAlgorithm(self) -> None:
            fDescValue = ((fDescFactor - fCurTime < 0.) ? 0. : fDescFactor - fCurTime)
            fCurResult = sinf( 2. * rwPI * fCurTime * fFrequancy + fPhase ) * fAmp * fDescValue/ fDescFactor

    class CExplosionAlgorithm_Layer:
        # public:  (we are all consenting adults here)
        listdef_AlgorithmList = list

        # protected:  (we are all consenting adults here)
        self.bActive: "bool" = None
        self.defAlgorithmList: "listdef_AlgorithmList" = None

        # public:  (we are all consenting adults here)
        def __init__(self):
            bActive = True
        def __del__(self):
            DeleteAllAlgorithms()

        # public:  (we are all consenting adults here)
        def AddAlgorithm(self, pAlgorithm) -> None:
            defAlgorithmList.push_back( pAlgorithm )

        def DeleteAllAlgorithms(self) -> None:
            it = defAlgorithmList.begin()
            while True:  # was: for(; it != defAlgorithmList.end(); ++it)  TODO(snake): figure out what this loop does
                NTL_DELETE( *it )
            defAlgorithmList.clear()

        def GetResult(self, matResult) -> None:
            if not bActive:
                return

            it = defAlgorithmList.begin()
            while True:  # was: for(; it != defAlgorithmList.end(); ++it)  TODO(snake): figure out what this loop does
                (*it).GetResult( matResult )

        def Update(self, fElapsed) -> "bool":
            if not bActive:
                return False

            bActiveRet = True

            it = defAlgorithmList.begin()
            while True:  # was: for(; it != defAlgorithmList.end(); ++it)  TODO(snake): figure out what this loop does
                bActiveRet &= (*it).Update( fElapsed )

            bActive = bActiveRet

            return bActive

    mapdef_AlgorithmLayerList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pActor: "CNtlSobActor" = None
    self.m_defAlgorithmLayerList: "mapdef_AlgorithmLayerList" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def SetActiveActor(self, pActor) -> None: ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":  #/< 충돌체크를 하지 않는다.
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False

    def AddSinExplosionAlgorithm_X(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None: ...
    def AddSinExplosionAlgorithm_Y(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None: ...
    def AddSinExplosionAlgorithm_Z(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def UpdateCamera(self, matResult) -> None: ...


class CNtlCameraTimeMachineArriveController(CNtlCameraController):

    # Declarations
    # public:  (we are all consenting adults here)
    class eTMARRIVE_STATE(IntEnum):
        eTMARRIVE_STATE_START = auto()
        eTMARRIVE_STATE_RUN = auto()
        eTMARRIVE_STATE_END = auto()

        eTMARRIVE_STATE_INVALID = 0xffffffff

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eState: "eTMARRIVE_STATE" = None
    self.m_pTimemachineActor: "CNtlSobActor" = None

    self.m_fOldFOV: "RwReal" = None

    self.m_fFOV: "RwReal" = None
    self.m_v3Pos: "RwV3d" = None
    self.m_v3Target: "RwV3d" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False

    def Start(self) -> None: ...
    def End(self) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def Run(self) -> None: ...


class CNtlCameraKnockDownMatrixController(CNtlCameraController):
    # Declarations
    # public:  (we are all consenting adults here)

    class ECameraKnockDownMatrixState(IntEnum):
        ECKDM_STATE_ZOOM = auto()
        ECKDM_STATE_LOOK = auto()

    class ECameraKnockDownMatrixBlur(IntEnum):
        ECKDM_BLUR_NONE = auto()
        ECKDM_BLUR_ENTER = auto()
        ECKDM_BLUR_LOOP = auto()
        ECKDM_BLUR_END = auto()


    # Member variables
    # protected:  (we are all consenting adults here)

    self.m_eState: "ECameraKnockDownMatrixState" = None
    self.m_fZoomSpeed: "RwReal" = None
    self.m_hTargetSerialId: "SERIAL_HANDLE" = None
    self.m_fTargetHeight: "RwReal" = None
    self.m_fTargetRound: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None

    self.m_byBlurState: "RwUInt8" = None
    self.m_fBlurTime: "RwReal" = None

    # private:  (we are all consenting adults here)

    def UpdateZoom(self, fElapsed) -> None: ...
    def UpdateLook(self, fElasped) -> None: ...

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # public:  (we are all consenting adults here)

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":  #/< 충돌체크를 하지 않는다.
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False

    def SetData(self, fLifeTime) -> None: ...

class CNtlCameraBusController(CNtlCameraNormalController):
    # public:  (we are all consenting adults here)
    class ECameraBusState(IntEnum):
        EBS_STATE_START = auto()
        EBS_STATE_USER_CONTROLL = auto()
        EBS_STATE_TRACE_BUSBACK = auto()

        EBS_STATE_NONE = auto()

    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sBusCameraStart:
        self.fOriginalMinDist: "RwReal" = None
        self.fOriginalMaxDist: "RwReal" = None
        self.fOriginalCurDist: "RwReal" = None
        self.fOriginalAngleX: "RwReal" = None
        self.fOriginalAngleY: "RwReal" = None
        self.fOriginalFov: "RwReal" = None

        self.fInterpolationElaped: "RwReal" = None
        self.fDestAngleY: "RwReal" = None

    @dataclass  # was a struct
    class sUserCamera:
        self.fChangeDelayTime: "RwReal" = None

        self.bChange: "RwBool" = None

    @dataclass  # was a struct
    class sBusTrace:
        self.fInterpolationTime: "RwReal" = None
        self.fInterpolationElaped: "RwReal" = None
        self.fOriginalAngleX: "RwReal" = None
        self.fOriginalAngleY: "RwReal" = None
        self.fDestAngleY: "RwReal" = None
        self.v3BusDir: "RwV3d" = None
        self.bTracing: "RwBool" = None

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":  #/< 충돌체크를 하지 않는다.
        return True
    def IsInterpCheck(self) -> "RwBool":
        return False

    def UserCameraControlEnable(self, bEnable) -> None: ...

    # protected:  (we are all consenting adults here)
    def ChangeState(self, eState) -> None: ...

    def InitTraceCamera(self) -> None: ...

    def Update_Start(self, fElapsed) -> None: ...
    def Update_UserCamera(self, fElapsed) -> None: ...
    def Update_TraceBusBack(self, fElapsed) -> None: ...

    def GetDeltaYaw(self, fOriginalAngleY, pbLeftTurn=None) -> "RwReal": ...

    # protected:  (we are all consenting adults here)
    self.m_eState: "ECameraBusState" = None

    self.m_BusStartCamera: "sBusCameraStart" = None
    self.m_UserCamera: "sUserCamera" = None
    self.m_BusTraceInfo: "sBusTrace" = None

class CNtlCameraTutorialController(CNtlCameraController):
    # Declarations
    # public:  (we are all consenting adults here)
    class AnonymousEnum1850(IntEnum):
        EYAW_FINISH = 0x01
        EPITCH_FINISH = 0x02

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pActor: "CNtlSobActor" = None

    self.m_uiType: "RwUInt32" = None
    self.m_uiTblIdx: "RwUInt32" = None

    self.m_vTargetPos: "RwV3d" = None

    self.m_byFinishFlag: "RwUInt8" = None

    RwReal m_fOldYaw, m_fCurYaw, m_fOffsetYaw
    RwReal m_fOldPitch, m_fCurPitch, m_fOffsetPitch

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def SetActiveActor(self, pActor) -> None: ...
    def IsCollisionCheck(self) -> "RwBool":  #/< 충돌체크를 하지 않는다.
        return False
    def IsInterpCheck(self) -> "RwBool":
        return False

    def SetData(self, uiType, uiTblIdx, vTargetPos) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def UpdateTargetPos(self) -> None: ...

    def UpdateYaw(self, fElapsed) -> None: ...
    def UpdatePitch(self, fElapsed) -> None: ...

    def GetActorOffset(self) -> "RwReal": ...

# #endif
