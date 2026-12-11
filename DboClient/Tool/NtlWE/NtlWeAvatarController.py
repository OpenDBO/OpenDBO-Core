# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWeAvatarController.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWeAvatarController.cpp` (445 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)

from NtlWeAvatarController import *  # noqa: F403 (it is fine)

from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)

from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlCoreApi import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)

from NtlMovement import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

NTL_ZOOM_INOUT_SENSITIVITY = 0.03
NTL_MOUSE_SENSITIVITY_SCALE = 0.5
NTL_HEADING_UPDATE_TIME = 1.0

KEY_LOOTING_TIME = 0.5

def __init__(self):
    m_pWeAvatar(None),
m_bFirstCreate(False),
m_bAvatarCreate(False),
m_pCamera(None),
m_fZoomDist(20.)
    memset(m_sRotCharBack, 0, len(SCameraAutoRotate))
    m_bLButtonMoveFlag = False
    m_bRButtonMoveFlag = False
    m_bChangeHeadingFlag = False
    m_fChangeHeadingUpdateTime = 0.0

    m_sRotCharBack.bActive = False
    m_sRotCharBack.fCurr = 0.0
    m_sRotCharBack.fDelta = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CreateControl(self, pCamera, pVisualManager) -> None:
    m_pCamera = pCamera
    m_pVisualManager = pVisualManager

    if m_bFirstCreate == False:
        GetInputActionMap().LinkKeyboardMove(self, CNtlWeAvatarController.ActionMapKeyboardMove)
        GetInputActionMap().SetActive( True )
        GetInputActionMap().LinkJump(self, CNtlWeAvatarController.ActionJump)
        m_bFirstCreate = True

    if m_bAvatarCreate == False:
        CreateWeAvatar()

        GetNtlGameCameraManager().SetActiveCamera(m_pCamera)
        GetNtlGameCameraManager().SetActiveActor(m_pWeAvatar)
        GetNtlSLGlobal().SetSobAvatar(m_pWeAvatar)

        m_handleMouseWheel = CInputHandler.GetInstance().LinkMouseWheel(self, CNtlWeAvatarController.MouseWheelHandler)
        m_handleMouseMove = CInputHandler.GetInstance().LinkMouseMove(self, CNtlWeAvatarController.MouseMoveHandler)
        m_handleMouseDown = CInputHandler.GetInstance().LinkMouseDown(self, CNtlWeAvatarController.MouseDownHandler)
        m_handleMouseUp = CInputHandler.GetInstance().LinkMouseUp(self, CNtlWeAvatarController.MouseUpHandler)

        m_bAvatarCreate = True
        m_pCamera = pCamera

        SetZoomDist(m_fZoomDist)
    m_uiCurMoveFlags = 0

def UpdateControl(self, fElapsed) -> None:
    CLAMP(fElapsed, 0.0, 1.0)

    if m_bAvatarCreate:
        # dGET_WORLD_PARAM()->WorldPolyCnt = 0;

        API_CoreUpdate(fElapsed)
        GetNtlGameCameraManager().Update(fElapsed)

        if m_pVisualManager:
            m_pVisualManager.UpdateBeforeCamera(fElapsed)

        GetSceneManager().GetWorld().SetPlayerPosition(m_pWeAvatar.GetPosition())

def DestroyControl(self) -> None:
    if m_pWeAvatar != None:
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
        CNtlSLEventGenerator.SobDelete(pAvatarInfo.uiSerialId)

        m_pWeAvatar = None
        m_pCamera = None

        CInputHandler.GetInstance().UnLinkMouseWheel(m_handleMouseWheel)
        CInputHandler.GetInstance().UnLinkMouseMove(m_handleMouseMove)
        CInputHandler.GetInstance().UnLinkMouseDown(m_handleMouseDown)
        CInputHandler.GetInstance().UnLinkMouseUp(m_handleMouseUp)

        m_bAvatarCreate = False
        GetNtlSLGlobal().SetSobAvatar(None)

        GetInputActionMap().SetActive( False )

