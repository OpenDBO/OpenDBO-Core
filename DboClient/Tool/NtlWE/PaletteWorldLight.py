# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteWorldLight.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteWorldLight.cpp` (680 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteWorldLight.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLLightObject import *  # noqa: F403 (it is fine)

from PaletteWorldLight import *  # noqa: F403 (it is fine)

# CPaletteWorldLight 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteWorldLight::IDD, pParent)
        def m_strColorR(_T) -> ",":
            def m_strColorG(_T) -> ",":
                def m_strColorB(_T) -> ",":
                    def m_strPosX(_T) -> ",":
                        def m_strPosY(_T) -> ",":
                            def m_strPosZ(_T) -> ",":
                                def m_strRotX(_T) -> ",":
                                    def m_strRotY(_T) -> ",":
                                        def m_strRotZ(_T) -> ",":
                                            def m_strRadius(_T) -> ",":
                                                def m_strSizeX(_T) -> ",":
                                                    def m_strSizeY(_T) -> ",":
                                                        def m_strSizeZ(_T) -> ",":
                                                            def m_strTapS(_T) -> ",":
                                                                def m_strTapR(_T) -> ",":
                                                                    def m_strTapT(_T) -> ",":
                                                                        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIST_WORLDLIGHT, m_WorldLightType)
    DDX_Control(pDX, IDC_WORLDLIGHT_PICKER, m_clrPicker)
    DDX_ColourPicker(pDX, IDC_WORLDLIGHT_PICKER, m_clrDiffuser)
    DDX_Control(pDX, IDC_RADIUS_SLIDER, m_RadiusSlider)
    DDX_Text(pDX, IDC_COLOR_R, m_strColorR)
    DDX_Text(pDX, IDC_COLOR_G, m_strColorG)
    DDX_Text(pDX, IDC_COLOR_B, m_strColorB)
    DDX_Text(pDX, IDC_POS_X, m_strPosX)
    DDX_Text(pDX, IDC_POS_Y, m_strPosY)
    DDX_Text(pDX, IDC_POS_Z, m_strPosZ)
    DDX_Text(pDX, IDC_ROT_X, m_strRotX)
    DDX_Text(pDX, IDC_ROT_Y, m_strRotY)
    DDX_Text(pDX, IDC_ROT_Z, m_strRotZ)
    DDX_Text(pDX, IDC_RADIUS, m_strRadius)
    DDX_Text(pDX, IDC_SIZE_X, m_strSizeX)
    DDX_Text(pDX, IDC_SIZE_Y, m_strSizeY)
    DDX_Text(pDX, IDC_SIZE_Z, m_strSizeZ)
    DDX_Text(pDX, IDC_TAP_S, m_strTapS)
    DDX_Text(pDX, IDC_TAP_R, m_strTapR)
    DDX_Text(pDX, IDC_TAP_T, m_strTapT)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_HSCROLL():
        #	ON_LBN_SELCHANGE(IDC_LIST_WORLDLIGHT, &CPaletteWorldLight::OnLbnSelchangeListWorldlight)
        def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListWorldlight):
            def END_MESSAGE_MAP():


                # CPaletteWorldLight 메시지 처리기입니다.

                def InitializeWorldData(self) -> "VOID":
                    UpdateData(True)

                    m_WorldLightType.ResetContent()
                    m_WorldLightType.InsertString(0, "WorldLight_Sphere")
                    m_WorldLightType.InsertString(1, "WorldLight_Box")
                    m_RadiusSlider.SetRange(0, dGET_WORLD_PARAM().WorldSectorSize / 2)

                    m_strTapT.Format("%.2f", dGETHDL().m_fObjMovementSensitivity)
                    m_strTapR.Format("%.2f", dGETHDL().m_RotationTabValue)
                    m_strTapS.Format("%.2f", dGETHDL().m_ScalingValue)

                    UpdateData(False)

                    SetColorData(255, 255, 255)
                    SetPositionData(0.0, 0.0, 0.0)
                    SetRotationData(0.0, 0.0, 0.0)
                    SetRadiusData(1.0)
                    SetSizeData(1.0, 1.0, 1.0)
                    SetWorldLight(-1)

                    UpdatePropertyData(None)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_COLOR_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_COLOR_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_COLOR_B).m_hWnd:
            ApplyColor()
        elif pMsg.hwnd == GetDlgItem(IDC_SIZE_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SIZE_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SIZE_Z).m_hWnd:
            ApplySize()
        elif pMsg.hwnd == GetDlgItem(IDC_ROT_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROT_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROT_Z).m_hWnd:
            ApplyRotate()
        elif pMsg.hwnd == GetDlgItem(IDC_RADIUS).m_hWnd:
            ApplyRadius()
        elif pMsg.hwnd == GetDlgItem(IDC_TAP_S).m_hWnd:
            if m_pCurWorldLight:
                UpdateData(True)

                dGETHDL().m_ScalingValue = RwReal(atof(m_strTapS.GetBuffer(0)))

                CLAMP(dGETHDL().m_ScalingValue, 1.0, dGET_WORLD_PARAM().WorldSectorSize)

                if m_pCurWorldLight.GetWorldLightType() == EPLWORLDLIGHT_BOX:
                    pWorldLight = m_pCurWorldLight

                    vScale: "RwV3d" = None
                    vScale.x = dGETHDL().m_ScalingValue
                    vScale.y = dGETHDL().m_ScalingValue
                    vScale.z = dGETHDL().m_ScalingValue

                    pWorldLight.SetScaleVector(vScale)
            UpdatePropertyData(m_pCurWorldLight)
        elif pMsg.hwnd == GetDlgItem(IDC_TAP_R).m_hWnd:
            UpdateData(True)

            dGETHDL().m_RotationTabValue = RwReal(atof(m_strTapS.GetBuffer(0)))
        elif pMsg.hwnd == GetDlgItem(IDC_TAP_T).m_hWnd:
            UpdateData(True)

            dGETHDL().m_fObjMovementSensitivity = RwReal(atof(m_strTapS.GetBuffer(0)))
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
                break
            case VK_RETURN:
                return True
                break
            case _:
                break

    return CDialog.PreTranslateMessage(pMsg)

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)

