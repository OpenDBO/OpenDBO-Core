# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteGameProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteGameProperty.cpp` (574 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteGameProperty.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from PaletteGameProperty import *  # noqa: F403 (it is fine)

from NtlWorldPropUtil import *  # noqa: F403 (it is fine)

# CPaletteGameProperty 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteGameProperty::IDD, pParent)
        ,m_pPLGamePropertyCur(None)
def m_strPosX(_T) -> ",":
    def m_strPosY(_T) -> ",":
        def m_strPosZ(_T) -> ",":
            def m_strRadius(_T) -> ",":
                def m_strSizeX(_T) -> ",":
                    def m_strSizeY(_T) -> ",":
                        def m_strSizeZ(_T) -> ",":
                            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIST_SHAPE, m_listShapeType)
    DDX_Control(pDX, IDC_RADIUS_SLIDER, m_RadiusSlider)
    DDX_Text(pDX, IDC_POS_X, m_strPosX)
    DDX_Text(pDX, IDC_POS_Y, m_strPosY)
    DDX_Text(pDX, IDC_POS_Z, m_strPosZ)
    DDX_Text(pDX, IDC_RADIUS, m_strRadius)
    DDX_Text(pDX, IDC_SIZE_X, m_strSizeX)
    DDX_Text(pDX, IDC_SIZE_Y, m_strSizeY)
    DDX_Text(pDX, IDC_SIZE_Z, m_strSizeZ)
    DDX_Control(pDX, IDC_CHECK_PROP1, m_btnCheckProp1)
    DDX_Control(pDX, IDC_CHECK_PROP2, m_btnCheckProp2)
    DDX_Control(pDX, IDC_CHECK_PROP3, m_btnCheckProp3)
    DDX_Control(pDX, IDC_CHECK_PROP4, m_btnCheckProp4)
    DDX_Control(pDX, IDC_CHECK_PROP5, m_btnCheckProp5)
    DDX_Control(pDX, IDC_CHECK_PROP6, m_btnCheckProp6)
    DDX_Control(pDX, IDC_CHECK_PROP7, m_btnCheckProp7)
    DDX_Control(pDX, IDC_CHECK_PROP8, m_btnCheckProp8)
    DDX_Control(pDX, IDC_CHECK_PROP9, m_btnCheckProp9)
    DDX_Control(pDX, IDC_CHECK_PROP10, m_btnCheckProp10)
    DDX_Control(pDX, IDC_CHECK_PROP11, m_btnCheckProp11)
    DDX_Control(pDX, IDC_CHECK_PROP12, m_btnCheckProp12)
    DDX_Control(pDX, IDC_CHECK_PROP13, m_btnCheckProp13)
    DDX_Control(pDX, IDC_CHECK_PROP14, m_btnCheckProp14)
    DDX_Control(pDX, IDC_CHECK_PROP15, m_btnCheckProp15)
    DDX_Control(pDX, IDC_CHECK_PROP16, m_btnCheckProp16)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_HSCROLL():
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_BN_CLICKED(arg0, OnBnClickedOk):
                def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListShape):
                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp1):
                        def ON_BN_CLICKED(arg0, OnBnClickedCheckProp2):
                            def ON_BN_CLICKED(arg0, OnBnClickedCheckProp3):
                                def ON_BN_CLICKED(arg0, OnBnClickedCheckProp4):
                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp5):
                                        def ON_BN_CLICKED(arg0, OnBnClickedCheckProp6):
                                            def ON_BN_CLICKED(arg0, OnBnClickedCheckProp7):
                                                def ON_BN_CLICKED(arg0, OnBnClickedCheckProp8):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp9):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedCheckProp10):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedCheckProp11):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedCheckProp12):
                                                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp13):
                                                                        def ON_BN_CLICKED(arg0, OnBnClickedCheckProp14):
                                                                            def ON_BN_CLICKED(arg0, OnBnClickedCheckProp15):
                                                                                def ON_BN_CLICKED(arg0, OnBnClickedCheckProp16):
                                                                                    def END_MESSAGE_MAP():


                                                                                        # CPaletteGameProperty 메시지 처리기입니다.

                                                                                        def InitializeWorldData(self) -> "VOID":
                                                                                            UpdateData(True)

                                                                                            m_listShapeType.ResetContent()
                                                                                            m_listShapeType.InsertString(0, "CIRCLE")
                                                                                            m_listShapeType.InsertString(1, "PLANE")

                                                                                            m_RadiusSlider.SetRange(0, dGET_WORLD_PARAM().WorldBlockSize / 2)

                                                                                            pWorldPropToolData = &CNtlWEApplication.GetInstance().m_WorldPropToolData

                                                                                            m_btnCheckProp1.SetWindowText(pWorldPropToolData.GetPropName(0))
                                                                                            m_btnCheckProp2.SetWindowText(pWorldPropToolData.GetPropName(1))
                                                                                            m_btnCheckProp3.SetWindowText(pWorldPropToolData.GetPropName(2))
                                                                                            m_btnCheckProp4.SetWindowText(pWorldPropToolData.GetPropName(3))
                                                                                            m_btnCheckProp5.SetWindowText(pWorldPropToolData.GetPropName(4))
                                                                                            m_btnCheckProp6.SetWindowText(pWorldPropToolData.GetPropName(5))
                                                                                            m_btnCheckProp7.SetWindowText(pWorldPropToolData.GetPropName(6))
                                                                                            m_btnCheckProp8.SetWindowText(pWorldPropToolData.GetPropName(7))
                                                                                            m_btnCheckProp9.SetWindowText(pWorldPropToolData.GetPropName(8))
                                                                                            m_btnCheckProp10.SetWindowText(pWorldPropToolData.GetPropName(9))
                                                                                            m_btnCheckProp11.SetWindowText(pWorldPropToolData.GetPropName(10))
                                                                                            m_btnCheckProp12.SetWindowText(pWorldPropToolData.GetPropName(11))
                                                                                            m_btnCheckProp13.SetWindowText(pWorldPropToolData.GetPropName(12))
                                                                                            m_btnCheckProp14.SetWindowText(pWorldPropToolData.GetPropName(13))
                                                                                            m_btnCheckProp15.SetWindowText(pWorldPropToolData.GetPropName(14))
                                                                                            m_btnCheckProp16.SetWindowText(pWorldPropToolData.GetPropName(15))

                                                                                            UpdatePropertyData(None)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if GetDlgItem(IDC_SIZE_X).GetSafeHwnd() == pMsg.hwnd or GetDlgItem(IDC_SIZE_Z).GetSafeHwnd() == pMsg.hwnd:
            ApplySize()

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

