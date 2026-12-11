# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteLightObject.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteLightObject.cpp` (861 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteLightObject.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldLTManager import *  # noqa: F403 (it is fine)

from PaletteLightObject import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from UpdateEvent import *  # noqa: F403 (it is fine)

# CPaletteLightObject 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteLightObject::IDD, pParent)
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
                                                def m_strAngle(_T) -> ",":
                                                    def m_pPLLightObjectCur(arg0) -> ",":
                                                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIGHTOBJECT_PICKER, m_clrPicker)
    DDX_ColourPicker(pDX, IDC_LIGHTOBJECT_PICKER, m_clrDiffuser)

    DDX_Control(pDX, IDC_LIST_LIGHT, m_LightType)
    DDX_Control(pDX, IDC_RADIUS_SLIDER, m_RadiusSlider)
    DDX_Control(pDX, IDC_ANGLE_SLIDER, m_AngleSlider)
    DDX_Control(pDX, IDC_SAMPLE_SLIDER, m_SampleSlider)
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
    DDX_Text(pDX, IDC_ANGLE, m_strAngle)
    DDX_Text(pDX, IDC_SAMPLE, m_strSample)
    DDX_Control(pDX, IDC_CHECK_DECAL, m_BtnDecal)
    DDX_Control(pDX, IDC_CHECK_WORLD_LIGHT, m_BtnWorldLight)
    DDX_Control(pDX, IDC_CHECK_VISIBLE_LINE, m_BtnVisibleLine)
    DDX_Control(pDX, IDC_CHECK_VISIBLE_PLANE, m_BtnVisiblePlane)
    DDX_Control(pDX, IDC_CHECK_ATTACH_MODE, m_BtnAttachMode)
    DDX_Control(pDX, IDC_SLIDER1, m_DummyScaleSlider)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_HSCROLL():
        def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListLight):
            def ON_BN_CLICKED(arg0, OnBnClickedRadioReal):
                def ON_BN_CLICKED(arg0, OnBnClickedRadioDummy):
                    def ON_BN_CLICKED(arg0, OnBnClickedCheckDecal):
                        def ON_BN_CLICKED(arg0, OnBnClickedCheckWorldLight):
                            def ON_BN_CLICKED(arg0, OnBnClickedCheckVisibleLine):
                                def ON_BN_CLICKED(arg0, OnBnClickedCheckVisiblePlane):
                                    def END_MESSAGE_MAP():


                                        # PaletteLightObject 메시지 처리기입니다.

                                        def InitializeWorldData(self) -> "VOID":
                                            UpdateData(True)

                                            m_LightType.ResetContent()
                                            m_LightType.InsertString(0, "Point Light")
                                            m_LightType.InsertString(1, "Spot Light")
                                            m_LightType.InsertString(2, "SoftSpot Light")
                                            #m_LightType.InsertString(3, "Directional Light");

                                            m_RadiusSlider.SetRange(0, dGET_WORLD_PARAM().WorldSectorSize)
                                            m_AngleSlider.SetRange(0, 90)
                                            m_SampleSlider.SetRange(1, 5)
                                            m_DummyScaleSlider.SetRange(1, 10)

                                            bLine: "RwBool" = None
                                            bPlane: "RwBool" = None
                                            CNtlPLLightObject.GetVisibleUI(bLine, bPlane)
                                            m_BtnVisibleLine.SetCheck(bLine)
                                            m_BtnVisiblePlane.SetCheck(bPlane)

                                            UpdateData(False)

                                            SetRealLightData(True)
                                            SetColorData(255, 255, 255)
                                            SetPositionData(0.0, 0.0, 0.0)
                                            SetRotationData(0.0, 0.0, 0.0)
                                            SetRadiusData(1.0)
                                            SetAngleData(45.0)
                                            if CNtlWorldLTManager.GetInstance():
                                                SetLightMapScaleData(CNtlWorldLTManager.GetInstance().GetLightMapScale())
                                            else:
                                                SetLightMapScaleData(3)

                                            SetDummyScaleData(RwInt32(CNtlPLLightObject.GetDummyScale() * 10.0))

                                            UpdatePropertyData(None)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_POS_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_POS_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_POS_Z).m_hWnd:
            ApplyPosition()
        if pMsg.hwnd == GetDlgItem(IDC_COLOR_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_COLOR_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_COLOR_B).m_hWnd:
            ApplyColor()
        elif pMsg.hwnd == GetDlgItem(IDC_ROT_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROT_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROT_Z).m_hWnd:
            ApplyRotate()
        elif pMsg.hwnd == GetDlgItem(IDC_RADIUS).m_hWnd:
            ApplyRadius()
        elif pMsg.hwnd == GetDlgItem(IDC_ANGLE).m_hWnd:
            ApplyAngle()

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