def EnableProperty(self, flag) -> None:
    UpdateData(True)

    GetDlgItem(IDC_WORLDLIGHT_PICKER).EnableWindow(flag & PWL_PROP_COLOR)
    GetDlgItem(IDC_COLOR_R).EnableWindow(flag & PWL_PROP_COLOR)
    GetDlgItem(IDC_COLOR_G).EnableWindow(flag & PWL_PROP_COLOR)
    GetDlgItem(IDC_COLOR_B).EnableWindow(flag & PWL_PROP_COLOR)

    GetDlgItem(IDC_POS_X).EnableWindow(False/*flag & PWL_PROP_POS*/)
    GetDlgItem(IDC_POS_Y).EnableWindow(False/*flag & PWL_PROP_POS*/)
    GetDlgItem(IDC_POS_Z).EnableWindow(False/*flag & PWL_PROP_POS*/)

    GetDlgItem(IDC_ROT_X).EnableWindow(flag & PWL_PROP_ROT)
    GetDlgItem(IDC_ROT_Y).EnableWindow(flag & PWL_PROP_ROT)
    GetDlgItem(IDC_ROT_Z).EnableWindow(flag & PWL_PROP_ROT)

    GetDlgItem(IDC_SIZE_X).EnableWindow(flag & PWL_PROP_SIZE)
    GetDlgItem(IDC_SIZE_Y).EnableWindow(flag & PWL_PROP_SIZE)
    GetDlgItem(IDC_SIZE_Z).EnableWindow(flag & PWL_PROP_SIZE)
    GetDlgItem(IDC_TAP_S).EnableWindow(flag & PWL_PROP_SIZE)

    GetDlgItem(IDC_RADIUS).EnableWindow(flag & PWL_PROP_RADIUS)
    GetDlgItem(IDC_RADIUS_SLIDER).EnableWindow(flag & PWL_PROP_RADIUS)

    UpdateData(False)