def UpdatePropertyData(self, pPLEntity) -> None:
    if not pPLEntity or pPLEntity.GetClassType() != PLENTITY_GAME_PROPERTY:
        m_pPLGamePropertyCur = None

        EnableDialog(None)

        SetShapeType(-1)
        return

    m_pPLGamePropertyCur = pPLEntity
    SetShapeType(m_pPLGamePropertyCur.GetShapeType())
    SetPositionData(m_pPLGamePropertyCur.GetPosition().x, m_pPLGamePropertyCur.GetPosition().y, m_pPLGamePropertyCur.GetPosition().z)
    SetPropertyData(m_pPLGamePropertyCur.GetGameProperty())
    match m_pPLGamePropertyCur.GetShapeType():
        case ENTL_PL_GAME_PROPERTY_SHAPE_CIRCLE:
            SetRadiusData(m_pPLGamePropertyCur.GetSize().x)
        EnableDialog(EDIRLOG_ENABLE_FLAG_POS | EDIRLOG_ENABLE_FLAG_RADIUS | EDIRLOG_ENABLE_FLAG_PROPERTY)
        break
        case ENTL_PL_GAME_PROPERTY_SHAPE_PLANE:
            SetSizeData(m_pPLGamePropertyCur.GetSize().x, 0.0, m_pPLGamePropertyCur.GetSize().z)
        EnableDialog(EDIRLOG_ENABLE_FLAG_POS | EDIRLOG_ENABLE_FLAG_SIZE | EDIRLOG_ENABLE_FLAG_PROPERTY)
        break

def EnableDialog(self, uiFlag) -> None:
    UpdateData(True)

    GetDlgItem(IDC_POS_X).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_POS)
    GetDlgItem(IDC_POS_Y).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_POS)
    GetDlgItem(IDC_POS_Z).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_POS)

    GetDlgItem(IDC_RADIUS).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_RADIUS)
    GetDlgItem(IDC_RADIUS_SLIDER).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_RADIUS)

    GetDlgItem(IDC_SIZE_X).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_SIZE)
    GetDlgItem(IDC_SIZE_Y).EnableWindow(False)
    GetDlgItem(IDC_SIZE_Z).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_SIZE)

    GetDlgItem(IDC_CHECK_PROP1).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP2).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP3).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP4).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP5).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP6).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP7).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP8).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP9).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP10).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP11).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP12).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP13).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP14).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP15).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)
    GetDlgItem(IDC_CHECK_PROP16).EnableWindow(uiFlag & EDIRLOG_ENABLE_FLAG_PROPERTY)

    UpdateData(False)