def CreateWeAvatar(self) -> None:
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pAvatarInfo.uiSerialId = 1

    #sPC_TBLDAT *pTblData = (sPC_TBLDAT*)API_GetTableContainer()->GetPcTable()->GetPcTbldat(RACE_NAMEK, PC_CLASS_SHADOW_KNIGHT, GENDER_ONE_SEX);
    pTblData = API_GetTableContainer().GetPcTable().GetPcTbldat(RACE_HUMAN, PC_CLASS_HUMAN_FIGHTER, GENDER_MALE)
    #sPC_TBLDAT *pTblData = (sPC_TBLDAT*)API_GetTableContainer()->GetPcTable()->GetPcTbldat(RACE_MAJIN, PC_CLASS_WONDER_MAJIN, GENDER_MALE);
    pAvatarInfo.sCharPf.tblidx = pTblData.tblidx

    wcscpy_s(pAvatarInfo.sCharPf.awchName, NTL_MAX_SIZE_CHAR_NAME+1, L"Saber")

    pAvatarInfo.sCharPf.sPcShape.byFace = 1
    pAvatarInfo.sCharPf.sPcShape.byHair = 1
    pAvatarInfo.sCharPf.sPcShape.byHairColor = 1
    pAvatarInfo.sCharPf.sPcShape.bySkinColor = 1

    pAvatarInfo.sCharPf.avatarAttribute.Str = 1
    pAvatarInfo.sCharPf.avatarAttribute.Con = 1
    pAvatarInfo.sCharPf.avatarAttribute.Foc = 1
    pAvatarInfo.sCharPf.avatarAttribute.Dex = 1
    pAvatarInfo.sCharPf.avatarAttribute.Sol = 1
    pAvatarInfo.sCharPf.avatarAttribute.Eng = 1

    pAvatarInfo.sCharPf.curLp = 100
    pAvatarInfo.sCharPf.avatarAttribute.MaxLp = 100
    pAvatarInfo.sCharPf.wCurEP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wMaxEP = 100
    pAvatarInfo.sCharPf.wCurRP = 100
    pAvatarInfo.sCharPf.avatarAttribute.wMaxRP = 100


    pAvatarInfo.sCharPf.avatarAttribute.fRunSpeed = 8.0
    pAvatarInfo.sCharPf.byLevel = 1
    pAvatarInfo.sCharPf.dwCurExp = 1
    pAvatarInfo.sCharPf.bIsAdult = True

    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurLoc.z = 0.0

    pAvatarInfo.sCharState.sCharStateBase.vCurDir.x = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.y = 0.0
    pAvatarInfo.sCharState.sCharStateBase.vCurDir.z = 1.0

    pAvatarInfo.wItemCount = 0
    pAvatarInfo.bySkillCount = 0
    pAvatarInfo.byHTBCount = 0

    pAvatarInfo.sWorldInfo.tblidx = 0
    pAvatarInfo.sWorldInfo.worldID = 0

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    if m_pWeAvatar == None:
        m_pWeAvatar = CNtlSobAvatar(CNtlSLEventGenerator.SobAvatarCreate(SLCLASS_AVATAR, pAvatarInfo.uiSerialId, pAvatarInfo.sCharState))

def SetVisibleWeAvatar(self, bVisible) -> None:
    NTL_ASSERTE(m_pWeAvatar != None)
    m_pWeAvatar.EnableVisible(bVisible)

    if bVisible == True:
        GetNtlGameCameraManager().SetActiveActor(m_pWeAvatar)
    else:
        GetNtlGameCameraManager().SetActiveActor(None)

def ActionMapKeyboardMove(self, uiMoveFlags) -> "int":
    if m_bActive:
        if uiMoveFlags == 0:
            CNtlSLEventGenerator.KeyboardMoveStop()
        else:
            CNtlSLEventGenerator.KeyboardMove(uiMoveFlags, False, 0.0)

    return 1

def ActionJump(self, uiMoveFlags) -> "int":
    if m_bActive:
        CNtlSLEventGenerator.ActionMapJump(uiMoveFlags)

    return 1

def MouseWheelHandler(self, uiMouseData) -> "int":
    pData = uiMouseData

    #120.f (Wheel
    #RwReal fDelta = -pData->zDelta * NTL_ZOOM_INOUT_SENSITIVITY;
    #GetNtlGameCameraManager()->ZoomInOut(fDelta);

    return True

def MouseMoveHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if pData.uiFlags & MK_RBUTTON:
        MouseMoveRBtnHandler(pData)

    return True

def MouseDownHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if pData.chBtnType == MOUSE_RBTN:
        m_iOldRButtonMouseX = pData.iPosX
        m_iOldRButtonMouseY = pData.iPosY
    CalcCameraRotateToCharBack()

    return True


def MouseUpHandler(self, uiMouseData) -> "int":
    NTL_FUNCTION("CAvatarController::MouseUpHandler")

    pData = uiMouseData
    if pData.chBtnType == MOUSE_RBTN:
        MouseUpRBtnHandler(pData)
    # camera auto rotate占쏙옙 占쏙옙占쏙옙占싼댐옙.
    CalcCameraRotateToCharBack()
    NTL_RETURN(1)

def GetInstance(self) -> "CNtlWeAvatarController":
    s_WeAvatarController: "CNtlWeAvatarController" = None
    return s_WeAvatarController

def SetActive(self, bFlag) -> None:
    CNtlWeController.SetActive(bFlag)

    if m_bActive:
        CInputActionMap.GetInstance().SetActive(True)
        CNtlWeAvatarController.GetInstance().SetVisibleWeAvatar(True)

        if m_pCamera and m_pWeAvatar:
            pCamera = m_pCamera.GetCamera()
            pFrame = RwCameraGetFrame(pCamera)
            m_pWeAvatar.SetPosition(pFrame.ltm.pos)
    else:
        CInputActionMap.GetInstance().SetActive(False)
        CNtlWeAvatarController.GetInstance().SetVisibleWeAvatar(False)

def CalcCameraRotateSensitivity(self, iPosX, iPosY, iMouseDeltaX, iMouseDeltaY) -> None:
    fDeltaYaw = (iMouseDeltaX * NTL_MOUSE_SENSITIVITY_SCALE)
    fDeltaPitch = (iMouseDeltaY * NTL_MOUSE_SENSITIVITY_SCALE)

    GetNtlGameCameraManager().AddYaw(fDeltaYaw)
    GetNtlGameCameraManager().AddPitch(-fDeltaPitch)