def SetColor(self, r, g, b) -> None:
    SetColorData( RwUInt8(r), RwUInt8(g), RwUInt8(b) )
    ApplyColor()

def SetColorData(self, r, g, b) -> None:
    UpdateData(True)

    m_strColorR.Format("%d", r)
    m_strColorG.Format("%d", g)
    m_strColorB.Format("%d", b)

    m_clrDiffuser = RGB(r, g, b)

    UpdateData(False)

def SetWorldLight(self, iIndex) -> None:
    UpdateData(True)

    m_WorldLightType.SetCurSel(iIndex)
    match iIndex:
        case 0:
            m_eWorldLightType = EPLWORLDLIGHT_SPHERE
        break
        case 1:
            m_eWorldLightType = EPLWORLDLIGHT_BOX
        break
        case _:
            m_eWorldLightType = EPLWORLDLIGHT_BASE

    UpdateData(False)

def SetPositionData(self, x, y, z) -> None:
    UpdateData(True)

    m_strPosX.Format("%.2f", x)
    m_strPosY.Format("%.2f", y)
    m_strPosZ.Format("%.2f", z)

    UpdateData(False)

def SetRadiusData(self, radius) -> None:
    UpdateData(True)

    m_RadiusSlider.SetPos(int(radius))
    m_strRadius.Format("%.2f", radius)

    UpdateData(False)

def SetRotationData(self, x, y, z) -> None:
    UpdateData(True)

    m_strRotX.Format("%.2f", x)
    m_strRotY.Format("%.2f", y)
    m_strRotZ.Format("%.2f", z)

    UpdateData(False)

def SetSizeData(self, x, y, z) -> None:
    UpdateData(True)

    m_strSizeX.Format("%.2f", x)
    m_strSizeY.Format("%.2f", y)
    m_strSizeZ.Format("%.2f", z)

    UpdateData(False)

def UpdatePropertyData(self, pEntity) -> None:
    m_pCurWorldLight = pEntity
    if pEntity == None or pEntity.GetClassType() != PLENTITY_WORLD_LIGHT:
        SetWorldLight(-1)
        EnableProperty(None)
    else:
        pWorldLight = m_pCurWorldLight
        match pWorldLight.GetWorldLightType():
            case EPLWORLDLIGHT_SPHERE:
                pWorldLightSphere = pWorldLight
                rgba = pWorldLightSphere.GetColor()
                vPos = pWorldLightSphere.GetPosition()

                EnableProperty(PWL_PROP_COLOR | PWL_PROP_POS | PWL_PROP_RADIUS)
                SetColorData(rgba.red, rgba.green, rgba.blue)
                SetPositionData(vPos.x, vPos.y, vPos.z)
                SetRadiusData(pWorldLightSphere.GetRadius())
                SetWorldLight(0)
                break
            case EPLWORLDLIGHT_BOX:
                pWorldLightBox = pWorldLight
                rgba = pWorldLightBox.GetColor()
                vPos = pWorldLightBox.GetPosition()
                pvSize = pWorldLightBox.GetScaleVector()
                pvRot = pWorldLightBox.GetRotate()

                EnableProperty(PWL_PROP_COLOR | PWL_PROP_POS | PWL_PROP_SIZE | PWL_PROP_ROT)
                SetColorData(rgba.red, rgba.green, rgba.blue)
                SetPositionData(vPos.x, vPos.y, vPos.z)
                SetSizeData(pvSize.x, pvSize.y, pvSize.z)
                SetRotationData(pvRot.x, pvRot.y, pvRot.z)
                SetWorldLight(1)
                break

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    UpdateData(True)

    SetRadiusData(RwReal(m_RadiusSlider.GetPos()))
    ApplyRadius()

    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def OnLbnSelchangeListWorldlight(self) -> None:
    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None
    match m_WorldLightType.GetCurSel():
        case 0:
            dGET_BRUSH_ENTITY() = CreateWorldLightShpere()
        UpdatePropertyData(dGET_BRUSH_ENTITY())
        break
        case 1:
            dGET_BRUSH_ENTITY() = CreateWorldLightBox()
        UpdatePropertyData(dGET_BRUSH_ENTITY())
        break