def EnableDlg(self, uiFlags) -> None:
    UpdateData(True)

    GetDlgItem(IDC_LIGHTOBJECT_PICKER).EnableWindow(uiFlags & PLI_PROP_COLOR)
    GetDlgItem(IDC_COLOR_R).EnableWindow(uiFlags & PLI_PROP_COLOR)
    GetDlgItem(IDC_COLOR_G).EnableWindow(uiFlags & PLI_PROP_COLOR)
    GetDlgItem(IDC_COLOR_B).EnableWindow(uiFlags & PLI_PROP_COLOR)

    GetDlgItem(IDC_POS_X).EnableWindow(uiFlags & PLI_PROP_POS)
    GetDlgItem(IDC_POS_Y).EnableWindow(uiFlags & PLI_PROP_POS)
    GetDlgItem(IDC_POS_Z).EnableWindow(uiFlags & PLI_PROP_POS)

    GetDlgItem(IDC_RADIO_REAL).EnableWindow(uiFlags & PLI_PROP_REAL)
    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        GetDlgItem(IDC_RADIO_DUMMY).EnableWindow(False)
    else:
        GetDlgItem(IDC_RADIO_DUMMY).EnableWindow(uiFlags & PLI_PROP_REAL)

    GetDlgItem(IDC_CHECK_DECAL).EnableWindow(uiFlags & PLI_PROP_USE)
    GetDlgItem(IDC_CHECK_WORLD_LIGHT).EnableWindow(uiFlags & PLI_PROP_USE)

    GetDlgItem(IDC_ROT_X).EnableWindow(uiFlags & PLI_PROP_ROT)
    GetDlgItem(IDC_ROT_Y).EnableWindow(uiFlags & PLI_PROP_ROT)
    GetDlgItem(IDC_ROT_Z).EnableWindow(uiFlags & PLI_PROP_ROT)

    GetDlgItem(IDC_RADIUS).EnableWindow(uiFlags & PLI_PROP_RADIUS)
    GetDlgItem(IDC_RADIUS_SLIDER).EnableWindow(uiFlags & PLI_PROP_RADIUS)

    GetDlgItem(IDC_ANGLE).EnableWindow(uiFlags & PLI_PROP_ANGLE)
    GetDlgItem(IDC_ANGLE_SLIDER).EnableWindow(uiFlags & PLI_PROP_ANGLE)

    GetDlgItem(IDC_SAMPLE).EnableWindow(False)
    GetDlgItem(IDC_SAMPLE_SLIDER).EnableWindow(True)

    UpdateData(False)