def CalcCameraRotateToCharBack(self) -> None:
    if m_uiCurMoveFlags == NTL_MOVE_NONE or m_bLButtonMoveFlag or m_bRButtonMoveFlag:
        m_sRotCharBack.bActive = False
    else:
        if not m_sRotCharBack.bActive:
            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
            vDir = pSobAvatar.GetDirection()
            fAngleY = CNtlMath.LineToAngleY(vDir)
            if fAngleY < 0.0:
                fAngleY += 360.0

            fCovAngleY = GetNtlGameCameraManager().GetYaw()
            if fCovAngleY >= 360.0:
                fCovAngleY -= 360.0

            #  회占쏙옙占쏙옙 占시곤옙 占쌥댐옙 占쏙옙占쏙옙 회占쏙옙占싱댐옙.
            #  카占쌨띰옙 angle 占쏙옙占쏙옙 character angle 占쏙옙占쏙옙.
            fSubAngleY = fCovAngleY - fAngleY

            if fSubAngleY > 0.0:
                if fSubAngleY > 180.0:  # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙킨占쏙옙.
                    m_sRotCharBack.fDelta = 360.0 - fSubAngleY
            else:  # 占쏙옙占쏙옙占쏙옙 占쏙옙占쌀쏙옙킨占쏙옙.
                m_sRotCharBack.fDelta = -fSubAngleY  #(시계 반대 방향이므로 빼줘야 한다.)
            else:
                if fSubAngleY > -180.0:  # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙킨占쏙옙.
                    m_sRotCharBack.fDelta = fabs(fSubAngleY)
            else:  # 占쏙옙占쏙옙占쏙옙 占쏙옙占쌀쏙옙킨占쏙옙.
                m_sRotCharBack.fDelta = -(360.0 - fabs(fSubAngleY))  # 시계 반대 방향이므로 빼줘야 한다.

            m_sRotCharBack.fCurr = 0.0
            m_sRotCharBack.bActive = True

def UpdateCameraRotateToCharBack(self, fElapsed) -> None:
    if not m_sRotCharBack.bActive:
        return

    fDeltaAngleY = 180.0 * fElapsed

    if m_sRotCharBack.fDelta > 0.0:
        if m_sRotCharBack.fCurr + fDeltaAngleY >= m_sRotCharBack.fDelta:
            fDeltaAngleY = m_sRotCharBack.fDelta - m_sRotCharBack.fCurr
            m_sRotCharBack.bActive = False
        else:
            m_sRotCharBack.fCurr += fDeltaAngleY

        GetNtlGameCameraManager().AddYaw(fDeltaAngleY)
    else:
        if m_sRotCharBack.fCurr - fDeltaAngleY <= m_sRotCharBack.fDelta:
            fDeltaAngleY = fabs(m_sRotCharBack.fCurr - m_sRotCharBack.fCurr)
            m_sRotCharBack.bActive = False
        else:
            m_sRotCharBack.fCurr -= fDeltaAngleY

        GetNtlGameCameraManager().AddYaw(-fDeltaAngleY)

def MouseUpRBtnHandler(self, pData) -> None:
    m_bRButtonMoveFlag = False

def MouseMoveRBtnHandler(self, pData) -> None:
    iDeltaX = (m_iOldRButtonMouseX - pData.iPosX)
    iDeltaY = (m_iOldRButtonMouseY - pData.iPosY)

    CalcCameraRotateSensitivity(pData.iPosX, pData.iPosY, iDeltaX, iDeltaY)

    m_iOldRButtonMouseX = pData.iPosX
    m_iOldRButtonMouseY = pData.iPosY

    m_bRButtonMoveFlag = True

def SetFov(self, fFov) -> None:
    if m_pCamera:
        m_pCamera.SetCalcFov(fFov)

def SetSpeed(self, fSpeed) -> None:
    if m_pWeAvatar:
        pAvatarAttr = CNtlSobAvatarAttr( m_pWeAvatar.GetSobAttr() )
        if pAvatarAttr:
            #pAvatarAttr->m_fRunSpeed = fSpeed;
            pAvatarAttr.SetRunSpeed(fSpeed)

    dGET_WORLD_PARAM().WorldCamSpeedPerSec = fSpeed

def SetPosition(self, pPos) -> None:
    if m_pWeAvatar:
        m_pWeAvatar.SetPosition(pPos)

def SetZoomDist(self, fZoom) -> None:
    fDist = GetNtlGameCameraManager().GetDist()

    if fZoom < 0.1:
        fZoom = 0.1

    m_fZoomDist = fZoom
    fDelta = fZoom - fDist

    GetNtlGameCameraManager().SetMaxDist(m_fZoomDist)
    GetNtlGameCameraManager().ZoomInOut(fDelta)

def Init(self) -> "VOID":
    GetSceneManager().SetSoundListener(m_pWeAvatar.GetSobProxy().GetPLMainEntity())