def CreateWorldLightShpere(self) -> "CNtlPLEntity":
    CreateParam: "SPLWorldLightCreateParam_Sphere" = None
    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
    eWorldLight = EPLWORLDLIGHT_SPHERE

    CreateParam._pUserData = eWorldLight
    CreateParam.pPos = vPos
    CreateParam.uiRed = 255
    CreateParam.uiGreen = 255
    CreateParam.uiBlue = 255
    CreateParam.fRadius = 5.0

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, None, CreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def CreateWorldLightBox(self) -> "CNtlPLEntity":
    CreateParam: "SPLWorldLightCreateParam_Box" = None
    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
    eWorldLight = EPLWORLDLIGHT_BOX

    CreateParam._pUserData = eWorldLight
    CreateParam.pPos = vPos
    CreateParam.uiRed = 255
    CreateParam.uiGreen = 255
    CreateParam.uiBlue = 255
    CreateParam.vScale.x = 10.0
    CreateParam.vScale.y = 10.0
    CreateParam.vScale.z = 10.0
    CreateParam.vRotate.x = 0.0
    CreateParam.vRotate.y = 0.0
    CreateParam.vRotate.z = 0.0

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, None, CreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def GetCreateParam(self) -> "SPLEntityCreateParam":
    UpdateData(True)

    match m_eWorldLightType:
        case EPLWORLDLIGHT_SPHERE:
            m_CreateParam_Sphere._pUserData = m_eWorldLightType
            m_CreateParam_Sphere.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            m_CreateParam_Sphere.fRadius = RwReal(.atof(m_strRadius.GetBuffer(0)))
            m_CreateParam_Sphere.uiRed = RwUInt8(.atoi(m_strColorR.GetBuffer(0)))
            m_CreateParam_Sphere.uiGreen = RwUInt8(.atoi(m_strColorG.GetBuffer(0)))
            m_CreateParam_Sphere.uiBlue = RwUInt8(.atoi(m_strColorB.GetBuffer(0)))
            return &m_CreateParam_Sphere
        break
        case EPLWORLDLIGHT_BOX:
            m_CreateParam_Box._pUserData = m_eWorldLightType
            m_CreateParam_Box.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            m_CreateParam_Box.uiRed = RwUInt8(.atoi(m_strColorR.GetBuffer(0)))
            m_CreateParam_Box.uiGreen = RwUInt8(.atoi(m_strColorG.GetBuffer(0)))
            m_CreateParam_Box.uiBlue = RwUInt8(.atoi(m_strColorB.GetBuffer(0)))
            m_CreateParam_Box.vRotate.x = RwReal(.atof(m_strRotX.GetBuffer(0)))
            m_CreateParam_Box.vRotate.y = RwReal(.atof(m_strRotY.GetBuffer(0)))
            m_CreateParam_Box.vRotate.z = RwReal(.atof(m_strRotZ.GetBuffer(0)))
            m_CreateParam_Box.vScale.x = RwReal(.atof(m_strSizeX.GetBuffer(0)))
            m_CreateParam_Box.vScale.y = RwReal(.atof(m_strSizeY.GetBuffer(0)))
            m_CreateParam_Box.vScale.z = RwReal(.atof(m_strSizeZ.GetBuffer(0)))
            return &m_CreateParam_Box
    return None

