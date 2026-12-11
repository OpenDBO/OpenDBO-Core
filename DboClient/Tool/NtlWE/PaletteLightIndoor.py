# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteLightIndoor.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteLightIndoor.cpp` (680 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteLightIndoor.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldLTManager import *  # noqa: F403 (it is fine)

from PaletteLightIndoor import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from UpdateEvent import *  # noqa: F403 (it is fine)

# CPaletteLightIndoor 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteLightIndoor::IDD, pParent)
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
                                                    def m_pPLLightIndoorCur(arg0) -> ",":
                                                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIGHTINDOOR_PICKER, m_clrPicker)
    DDX_ColourPicker(pDX, IDC_LIGHTINDOOR_PICKER, m_clrDiffuser)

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
    DDX_Control(pDX, IDC_CHECK_VISIBLE_LINE, m_BtnVisibleLine)
    DDX_Control(pDX, IDC_CHECK_VISIBLE_PLANE, m_BtnVisiblePlane)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_HSCROLL():
        def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListLight):
            def ON_BN_CLICKED(arg0, OnBnClickedRadioReal):
                def ON_BN_CLICKED(arg0, OnBnClickedRadioDummy):
                    def ON_BN_CLICKED(arg0, OnBnClickedCheckVisibleLine):
                        def ON_BN_CLICKED(arg0, OnBnClickedCheckVisiblePlane):
                            def END_MESSAGE_MAP():


                                # PaletteLightIndoor 메시지 처리기입니다.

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

                                    bLine: "RwBool" = None
                                    bPlane: "RwBool" = None
                                    CNtlPLLightIndoor.GetVisibleUI(bLine, bPlane)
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

    GetDlgItem(IDC_LIGHTINDOOR_PICKER).EnableWindow(uiFlags & PLI_PROP_COLOR)
    GetDlgItem(IDC_COLOR_R).EnableWindow(uiFlags & PLI_PROP_COLOR)
    GetDlgItem(IDC_COLOR_G).EnableWindow(uiFlags & PLI_PROP_COLOR)
    GetDlgItem(IDC_COLOR_B).EnableWindow(uiFlags & PLI_PROP_COLOR)

    GetDlgItem(IDC_POS_X).EnableWindow(uiFlags & PLI_PROP_POS)
    GetDlgItem(IDC_POS_Y).EnableWindow(uiFlags & PLI_PROP_POS)
    GetDlgItem(IDC_POS_Z).EnableWindow(uiFlags & PLI_PROP_POS)

    GetDlgItem(IDC_RADIO_REAL).EnableWindow(uiFlags & PLI_PROP_REAL)
    GetDlgItem(IDC_RADIO_DUMMY).EnableWindow(uiFlags & PLI_PROP_REAL)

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
    if not pEntity or pEntity.GetClassType() != PLENTITY_LIGHT_INDOOR /* or dGET_BRUSH_ENTITY() == pEntity*/:
        m_pPLLightIndoorCur = None

        CNtlPLLightIndoor.SetToolUI(None)

        SetLightData(-1)

        EnableDlg(None)
        return

    m_pPLLightIndoorCur = pEntity
    CNtlPLLightIndoor.SetToolUI(m_pPLLightIndoorCur)

    match m_pPLLightIndoorCur.GetLightType():
        case rpLIGHTPOINT:
            SetLightData(0)
            EnableDlg(PLI_PROP_COLOR | PLI_PROP_REAL | PLI_PROP_RADIUS)
        break
        case rpLIGHTSPOT:
            SetLightData(1)
            EnableDlg(PLI_PROP_COLOR | PLI_PROP_REAL | PLI_PROP_ROT | PLI_PROP_RADIUS | PLI_PROP_ANGLE)
        break
        case rpLIGHTSPOTSOFT:
            SetLightData(2)
            EnableDlg(PLI_PROP_COLOR | PLI_PROP_REAL | PLI_PROP_ROT | PLI_PROP_RADIUS | PLI_PROP_ANGLE)
        break
        case rpLIGHTDIRECTIONAL:
            SetLightData(3)
            EnableDlg(PLI_PROP_COLOR | PLI_PROP_REAL | PLI_PROP_ROT | PLI_PROP_RADIUS)
        break

    SetRealLightData(m_pPLLightIndoorCur.IsRealLight())

    clr: "RwRGBA" = None
    RwRGBAFromRwRGBAReal(clr, m_pPLLightIndoorCur.GetColor())
    SetColorData(clr.red, clr.green, clr.blue)

    vTemp: "RwV3d" = None
    vTemp = m_pPLLightIndoorCur.GetPosition()
    SetPositionData(vTemp.x, vTemp.y, vTemp.z)

    vTemp = *m_pPLLightIndoorCur.GetRotate()
    SetRotationData(vTemp.x, vTemp.y, vTemp.z)

    SetAngleData(m_pPLLightIndoorCur.GetAngle())
    SetRadiusData(m_pPLLightIndoorCur.GetRadius())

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
    elif pScrollBar.GetSafeHwnd() == m_SampleSlider.GetSafeHwnd():
        SetLightMapScaleData(m_SampleSlider.GetPos())
        ApplyLightMapScale()

    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def OnLbnSelchangeListLight(self) -> None:
    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None

    match m_LightType.GetCurSel():
        case 0:
            dGET_BRUSH_ENTITY() = CreateLightPoint(True)
        UpdatePropertyData(dGET_BRUSH_ENTITY())
        break
        case 1:
            dGET_BRUSH_ENTITY() = CreateLightSpot(True)
        UpdatePropertyData(dGET_BRUSH_ENTITY())
        break
        case 2:
            dGET_BRUSH_ENTITY() = CreateLightSoftSpot(True)
        UpdatePropertyData(dGET_BRUSH_ENTITY())
        break
        case 3:
            dGET_BRUSH_ENTITY() = CreateLightDirectional(True)
        UpdatePropertyData(dGET_BRUSH_ENTITY())
        break