def UpdatePropertyData(self, pEntity) -> None:
    if not pEntity or pEntity.GetClassType() != PLENTITY_LIGHT_OBJECT:
        m_pPLLightObjectCur = None

        CNtlPLLightObject.SetToolUI(None)

        SetLightData(-1)

        EnableDlg(None)
        return

    m_pPLLightObjectCur = pEntity
    CNtlPLLightObject.SetToolUI(m_pPLLightObjectCur)

    uiEnableDlg = 0x00000000
    match m_pPLLightObjectCur.GetLightType():
        case rpLIGHTPOINT:
            SetLightData(0)
            uiEnableDlg = (PLI_PROP_COLOR | PLI_PROP_REAL | PLI_PROP_RADIUS)
        break
        case rpLIGHTSPOT:
            SetLightData(1)
            uiEnableDlg = (PLI_PROP_COLOR | PLI_PROP_REAL | PLI_PROP_ROT | PLI_PROP_RADIUS | PLI_PROP_ANGLE)
        break
        case rpLIGHTSPOTSOFT:
            SetLightData(2)
            uiEnableDlg = (PLI_PROP_COLOR | PLI_PROP_REAL | PLI_PROP_ROT | PLI_PROP_RADIUS | PLI_PROP_ANGLE)
        break
        case rpLIGHTDIRECTIONAL:
            SetLightData(3)
            uiEnableDlg = (PLI_PROP_COLOR | PLI_PROP_REAL | PLI_PROP_ROT | PLI_PROP_RADIUS)
        break

    SetRealLightData(m_pPLLightObjectCur.IsRealLight())

    if m_pPLLightObjectCur.IsRealLight():
        uiEnableDlg |= PLI_PROP_USE
    EnableDlg(uiEnableDlg)

    clr: "RwRGBA" = None
    RwRGBAFromRwRGBAReal(clr, m_pPLLightObjectCur.GetColor())
    SetColorData(clr.red, clr.green, clr.blue)

    vTemp: "RwV3d" = None
    vTemp = m_pPLLightObjectCur.GetPosition()
    SetPositionData(vTemp.x, vTemp.y, vTemp.z)

    vTemp = *m_pPLLightObjectCur.GetRotate()
    SetRotationData(vTemp.x, vTemp.y, vTemp.z)

    SetAngleData(m_pPLLightObjectCur.GetAngle())
    SetRadiusData(m_pPLLightObjectCur.GetRadius())

    SetDecalData(m_pPLLightObjectCur.IsEnabledDecal())
    SetWorldLightData(m_pPLLightObjectCur.IsEnabledWorldLight())

def SetDecalData(self, bDecal) -> None:
    UpdateData(True)

    m_BtnDecal.SetCheck(bDecal)

    UpdateData(False)

def SetWorldLightData(self, bWorldLight) -> None:
    UpdateData(True)

    m_BtnWorldLight.SetCheck(bWorldLight)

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

def SetLightData(self, iIdx) -> None:
    UpdateData(True)

    m_LightType.SetCurSel(iIdx)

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

def SetAngleData(self, angle) -> None:
    UpdateData(True)

    m_AngleSlider.SetPos(int(angle))
    m_strAngle.Format("%.2f", angle)

    UpdateData(False)

def SetRotationData(self, x, y, z) -> None:
    UpdateData(True)

    m_strRotX.Format("%.2f", x)
    m_strRotY.Format("%.2f", y)
    m_strRotZ.Format("%.2f", z)

    UpdateData(False)