def GetCreateParam(self, pNtlPLEntity) -> "SPLEntityCreateParam":
    if pNtlPLEntity == None or pNtlPLEntity.GetClassType() != PLENTITY_WORLD_LIGHT:
        return None
    else:
        pWorldLight = pNtlPLEntity
        match pWorldLight.GetWorldLightType():
            case EPLWORLDLIGHT_SPHERE:
                pWorldLightSphere = pWorldLight

                m_eWorldLightTypeTemp = EPLWORLDLIGHT_SPHERE
                m_CreateParam_Sphere._pUserData = m_eWorldLightTypeTemp
                m_CreateParam_Sphere.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
                m_CreateParam_Sphere.fRadius = pWorldLightSphere.GetRadius()
                m_CreateParam_Sphere.uiRed = pWorldLightSphere.GetColor().red
                m_CreateParam_Sphere.uiGreen = pWorldLightSphere.GetColor().green
                m_CreateParam_Sphere.uiBlue = pWorldLightSphere.GetColor().blue
                return &m_CreateParam_Sphere
            case EPLWORLDLIGHT_BOX:
                pWorldLightBox = pWorldLight

                m_eWorldLightTypeTemp = EPLWORLDLIGHT_BOX
                m_CreateParam_Box._pUserData = m_eWorldLightTypeTemp
                m_CreateParam_Box.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
                m_CreateParam_Box.uiRed = pWorldLightBox.GetColor().red
                m_CreateParam_Box.uiGreen = pWorldLightBox.GetColor().green
                m_CreateParam_Box.uiBlue = pWorldLightBox.GetColor().blue
                m_CreateParam_Box.vRotate.x = pWorldLightBox.GetRotate().x
                m_CreateParam_Box.vRotate.y = pWorldLightBox.GetRotate().y
                m_CreateParam_Box.vRotate.z = pWorldLightBox.GetRotate().z
                m_CreateParam_Box.vScale.x = pWorldLightBox.GetScaleVector().x
                m_CreateParam_Box.vScale.y = pWorldLightBox.GetScaleVector().y
                m_CreateParam_Box.vScale.z = pWorldLightBox.GetScaleVector().z
                return &m_CreateParam_Box
    return None

def ApplyColor(self) -> None:
    if m_pCurWorldLight:
        UpdateData(True)

        clr: "RwRGBA" = None
        clr.red = RwUInt8(.atoi(m_strColorR.GetBuffer(0)))
        clr.green = RwUInt8(.atoi(m_strColorG.GetBuffer(0)))
        clr.blue = RwUInt8(.atoi(m_strColorB.GetBuffer(0)))

        CLAMP(clr.red, 0, 255)
        CLAMP(clr.green, 0, 255)
        CLAMP(clr.blue, 0, 255)

        m_pCurWorldLight.SetColor(clr.red, clr.green, clr.blue)

    UpdatePropertyData(m_pCurWorldLight)

def ApplyRotate(self) -> None:
    if m_pCurWorldLight:
        UpdateData(True)

        vRot: "RwV3d" = None
        vRot.x = RwReal(.atof(m_strRotX.GetBuffer(0)))
        vRot.y = RwReal(.atof(m_strRotY.GetBuffer(0)))
        vRot.z = RwReal(.atof(m_strRotZ.GetBuffer(0)))

        if m_pCurWorldLight.GetWorldLightType() == EPLWORLDLIGHT_BOX:
            pWorldLight = m_pCurWorldLight
            pWorldLight.SetRotate(vRot)
    UpdatePropertyData(m_pCurWorldLight)

def ApplyRadius(self) -> None:
    if m_pCurWorldLight:
        UpdateData(True)

        fRadius = RwReal(.atof(m_strRadius.GetBuffer(0)))

        CLAMP(fRadius, 0.5, dGET_WORLD_PARAM().WorldSectorSize / 2)

        if m_pCurWorldLight.GetWorldLightType() == EPLWORLDLIGHT_SPHERE:
            pWorldLight = m_pCurWorldLight
            pWorldLight.SetRadius(fRadius)
    UpdatePropertyData(m_pCurWorldLight)