def OnBnClickedCancel(self) -> None:
    OnCancel()

def OnBnClickedOk(self) -> None:
    pass  # TODO(snake): port the rest of this
    #OnOK();

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    UpdateData(True)

    SetRadiusData(RwReal(m_RadiusSlider.GetPos()))
    ApplyRadius()

    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def OnLbnSelchangeListShape(self) -> None:
    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None
    match m_listShapeType.GetCurSel():
        case 0:
            dGET_BRUSH_ENTITY() = CreateGamePropertyCircle()
        UpdatePropertyData(dGET_BRUSH_ENTITY())
        break
        case 1:
            dGET_BRUSH_ENTITY() = CreateGamePropertyPlane()
        UpdatePropertyData(dGET_BRUSH_ENTITY())
        break

def CreateGamePropertyCircle(self) -> "CNtlPLEntity":
    sCreateParam: "SPLGamePropertyCreateParam" = None
    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

    sCreateParam.eShapeType = ENTL_PL_GAME_PROPERTY_SHAPE_CIRCLE
    sCreateParam.pPos = vPos
    sCreateParam.vSize.x = 10.0
    sCreateParam.vSize.y = 10.0
    sCreateParam.vSize.z = 10.0
    sCreateParam.uiProperty = 0x00000000

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_GAME_PROPERTY, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def CreateGamePropertyPlane(self) -> "CNtlPLEntity":
    sCreateParam: "SPLGamePropertyCreateParam" = None
    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

    sCreateParam.eShapeType = ENTL_PL_GAME_PROPERTY_SHAPE_PLANE
    sCreateParam.pPos = vPos
    sCreateParam.vSize.x = 10.0
    sCreateParam.vSize.y = 10.0
    sCreateParam.vSize.z = 10.0
    sCreateParam.uiProperty = 0x00000000

    pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_GAME_PROPERTY, None, sCreateParam)
    DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

    return pNtlPLEntity

def SetShapeType(self, uiShapeType) -> None:
    UpdateData(True)

    match uiShapeType:
        case ENTL_PL_GAME_PROPERTY_SHAPE_CIRCLE:
            m_listShapeType.SetCurSel(0)
            break
        case ENTL_PL_GAME_PROPERTY_SHAPE_PLANE:
            m_listShapeType.SetCurSel(1)
            break
        case _:
            m_listShapeType.SetCurSel(-1)
            break

    UpdateData(False)

def SetPropertyData(self, uiProperty) -> None:
    UpdateData(True)

    m_btnCheckProp1.SetCheck(uiProperty & 0x00000001)
    m_btnCheckProp2.SetCheck(uiProperty & 0x00000002)
    m_btnCheckProp3.SetCheck(uiProperty & 0x00000004)
    m_btnCheckProp4.SetCheck(uiProperty & 0x00000008)
    m_btnCheckProp5.SetCheck(uiProperty & 0x00000010)
    m_btnCheckProp6.SetCheck(uiProperty & 0x00000020)
    m_btnCheckProp7.SetCheck(uiProperty & 0x00000040)
    m_btnCheckProp8.SetCheck(uiProperty & 0x00000080)
    m_btnCheckProp9.SetCheck(uiProperty & 0x00000100)
    m_btnCheckProp10.SetCheck(uiProperty & 0x00000200)
    m_btnCheckProp11.SetCheck(uiProperty & 0x00000400)
    m_btnCheckProp12.SetCheck(uiProperty & 0x00000800)
    m_btnCheckProp13.SetCheck(uiProperty & 0x00001000)
    m_btnCheckProp14.SetCheck(uiProperty & 0x00002000)
    m_btnCheckProp15.SetCheck(uiProperty & 0x00004000)
    m_btnCheckProp16.SetCheck(uiProperty & 0x00008000)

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


def SetSizeData(self, x, y, z) -> None:
    UpdateData(True)

    m_strSizeX.Format("%.2f", x)
    m_strSizeY.Format("%.2f", y)
    m_strSizeZ.Format("%.2f", z)

    UpdateData(False)

def ApplyPosition(self) -> None:
    if m_pPLGamePropertyCur:
        UpdateData(True)

        vPos: "RwV3d" = None
        vPos.x = RwReal(.atof(m_strPosX.GetBuffer(0)))
        vPos.y = RwReal(.atof(m_strPosY.GetBuffer(0)))
        vPos.z = RwReal(.atof(m_strPosZ.GetBuffer(0)))

        m_pPLGamePropertyCur.SetPosition(vPos)
    UpdatePropertyData(m_pPLGamePropertyCur)