def SetRealLightData(self, bBool) -> None:
    UpdateData(True)

    pButton = None
    pButton = GetDlgItem(IDC_RADIO_REAL); pButton.SetCheck(bBool)
    pButton = GetDlgItem(IDC_RADIO_DUMMY); pButton.SetCheck(not bBool)

    UpdateData(False)

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    UpdateData(True)

    if pScrollBar.GetSafeHwnd() == m_RadiusSlider.GetSafeHwnd():
        SetRadiusData(RwReal(m_RadiusSlider.GetPos()))
        ApplyRadius()
    elif pScrollBar.GetSafeHwnd() == m_AngleSlider.GetSafeHwnd():
        SetAngleData(RwReal(m_AngleSlider.GetPos()))
        ApplyAngle()
    elif pScrollBar.GetSafeHwnd() == m_DummyScaleSlider.GetSafeHwnd():
        SetDummyScaleData(m_DummyScaleSlider.GetPos())
        ApplyDummyScale()
    elif pScrollBar.GetSafeHwnd() == m_SampleSlider.GetSafeHwnd():
        SetLightMapScaleData(m_SampleSlider.GetPos())
        ApplyLightMapScale()

    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def OnLbnSelchangeListLight(self) -> None:
    if m_pPLLightObjectCur != dGET_BRUSH_ENTITY():
        if GetCreateParam(m_pPLLightObjectCur):
            match m_LightType.GetCurSel():
                case 0:
                    m_sLightObjectCreateParam.rpLightType = rpLIGHTPOINT
                break
                case 1:
                    m_sLightObjectCreateParam.rpLightType = rpLIGHTSPOT
                break
                case 2:
                    m_sLightObjectCreateParam.rpLightType = rpLIGHTSPOTSOFT
                break
                case 3:
                    m_sLightObjectCreateParam.rpLightType = rpLIGHTDIRECTIONAL
                break

            pMgr = dGETMGR()

            vPos = *m_sLightObjectCreateParam.pPos
            CurSectorIdx = pMgr.GetSectorIdx(vPos)
            if CurSectorIdx != -1:
                pMgr.m_pSectors[CurSectorIdx].DeleteEntity(CNtlPLEntity(m_pPLLightObjectCur), 8)

                GetSceneManager().DeleteEntity(m_pPLLightObjectCur)

                m_pPLLightObjectCur = CNtlPLLightObject(GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, None, m_sLightObjectCreateParam))
                DBO_ASSERT(m_pPLLightObjectCur, "Entity create failed.")

                pMgr.m_pSectors[CurSectorIdx].InsertIn2World(m_pPLLightObjectCur, 8)
        UpdatePropertyData(m_pPLLightObjectCur)
    else:
        if dGET_BRUSH_ENTITY():
            GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
            dGET_BRUSH_ENTITY() = None

        match m_LightType.GetCurSel():
            case 0:
                dGET_BRUSH_ENTITY() = CreateLightPoint(True)
            break
            case 1:
                dGET_BRUSH_ENTITY() = CreateLightSpot(True)
            break
            case 2:
                dGET_BRUSH_ENTITY() = CreateLightSoftSpot(True)
            break
            case 3:
                dGET_BRUSH_ENTITY() = CreateLightDirectional(True)
            break
        UpdatePropertyData(dGET_BRUSH_ENTITY())