def ApplySize(self) -> None:
    if m_pCurWorldLight:
        UpdateData(True)

        vScale: "RwV3d" = None
        vScale.x = RwReal(.atof(m_strSizeX.GetBuffer(0)))
        vScale.y = RwReal(.atof(m_strSizeY.GetBuffer(0)))
        vScale.z = RwReal(.atof(m_strSizeZ.GetBuffer(0)))

        CLAMP(vScale.x, 1.0, dGET_WORLD_PARAM().WorldSectorSize)
        CLAMP(vScale.y, 1.0, dGET_WORLD_PARAM().WorldSectorSize)
        CLAMP(vScale.z, 1.0, dGET_WORLD_PARAM().WorldSectorSize)

        if m_pCurWorldLight.GetWorldLightType() == EPLWORLDLIGHT_BOX:
            pWorldLight = m_pCurWorldLight
            pWorldLight.SetScaleVector(vScale)
    UpdatePropertyData(m_pCurWorldLight)

def CreateWorldLightByLightObject(self, pPLEntity) -> None:
    if pPLEntity and pPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
        pMgr = dGETMGR()
        pPLLightObject = pPLEntity

        CreateParam: "SPLWorldLightCreateParam_Sphere" = None
        vPos = pPLLightObject.GetPosition()
        eWorldLight = EPLWORLDLIGHT_SPHERE

        CreateParam._pUserData = eWorldLight
        CreateParam.pPos = vPos
        CreateParam.uiRed = RwUInt8(pPLLightObject.GetColor().red * 255.0)
        CreateParam.uiGreen = RwUInt8(pPLLightObject.GetColor().green * 255.0)
        CreateParam.uiBlue = RwUInt8(pPLLightObject.GetColor().blue * 255.0)
        CreateParam.fRadius = pPLLightObject.GetRadius()

        match pPLLightObject.GetLightType():
            case rpLIGHTPOINT:
                RwV3d vTempS, vTempE, vTemp
                vTemp.x = 0.0
                vTemp.y = -1.0
                vTemp.z = 0.0
                vTempS = vPos
                vTempE = vPos + vTemp * 256.0/*CreateParam.fRadius*/
                if pMgr.PickTerrain(vTempS, vTempE, vTemp):
                    vPos = vTemp
                else:
                    vPos = vTempE
            break
            case rpLIGHTSPOT:
                case rpLIGHTSPOTSOFT:
                    RwV3d vTempS, vTempE, vTemp
                    matTemp: "RwMatrix" = None

                    vTemp.x = 1.0
                    vTemp.y = 1.0
                    vTemp.z = 1.0
                    CNtlMath.MathGetMatrix(matTemp, vTemp, pPLLightObject.GetRotate(), CNtlPLGlobal.m_vZeroV3)
                    RwV3dTransformVector(vTemp, CNtlPLGlobal.m_vZAxisV3, matTemp)

                    vTempS = vPos
                    vTempE = vPos + vTemp * CreateParam.fRadius
                    if pMgr.PickTerrain(vTempS, vTempE, vTemp):
                        vPos = vTemp
                    else:
                        vPos = vTempE
                    CreateParam.fRadius = RwV3dLength(&(vTempS - vPos)) * tanf(pPLLightObject.GetAngle() * NTL_PI / 180.0)
            break
            case _:
                return

        CurSectorIdx = pMgr.GetSectorIdx(vPos)
        if CurSectorIdx != -1:
            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, None, CreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            pMgr.m_pSectors[CurSectorIdx].InsertIn2World(pNtlPLEntity, 5)
            ((AfxGetApp())).m_NtlWEApplication.m_pEventHandler.AddSelectedWorldLight(pNtlPLEntity)