def ApplyPosition(self) -> None:
    if m_pPLLightIndoorCur:
        UpdateData(True)

        vPos: "RwV3d" = None
        vPos.x = RwReal(.atof(m_strPosX.GetBuffer(0)))
        vPos.y = RwReal(.atof(m_strPosY.GetBuffer(0)))
        vPos.z = RwReal(.atof(m_strPosZ.GetBuffer(0)))

        m_pPLLightIndoorCur.SetPosition(vPos)

    UpdatePropertyData(m_pPLLightIndoorCur)

def ApplyColor(self) -> None:
    if m_pPLLightIndoorCur:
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

        m_pPLLightIndoorCur.SetColor(clrf)
    UpdatePropertyData(m_pPLLightIndoorCur)

def ApplyRotate(self) -> None:
    if m_pPLLightIndoorCur:
        UpdateData(True)

        vRot: "RwV3d" = None
        vRot.x = RwReal(.atof(m_strRotX.GetBuffer(0)))
        vRot.y = RwReal(.atof(m_strRotY.GetBuffer(0)))
        vRot.z = RwReal(.atof(m_strRotZ.GetBuffer(0)))

        m_pPLLightIndoorCur.SetRotate(vRot.x, vRot.y, vRot.z)
    UpdatePropertyData(m_pPLLightIndoorCur)

def ApplyRadius(self) -> None:
    if m_pPLLightIndoorCur:
        UpdateData(True)

        fRadius = RwReal(.atof(m_strRadius.GetBuffer(0)))

        CLAMP(fRadius, 0.5, dGET_WORLD_PARAM().WorldSectorSize)

        m_pPLLightIndoorCur.SetRadius(fRadius)
    UpdatePropertyData(m_pPLLightIndoorCur)

def ApplyAngle(self) -> None:
    if m_pPLLightIndoorCur:
        UpdateData(True)

        fAngle = RwReal(.atof(m_strAngle.GetBuffer(0)))

        CLAMP(fAngle, 0.0, 90.0)

        m_pPLLightIndoorCur.SetAngle(fAngle)
    UpdatePropertyData(m_pPLLightIndoorCur)

def CreateLightDirectional(self, bRealLight) -> "CNtlPLEntity":
    sCreateParam: "SPLLightIndoorCreateParam" = None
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

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_LIGHT_INDOOR, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def CreateLightPoint(self, bRealLight) -> "CNtlPLEntity":
    sCreateParam: "SPLLightIndoorCreateParam" = None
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

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_LIGHT_INDOOR, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def CreateLightSpot(self, bRealLight) -> "CNtlPLEntity":
    sCreateParam: "SPLLightIndoorCreateParam" = None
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

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_LIGHT_INDOOR, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def CreateLightSoftSpot(self, bRealLight) -> "CNtlPLEntity":
    sCreateParam: "SPLLightIndoorCreateParam" = None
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

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_LIGHT_INDOOR, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def GetCreateParam(self, pNtlPLEntity) -> "SPLEntityCreateParam":
    vPos: "RwV3d" = None
    if pNtlPLEntity and pNtlPLEntity.GetClassType() == PLENTITY_LIGHT_INDOOR:

        pPLLightIndoorCur = pNtlPLEntity

        vPos = pPLLightIndoorCur.GetPosition()
        m_sLightIndoorCreateParam.pPos = vPos
        m_sLightIndoorCreateParam.rpLightType = pPLLightIndoorCur.GetLightType()
        m_sLightIndoorCreateParam.bRealLight = pPLLightIndoorCur.IsRealLight()
        m_sLightIndoorCreateParam.vRotate = *pPLLightIndoorCur.GetRotate()
        m_sLightIndoorCreateParam.fAngle = pPLLightIndoorCur.GetAngle()
        m_sLightIndoorCreateParam.fRadius = pPLLightIndoorCur.GetRadius()
        m_sLightIndoorCreateParam.rgbafColor = pPLLightIndoorCur.GetColor()

        return &m_sLightIndoorCreateParam
    return None
def OnBnClickedRadioReal(self) -> None:
    if m_pPLLightIndoorCur:
        UpdateData(True)

        pButton = GetDlgItem(IDC_RADIO_REAL)
        if pButton.GetCheck():
            m_pPLLightIndoorCur.SetRealLight(True)
        UpdatePropertyData(m_pPLLightIndoorCur)

def OnBnClickedRadioDummy(self) -> None:
    if m_pPLLightIndoorCur:
        UpdateData(True)

        pButton = GetDlgItem(IDC_RADIO_DUMMY)
        if pButton.GetCheck():
            m_pPLLightIndoorCur.SetRealLight(False)
        UpdatePropertyData(m_pPLLightIndoorCur)

def OnBnClickedCheckVisibleLine(self) -> None:
    CNtlPLLightIndoor.SetVisibleUI(m_BtnVisibleLine.GetCheck(), m_BtnVisiblePlane.GetCheck())

def OnBnClickedCheckVisiblePlane(self) -> None:
    CNtlPLLightIndoor.SetVisibleUI(m_BtnVisibleLine.GetCheck(), m_BtnVisiblePlane.GetCheck())

def SetLightMapScaleData(self, iSample) -> None:
    UpdateData(True)

    m_SampleSlider.SetPos(iSample)
    m_strSample.Format("%d", iSample)

    UpdateData(False)

def ApplyLightMapScale(self) -> None:
    CNtlWorldLTManager.GetInstance().SetLightMapScale(m_SampleSlider.GetPos())