def ApplyRadius(self) -> None:
    if m_pPLGamePropertyCur:
        UpdateData(True)

        fRadius = RwReal(.atof(m_strRadius.GetBuffer(0)))

        CLAMP(fRadius, 0.1, dGET_WORLD_PARAM().WorldBlockSize / 2)

        vSize: "RwV3d" = None
        vSize.x = fRadius
        vSize.y = 0.0
        vSize.z = fRadius

        m_pPLGamePropertyCur.SetSize(vSize)
    UpdatePropertyData(m_pPLGamePropertyCur)

def ApplySize(self) -> None:
    if m_pPLGamePropertyCur:
        UpdateData(True)

        vSize: "RwV3d" = None
        vSize.x = RwReal(.atof(m_strSizeX.GetBuffer(0)))
        vSize.y = 0.0  #static_cast<RwReal>(::atof(m_strSizeY.GetBuffer(0)));
        vSize.z = RwReal(.atof(m_strSizeZ.GetBuffer(0)))

        CLAMP(vSize.x, 0.5, dGET_WORLD_PARAM().WorldBlockSize / 2)
        #CLAMP(vSize.y, 1.0f, dGET_WORLD_PARAM()->WorldBlockSize / 2);
        CLAMP(vSize.z, 0.5, dGET_WORLD_PARAM().WorldBlockSize / 2)

        m_pPLGamePropertyCur.SetSize(vSize)
    UpdatePropertyData(m_pPLGamePropertyCur)


def ApplyProperty(self) -> None:
    if m_pPLGamePropertyCur:
        UpdateData(True)

        uiProperty = 0x00000000
        uiProperty |= (m_btnCheckProp1.GetCheck() ? 0x00000001 : 0x00000000)
        uiProperty |= (m_btnCheckProp2.GetCheck() ? 0x00000002 : 0x00000000)
        uiProperty |= (m_btnCheckProp3.GetCheck() ? 0x00000004 : 0x00000000)
        uiProperty |= (m_btnCheckProp4.GetCheck() ? 0x00000008 : 0x00000000)
        uiProperty |= (m_btnCheckProp5.GetCheck() ? 0x00000010 : 0x00000000)
        uiProperty |= (m_btnCheckProp6.GetCheck() ? 0x00000020 : 0x00000000)
        uiProperty |= (m_btnCheckProp7.GetCheck() ? 0x00000040 : 0x00000000)
        uiProperty |= (m_btnCheckProp8.GetCheck() ? 0x00000080 : 0x00000000)
        uiProperty |= (m_btnCheckProp9.GetCheck() ? 0x00000100 : 0x00000000)
        uiProperty |= (m_btnCheckProp10.GetCheck() ? 0x00000200 : 0x00000000)
        uiProperty |= (m_btnCheckProp11.GetCheck() ? 0x00000400 : 0x00000000)
        uiProperty |= (m_btnCheckProp12.GetCheck() ? 0x00000800 : 0x00000000)
        uiProperty |= (m_btnCheckProp13.GetCheck() ? 0x00001000 : 0x00000000)
        uiProperty |= (m_btnCheckProp14.GetCheck() ? 0x00002000 : 0x00000000)
        uiProperty |= (m_btnCheckProp15.GetCheck() ? 0x00004000 : 0x00000000)
        uiProperty |= (m_btnCheckProp16.GetCheck() ? 0x00008000 : 0x00000000)

        m_pPLGamePropertyCur.SetGameProperty(uiProperty)
    UpdatePropertyData(m_pPLGamePropertyCur)

def GetCreateParam(self) -> "SPLEntityCreateParam":
    if m_pPLGamePropertyCur:
        m_sCreateParam.eShapeType = m_pPLGamePropertyCur.GetShapeType()
        m_sCreateParam.pPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
        m_sCreateParam.vSize = m_pPLGamePropertyCur.GetSize()
        m_sCreateParam.uiProperty = m_pPLGamePropertyCur.GetGameProperty()

        return &m_sCreateParam
    return None
def OnBnClickedCheckProp1(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp2(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp3(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp4(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp5(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp6(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp7(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp8(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp9(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp10(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp11(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp12(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp13(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp14(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp15(self) -> None:
    ApplyProperty()

def OnBnClickedCheckProp16(self) -> None:
    ApplyProperty()