def ApplyPosition(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        vPos: "RwV3d" = None
        vPos.x = RwReal(.atof(m_strPosX.GetBuffer(0)))
        vPos.y = RwReal(.atof(m_strPosY.GetBuffer(0)))
        vPos.z = RwReal(.atof(m_strPosZ.GetBuffer(0)))

        m_pPLLightObjectCur.SetPosition(vPos)

    UpdatePropertyData(m_pPLLightObjectCur)

def ApplyColor(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        clr: "RwRGBA" = None
        clr.alpha = 255
        clr.red = RwUInt8(.atoi(m_strColorR.GetBuffer(0)))
        clr.green = RwUInt8(.atoi(m_strColorG.GetBuffer(0)))
        clr.blue = RwUInt8(.atoi(m_strColorB.GetBuffer(0)))

        CLAMP(clr.red, 0, 255)
        CLAMP(clr.green, 0, 255)
        CLAMP(clr.blue, 0, 255)

        clrf: "RwRGBAReal" = None
        RwRGBARealFromRwRGBA(clrf, clr)

        m_pPLLightObjectCur.SetColor(clrf)
    UpdatePropertyData(m_pPLLightObjectCur)

def ApplyRotate(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        vRot: "RwV3d" = None
        vRot.x = RwReal(.atof(m_strRotX.GetBuffer(0)))
        vRot.y = RwReal(.atof(m_strRotY.GetBuffer(0)))
        vRot.z = RwReal(.atof(m_strRotZ.GetBuffer(0)))

        m_pPLLightObjectCur.SetRotate(vRot.x, vRot.y, vRot.z)
    UpdatePropertyData(m_pPLLightObjectCur)

def ApplyRadius(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        fRadius = RwReal(.atof(m_strRadius.GetBuffer(0)))

        CLAMP(fRadius, 0.5, dGET_WORLD_PARAM().WorldSectorSize)

        m_pPLLightObjectCur.SetRadius(fRadius)
    UpdatePropertyData(m_pPLLightObjectCur)

def ApplyAngle(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        fAngle = RwReal(.atof(m_strAngle.GetBuffer(0)))

        CLAMP(fAngle, 0.0, 90.0)

        m_pPLLightObjectCur.SetAngle(fAngle)
    UpdatePropertyData(m_pPLLightObjectCur)

def ApplyDecal(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        if m_BtnDecal.GetCheck():
            m_pPLLightObjectCur.CreateDecal()
        else:
            m_pPLLightObjectCur.DeleteDecal()
    UpdatePropertyData(m_pPLLightObjectCur)

def ApplyWorldLight(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        m_pPLLightObjectCur.SetEnableWorldLight(m_BtnWorldLight.GetCheck())

    UpdatePropertyData(m_pPLLightObjectCur)

def CreateLightDirectional(self, bRealLight) -> "CNtlPLEntity":
    sCreateParam: "SPLLightObjectCreateParam" = None
    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

    sCreateParam.rpLightType = rpLIGHTDIRECTIONAL
    sCreateParam.bRealLight = bRealLight
    sCreateParam.pPos = vPos
    sCreateParam.vRotate.x = 0.0
    sCreateParam.vRotate.y = 0.0
    sCreateParam.vRotate.z = 0.0
    sCreateParam.fAngle = 45.0
    sCreateParam.fRadius = 0.5
    sCreateParam.rgbafColor.alpha = 1.0
    sCreateParam.rgbafColor.red = 1.0
    sCreateParam.rgbafColor.green = 1.0
    sCreateParam.rgbafColor.blue = 1.0

    sCreateParam.bDecal = False
    sCreateParam.bWorldLight = False

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def CreateLightPoint(self, bRealLight) -> "CNtlPLEntity":
    sCreateParam: "SPLLightObjectCreateParam" = None
    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

    sCreateParam.rpLightType = rpLIGHTPOINT
    sCreateParam.bRealLight = bRealLight
    sCreateParam.pPos = vPos
    sCreateParam.vRotate.x = 0.0
    sCreateParam.vRotate.y = 0.0
    sCreateParam.vRotate.z = 0.0
    sCreateParam.fAngle = 45.0
    sCreateParam.fRadius = 10.0
    sCreateParam.rgbafColor.alpha = 1.0
    sCreateParam.rgbafColor.red = 1.0
    sCreateParam.rgbafColor.green = 1.0
    sCreateParam.rgbafColor.blue = 1.0

    sCreateParam.bDecal = False
    sCreateParam.bWorldLight = False

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def CreateLightSpot(self, bRealLight) -> "CNtlPLEntity":
    sCreateParam: "SPLLightObjectCreateParam" = None
    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

    sCreateParam.rpLightType = rpLIGHTSPOT
    sCreateParam.bRealLight = bRealLight
    sCreateParam.pPos = vPos
    sCreateParam.vRotate.x = 0.0
    sCreateParam.vRotate.y = 0.0
    sCreateParam.vRotate.z = 0.0
    sCreateParam.fAngle = 45.0
    sCreateParam.fRadius = 10.0
    sCreateParam.rgbafColor.alpha = 1.0
    sCreateParam.rgbafColor.red = 1.0
    sCreateParam.rgbafColor.green = 1.0
    sCreateParam.rgbafColor.blue = 1.0

    sCreateParam.bDecal = False
    sCreateParam.bWorldLight = False

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def CreateLightSoftSpot(self, bRealLight) -> "CNtlPLEntity":
    sCreateParam: "SPLLightObjectCreateParam" = None
    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

    sCreateParam.rpLightType = rpLIGHTSPOTSOFT
    sCreateParam.bRealLight = bRealLight
    sCreateParam.pPos = vPos
    sCreateParam.vRotate.x = 0.0
    sCreateParam.vRotate.y = 0.0
    sCreateParam.vRotate.z = 0.0
    sCreateParam.fAngle = 45.0
    sCreateParam.fRadius = 10.0
    sCreateParam.rgbafColor.alpha = 1.0
    sCreateParam.rgbafColor.red = 1.0
    sCreateParam.rgbafColor.green = 1.0
    sCreateParam.rgbafColor.blue = 1.0

    sCreateParam.bDecal = False
    sCreateParam.bWorldLight = False

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def GetCreateParam(self, pNtlPLEntity) -> "SPLEntityCreateParam":
    vPos: "RwV3d" = None
    if pNtlPLEntity and pNtlPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:

        pPLLightObjectCur = pNtlPLEntity

        vPos = pPLLightObjectCur.GetPosition()
        m_sLightObjectCreateParam.pPos = vPos
        m_sLightObjectCreateParam.rpLightType = pPLLightObjectCur.GetLightType()
        m_sLightObjectCreateParam.bRealLight = pPLLightObjectCur.IsRealLight()
        m_sLightObjectCreateParam.vRotate = *pPLLightObjectCur.GetRotate()
        m_sLightObjectCreateParam.fAngle = pPLLightObjectCur.GetAngle()
        m_sLightObjectCreateParam.fRadius = pPLLightObjectCur.GetRadius()
        m_sLightObjectCreateParam.rgbafColor = pPLLightObjectCur.GetColor()

        m_sLightObjectCreateParam.bDecal = pPLLightObjectCur.IsEnabledDecal()
        m_sLightObjectCreateParam.bWorldLight = pPLLightObjectCur.IsEnabledWorldLight()

        return &m_sLightObjectCreateParam
    return None
def OnBnClickedRadioReal(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        pButton = GetDlgItem(IDC_RADIO_REAL)
        if pButton.GetCheck():
            pMgr = dGETMGR()
            CurSectorIdx = -1

            CurSectorIdx = pMgr.GetSectorIdx(m_pPLLightObjectCur.GetPosition())
            if CurSectorIdx!= -1 and m_pPLLightObjectCur != dGET_BRUSH_ENTITY():
                pMgr.m_pSectors[CurSectorIdx].DeleteEntity(CNtlPLEntity(m_pPLLightObjectCur), 8)

                m_pPLLightObjectCur.SetRealLight(True)

                pMgr.m_pSectors[CurSectorIdx].InsertIn2World(m_pPLLightObjectCur, 8)
        UpdatePropertyData(m_pPLLightObjectCur)

def OnBnClickedRadioDummy(self) -> None:
    if m_pPLLightObjectCur:
        UpdateData(True)

        pButton = GetDlgItem(IDC_RADIO_DUMMY)
        if pButton.GetCheck():
            pMgr = dGETMGR()
            CurSectorIdx = -1

            CurSectorIdx = pMgr.GetSectorIdx(m_pPLLightObjectCur.GetPosition())
            if CurSectorIdx!= -1 and m_pPLLightObjectCur != dGET_BRUSH_ENTITY():
                pMgr.m_pSectors[CurSectorIdx].DeleteEntity(CNtlPLEntity(m_pPLLightObjectCur), 8)

                m_pPLLightObjectCur.SetRealLight(False)

                pMgr.m_pSectors[CurSectorIdx].InsertIn2World(m_pPLLightObjectCur, 8)
        UpdatePropertyData(m_pPLLightObjectCur)

def OnBnClickedCheckDecal(self) -> None:
    ApplyDecal()

def OnBnClickedCheckWorldLight(self) -> None:
    ApplyWorldLight()

def OnBnClickedCheckVisibleLine(self) -> None:
    CNtlPLLightObject.SetVisibleUI(m_BtnVisibleLine.GetCheck(), m_BtnVisiblePlane.GetCheck())

def OnBnClickedCheckVisiblePlane(self) -> None:
    CNtlPLLightObject.SetVisibleUI(m_BtnVisibleLine.GetCheck(), m_BtnVisiblePlane.GetCheck())

def SetLightMapScaleData(self, iSample) -> None:
    UpdateData(True)

    m_SampleSlider.SetPos(iSample)
    m_strSample.Format("%d", iSample)

    UpdateData(False)

def ApplyLightMapScale(self) -> None:
    CNtlWorldLTManager.GetInstance().SetLightMapScale(m_SampleSlider.GetPos())

def SetDummyScaleData(self, iDummyScale) -> None:
    UpdateData(True)

    m_DummyScaleSlider.SetPos(iDummyScale)

    UpdateData(False)

def ApplyDummyScale(self) -> None:
    CNtlPLLightObject.SetDummyScale(RwReal(m_DummyScaleSlider.GetPos()) / 10.0)
