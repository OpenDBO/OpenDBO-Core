# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlCameraManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlCameraManager.h` (414 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlCameraManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 8. 08
# Abstract		: simulation layer camera manager
#
# Desc         :
#

# #ifndef __NTL_CAMERA_MANAGER_H__  (preprocessor? i barely know her)
__NTL_CAMERA_MANAGER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)

NTL_CAMERA_DEFAULT_FOV = 40.0
NTL_CAMERA_FOV_MAX_BONUS = 30.0

CNtlCamera = object  # forward declaration (python: "what is a forward declaration")
CNtlCameraController = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")


class CNtlGameCameraManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    class EActiveCamera(IntEnum):
        ACTIVE_BASE_THIRD = auto()
        ACTIVE_BASE_FREE = auto()

    # private:  (we are all consenting adults here)
    class CCAMInterpolation:
        # public:  (we are all consenting adults here)
        class eCAM_INTERP_TYPE(IntEnum):
            eCAM_INTERP_TYPE_RUN_FRONT = auto()
            eCAM_INTERP_TYPE_RUN_BACK = auto()
            eCAM_INTERP_TYPE_IDLE = auto()

            eCAM_INTERP_TYPE_MAX = auto()

        # typedef void (CNtlGameCameraManager::CCAMInterpolation::* pINTERP_FUNC)( RwReal, RwV3d&, RwV3d& )

        # private:  (we are all consenting adults here)
        self.m_fRadius: "RwReal" = None

        pINTERP_FUNC m_parStateFunc[eCAM_INTERP_TYPE_MAX][eCAM_INTERP_TYPE_MAX]

        self.m_eCAMInterpType: "eCAM_INTERP_TYPE" = None

        self.m_fOriginOldCamDist: "RwReal" = None
        self.m_fOriginCurCamDist: "RwReal" = None

        self.m_fSourceCamDist: "RwReal" = None
        self.m_fTargetCamDist: "RwReal" = None

        # public:  (we are all consenting adults here)
        def __init__(self): ...

        # public:  (we are all consenting adults here)
        def SetRadius(self, fRadius) -> None:
            m_fRadius = fRadius

        def ChangeInterpState(self, eInterpType, fElapsed, vCamPos, vLookAt, fOriginCamDist) -> None: ...

        def Update(self, fElapsed, vCamPos, vLookAt) -> None: ...

        # private:  (we are all consenting adults here)
        def OnMoveIdleToFront(self, fElapsed, vCamPos, vLookAt) -> None: ...
        def OnMoveFrontToFront(self, fElapsed, vCamPos, vLookAt) -> None: ...
        def OnMoveBack(self, fElapsed, vCamPos, vLookAt) -> None: ...
        def OnMoveIdle(self, fElapsed, vCamPos, vLookAt) -> None: ...

        def CalCamDist(self, vCamPos, vLookAt) -> "RwReal": ...
        def Interpolation(self, fElapsed, vCamPos, vLookAt, fSpeed) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_pInstance: "CNtlGameCameraManager" = None

    # ntl camera
    self.m_pCamera: "CNtlCamera" = None

    # camera control attribute
    self.m_fMinDist: "RwReal" = None  # minimun distance.
    self.m_fMaxDist: "RwReal" = None  # maximun distance.
    self.m_fDist: "RwReal" = None  # camera 현재 거리.

    self.m_fMinPitch: "RwReal" = None  # camera min pitch.
    self.m_fMaxPitch: "RwReal" = None  # camera max pitch.
    self.m_fPitch: "RwReal" = None  # camera current pitch.
    self.m_fYaw: "RwReal" = None  # camera current yaw.
    self.m_fRoll: "RwReal" = None  # camera current roll;

    self.m_vCamPos: "RwV3d" = None  # camera position
    self.m_vLookAt: "RwV3d" = None  # camera look at
    self.m_vUp: "RwV3d" = None  # camera up
    self.m_vOffset: "RwV3d" = None  # camera position offset
    self.m_vLookAtOffset: "RwV3d" = None  # camera position offset

    # camera controller
    self.m_bActorAlpha: "RwBool" = None
    self.m_pActor: "CNtlSobActor" = None

    self.m_eActiveCamera: "EActiveCamera" = None

    self.m_pThirdController: "CNtlCameraController" = None
    self.m_pFreeController: "CNtlCameraController" = None
    self.m_pBaseController: "CNtlCameraController" = None

    ListCameraController = list
    self.m_listController: "ListCameraController" = None

    self.m_bDTNodeAttach: "RwBool" = None
    self.m_bDTAttrRestore: "RwBool" = None

    self.m_bCollisionCheck: "RwBool" = None
    self.m_bInterpCheck: "RwBool" = None

    self.m_bFinishLock: "RwBool" = None
    self.m_bUpdateData: "RwBool" = None
    self.m_fCollisionObjCheckTime: "RwReal" = None
    self.m_bEnableCollisionObj: "RwBool" = None

    self.m_clCAMInterp: "CCAMInterpolation" = None

    self.m_fHeightRatioBonus: "float" = None

    # private:  (we are all consenting adults here)

    def AddController(self, pController) -> None: ...
    def RemoveController(self, byType) -> "RwBool": ...

    def CheckNormalControlPause(self) -> None: ...
    def CheckRotatePossible(self) -> "RwBool": ...
    def CheckZoomPossible(self) -> "RwBool": ...

    def WorldHeight(self, vCamPos, vLookAt) -> "RwBool": ...
    def UpdateCameraForWorld(self, vCamPos, vLookAt, fRadius) -> "RwBool": ...

    def CollisionActor(self, vCamPos, vLookAt) -> None: ...
    def CollisionObj(self) -> None: ...
    #    void CullingEffect();                                       ///< 이펙트 컬링 유무를 테스트한다.

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlGameCameraManager": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...
    def SetActiveCamera(self, pCamera) -> None: ...
    def SetActiveActor(self, pSobActor) -> None: ...
    def FindController(self, byType) -> "CNtlCameraController": ...

    # Free Camera를 위한 인터페이스
    def IsActiveFreeCamera(self) -> "RwBool": ...
    def FreeCameraMove(self, moveType, fSpeed=0.0) -> None: ...
    def FreeCameraMoveStop(self) -> None: ...
    def FreeCameraGetMoveSpeed(self) -> "RwReal": ...
    def FreeCameraSetMoveSpeed(self, fSpeed) -> None: ...

    # public:  (we are all consenting adults here)

    def GetYAxis(self) -> "RwV3d": ...

    def SetMinDist(self, fMinDist) -> None: ...
    def GetMinDist(self) -> "RwReal": ...

    def SetMaxDist(self, fMaxDist) -> None: ...
    def GetMaxDist(self) -> "RwReal": ...

    def SetDist(self, fDist) -> None: ...
    def GetDist(self) -> "RwReal": ...

    def SetMinPitch(self, fMinPitch) -> None: ...
    def GetMinPitch(self) -> "RwReal": ...

    def SetMaxPitch(self, fMaxPitch) -> None: ...
    def GetMaxPitch(self) -> "RwReal": ...

    def SetPitch(self, fPitch) -> None: ...
    def GetPitch(self) -> "RwReal": ...

    def SetYaw(self, fYaw) -> None: ...
    def GetYaw(self) -> "RwReal": ...

    def SetRoll(self, fRoll) -> None: ...
    def GetRoll(self) -> "RwReal": ...

    def AddPitch(self, fDeltaPitch) -> None: ...
    def AddYaw(self, fDeltaPitch) -> None: ...

    def ZoomInOut(self, fDelta) -> None: ...

    def MoveSmoothing(self, bEnable) -> None: ...

    def EnableUpdateData(self, bUpdateData) -> None: ...
    def EnableCollisionObj(self, bEnable) -> None:  #/< Set camera collision alpha handling for objects other than avatars
        m_bEnableCollisionObj = bEnable

    def UserCameraControlEnable(self, bEnable) -> None: ...

    # public:  (we are all consenting adults here)

    def Reset(self) -> None: ...
    def ResetAttribute(self) -> None: ...
    def ResetRotate(self) -> None: ...

    def ResetCamera(self) -> None: ...

    def SetFov(self, fFov) -> None: ...
    def GetFov(self) -> "RwReal": ...

    def SetHeightRatioBonus(self, fBonus) -> None: ...
    def GetHeightRatioBonus(self) -> "float": ...

    def SetLookAt(self, pLookAt) -> None: ...
    def GetLookAt(self) -> "RwV3d":
        return m_vLookAt

    def SetCameraPos(self, pPos) -> None: ...
    def GetCameraPos(self) -> "RwV3d": ...

    def GetCameraDir(self) -> "RwV3d": ...

    def AddCameraOffset(self, pPos) -> None: ...
    def GetCameraOffset(self) -> "RwV3d": ...

    def AddCameraLookAtOffset(self, pPos) -> None: ...
    def GetCameraLookAtOffset(self) -> "RwV3d": ...

    def SetCaptureScreenShot(self) -> None: ...

    def GetCamera(self) -> "CNtlCamera": ...

    # public:  (we are all consenting adults here)

    def SetCollisionCheck(self, bCollisionCheck) -> None: ...

    def IsCollisionCheck(self) -> "RwBool": ...

    def SetInterpCheck(self, bInterpCheck) -> None: ...

    def SetDTNodeAttach(self, bAttach) -> None: ...

    def SetDTAttributeRestore(self, bRestore) -> None: ...

    def AddDTSoftActorDistNode(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, hCinematic=INVALID_CINEMATIC_ID) -> None: ...
    def AddDTSoftActorDynamicLookAtDistNode(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, arg7=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSoftCurrentRotateX(self, fLastAngle, fInterTime, fLifeTime, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSoftCurrentRotateY(self, fLastAngle, fInterTime, fLifeTime, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSoftCurrentRotateZ(self, fLastAngle, fInterTime, fLifeTime, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSoftCurrentFov(self, fLastFov, fInterTime, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSoftPauseNode(self, fLifeTime, bLoop, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSplineSelfNode(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSplineSelfNodeBeginActor(self, hSerialId, pPropKey, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSplineSelfNodeActor(self, hSerialId, pPropKey, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSplineCurrentDynamicLookAtNode(self, hSerialId, fHeightOffset, pPropKey, fLifeTime, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSplineActorPositionDynamicLookAtNode(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSplineActorPositionDyncmicLookAtCenterNode(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def AddDTSplinePositionDynamicLookAtNode(self, vStartPos, fAngleY, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, hCinematic=INVALID_CINEMATIC_ID) -> None: ...

    def ClearLoopPauseNode(self) -> None: ...

    def FinishLock(self) -> None: ...

    def FinishUnLock(self) -> None: ...

    def IsFinishLock(self) -> "RwBool": ...

    # Explosion camera 관련 함수들
    # public:  (we are all consenting adults here)

    def AddSinExplosionAlgorithm_XAxis(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None: ...

    def AddSinExplosionAlgorithm_YAxis(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None: ...

    def AddSinExplosionAlgorithm_ZAxis(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None: ...


def GetNtlGameCameraManager() -> "CNtlGameCameraManager":
    return CNtlGameCameraManager.GetInstance()

def GetCamera(self) -> "CNtlCamera":
    return m_pCamera

def GetYAxis(self) -> "RwV3d":
    return m_vUp

def SetMinDist(self, fMinDist) -> None:
    m_fMinDist = fMinDist

def GetMinDist(self) -> "RwReal":
    return m_fMinDist

def SetMaxDist(self, fMaxDist) -> None:
    m_fMaxDist = fMaxDist

def GetMaxDist(self) -> "RwReal":
    return m_fMaxDist

def GetDist(self) -> "RwReal":
    return m_fDist

def SetMinPitch(self, fMinPitch) -> None:
    m_fMinPitch = fMinPitch

def GetMinPitch(self) -> "RwReal":
    return m_fMinPitch

def SetMaxPitch(self, fMaxPitch) -> None:
    m_fMaxPitch = fMaxPitch

def GetMaxPitch(self) -> "RwReal":
    return m_fMaxPitch

def GetPitch(self) -> "RwReal":
    return m_fPitch

def GetYaw(self) -> "RwReal":
    return m_fYaw

def GetRoll(self) -> "RwReal":
    return m_fRoll

def SetLookAt(self, pLookAt) -> None:
    RwV3dAssignMacro(m_vLookAt, pLookAt)

def AddCameraOffset(self, pOffset) -> None:
    RwV3dAdd(m_vOffset, m_vOffset, pOffset)

def GetCameraOffset(self) -> "RwV3d":
    return &m_vOffset

def AddCameraLookAtOffset(self, pOffset) -> None:
    RwV3dAdd(m_vLookAtOffset, m_vLookAtOffset, pOffset)

def GetCameraLookAtOffset(self) -> "RwV3d":
    return &m_vLookAtOffset

def IsCollisionCheck(self) -> "RwBool":
    return m_bCollisionCheck

# #endif
