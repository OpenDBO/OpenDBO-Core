# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteHeatHazeDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteHeatHazeDlg.cpp` (360 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteHeatHazeDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteHeatHazeDlg import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLHeatHaze import *  # noqa: F403 (it is fine)

# CPaletteHeatHazeDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteHeatHazeDlg::IDD, pParent)
        def m_StringPosX(_T) -> ",":
            def m_StringPosY(_T) -> ",":
                def m_StringPosZ(_T) -> ",":
                    def m_StringRotY(_T) -> ",":
                        def m_StringSclX(_T) -> ",":
                            def m_StringSclY(_T) -> ",":
                                def m_StringTapS(_T) -> ",":
                                    def m_StringTapR(_T) -> ",":
                                        def m_StringTapT(_T) -> ",":
                                            def m_StringMps(_T) -> ",":
                                                def m_StringExtent(_T) -> ",":
                                                    def m_StringScale(_T) -> ",":
                                                        def m_StringExtentRand(_T) -> ",":
                                                            def m_StringDist(_T) -> ",":
                                                                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_POS_X, m_StringPosX)
    DDX_Text(pDX, IDC_POS_Y, m_StringPosY)
    DDX_Text(pDX, IDC_POS_Z, m_StringPosZ)
    DDX_Text(pDX, IDC_ROT_Y, m_StringRotY)
    DDX_Text(pDX, IDC_SCALE_X, m_StringSclX)
    DDX_Text(pDX, IDC_SCALE_Y, m_StringSclY)
    DDX_Text(pDX, IDC_TAP_S, m_StringTapS)
    DDX_Text(pDX, IDC_TAP_R, m_StringTapR)
    DDX_Text(pDX, IDC_TAP_T, m_StringTapT)
    DDX_Control(pDX, IDC_SLIDER_MPS, m_SliderMps)
    DDX_Control(pDX, IDC_SLIDER_EXTENT, m_SliderExtent)
    DDX_Control(pDX, IDC_SLIDER_SCALE, m_SliderScale)
    DDX_Control(pDX, IDC_SLIDER_EXTENT_RAND, m_SliderExtentRand)
    DDX_Text(pDX, IDC_EDIT_MPS, m_StringMps)
    DDX_Text(pDX, IDC_EDIT_EXTENT, m_StringExtent)
    DDX_Text(pDX, IDC_EDIT_SCALE, m_StringScale)
    DDX_Text(pDX, IDC_EDIT_EXTENT_RAND, m_StringExtentRand)
    DDX_Text(pDX, IDC_EDIT_DIST, m_StringDist)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedCreate):
        def ON_WM_HSCROLL():
            def END_MESSAGE_MAP():


                # CPaletteHeatHazeDlg 메시지 처리기입니다.

                def WindowProc(self, message, wParam, lParam) -> "LRESULT":
                    match message:
                        case WM_CLOSE:
                            dGET_CUR_PALETTE() = ePM_HEATHAZE
                            dGETHDL().DeleteAllPaletteDummies()
                            break

                    return CDialog.WindowProc(message, wParam, lParam)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    pHeatHaze = dGETHDL().m_pSelectedHeatHaze
    if pHeatHaze:
        if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
            if pMsg.hwnd == GetDlgItem(IDC_EDIT_DIST).m_hWnd:
                UpdateData(True)

                pHeatHaze.SetDistance(RwReal(.atof(m_StringDist.GetBuffer(0))))

                UpdateData(False)
            elif pMsg.hwnd == GetDlgItem(IDC_SCALE_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SCALE_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SCALE_Z).m_hWnd:
                UpdateData(True)

                pHeatHaze.m_HeatHazeObjectSwap.vScale.x = RwReal(.atof(m_StringSclX.GetBuffer(0)))
                pHeatHaze.m_HeatHazeObjectSwap.vScale.y = RwReal(.atof(m_StringSclY.GetBuffer(0)))

                UpdateData(False)
                pHeatHaze.CalcHeatHazeData()
            elif pMsg.hwnd == GetDlgItem(IDC_ROT_X).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROT_Y).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ROT_Z).m_hWnd:
                UpdateData(True)

                pHeatHaze.m_HeatHazeObjectSwap.vRotate.y = RwReal(.atof(m_StringRotY.GetBuffer(0)))

                UpdateData(False)
                pHeatHaze.CalcHeatHazeData()
            elif pMsg.hwnd == GetDlgItem(IDC_TAP_S).m_hWnd:
                UpdateData(True)

                dGETHDL().m_ScalingValue = RwReal(atof(m_StringTapS.GetBuffer(0)))

                pHeatHaze.m_HeatHazeObjectSwap.vScale.x = dGETHDL().m_ScalingValue
                pHeatHaze.m_HeatHazeObjectSwap.vScale.y = dGETHDL().m_ScalingValue
                pHeatHaze.m_HeatHazeObjectSwap.vScale.z = dGETHDL().m_ScalingValue

                pHeatHaze.CalcHeatHazeData()
                UpdatePropertyData(pHeatHaze)
            elif pMsg.hwnd == GetDlgItem(IDC_TAP_R).m_hWnd:
                UpdateData(True)

                dGETHDL().m_RotationTabValue = RwReal(atof(m_StringTapR.GetBuffer(0)))
            elif pMsg.hwnd == GetDlgItem(IDC_TAP_T).m_hWnd:
                UpdateData(True)

                dGETHDL().m_fObjMovementSensitivity = RwReal(atof(m_StringTapT.GetBuffer(0)))
            elif pMsg.hwnd == GetDlgItem(IDC_EDIT_MPS).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_EXTENT).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_SCALE).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_EXTENT_RAND).m_hWnd:
                UpdateData(True)

                pHeatHaze.HeatHazeData()._MetersPerSec= RwReal(.atof(m_StringMps.GetBuffer(0)))
                pHeatHaze.HeatHazeData()._Scale = RwReal(.atof(m_StringScale.GetBuffer(0)))
                pHeatHaze.HeatHazeData()._Extent = RwReal(.atof(m_StringExtent.GetBuffer(0)))
                pHeatHaze.HeatHazeData()._Extent_Rand = RwReal(.atof(m_StringExtentRand.GetBuffer(0)))

                UpdateData(False)
                UpdatePropertyData(pHeatHaze)

    # windows messages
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

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_SliderMps.SetRange(0, 10000)
    m_SliderExtent.SetRange(0, 10000)
    m_SliderExtentRand.SetRange(0, 10000)
    m_SliderScale.SetRange(0, 10000)

    return True

def InitializeWorldData(self) -> None:
    UpdateData(True)

    m_StringTapT.Format("%.2f", dGETHDL().m_fObjMovementSensitivity)
    m_StringTapR.Format("%.2f", dGETHDL().m_RotationTabValue)
    m_StringTapS.Format("%.2f", dGETHDL().m_ScalingValue)

    UpdatePropertyData(None)

    UpdateData(False)
def OnBnClickedCreate(self) -> None:
    if dGETHDL().m_pSelectedHeatHaze:
        dGETHDL().m_pSelectedHeatHaze.SetToolUI(False)
        dGETHDL().m_pSelectedHeatHaze = None

    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None

    vPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

    CreateParam: "SPLEntityCreateParam" = None
    CreateParam.pPos = vPos

    dGET_BRUSH_ENTITY() = GetSceneManager().CreateEntity(PLENTITY_HEATHAZE, None, CreateParam)
    DBO_ASSERT(dGET_BRUSH_ENTITY(), "Entity create failed.")

    pPLHeatHazeObject = CNtlPLHeatHazeObject(dGET_BRUSH_ENTITY())
    pPLHeatHazeObject.CalcHeatHazeData()
    UpdatePropertyData(None)

def UpdatePropertyData(self, pEntity, bScrollUpdate, bEditUpdate) -> None:
    if not pEntity or (pEntity and pEntity.GetClassType() != PLENTITY_HEATHAZE):
        #GetDlgItem(IDC_POS_X)->EnableWindow(FALSE);
        #GetDlgItem(IDC_POS_Y)->EnableWindow(FALSE);
        #GetDlgItem(IDC_POS_Z)->EnableWindow(FALSE);
        GetDlgItem(IDC_ROT_Y).EnableWindow(False)
        GetDlgItem(IDC_SCALE_X).EnableWindow(False)
        GetDlgItem(IDC_SCALE_Y).EnableWindow(False)
        #GetDlgItem(IDC_TAP_S)->EnableWindow(FALSE);
        #GetDlgItem(IDC_TAP_R)->EnableWindow(FALSE);
        #GetDlgItem(IDC_TAP_T)->EnableWindow(FALSE);
        GetDlgItem(IDC_SLIDER_MPS).EnableWindow(False)
        GetDlgItem(IDC_SLIDER_EXTENT).EnableWindow(False)
        GetDlgItem(IDC_SLIDER_SCALE).EnableWindow(False)
        GetDlgItem(IDC_SLIDER_EXTENT_RAND).EnableWindow(False)
        GetDlgItem(IDC_EDIT_MPS).EnableWindow(False)
        GetDlgItem(IDC_EDIT_SCALE).EnableWindow(False)
        GetDlgItem(IDC_EDIT_EXTENT).EnableWindow(False)
        GetDlgItem(IDC_EDIT_EXTENT_RAND).EnableWindow(False)

        GetDlgItem(IDC_EDIT_DIST).EnableWindow(False)
        return
    else:
        #GetDlgItem(IDC_POS_X)->EnableWindow(TRUE);
        #GetDlgItem(IDC_POS_Y)->EnableWindow(TRUE);
        #GetDlgItem(IDC_POS_Z)->EnableWindow(TRUE);
        GetDlgItem(IDC_ROT_Y).EnableWindow(True)
        GetDlgItem(IDC_SCALE_X).EnableWindow(True)
        GetDlgItem(IDC_SCALE_Y).EnableWindow(True)
        #GetDlgItem(IDC_TAP_S)->EnableWindow(FALSE);
        #GetDlgItem(IDC_TAP_R)->EnableWindow(FALSE);
        #GetDlgItem(IDC_TAP_T)->EnableWindow(FALSE);
        GetDlgItem(IDC_SLIDER_MPS).EnableWindow(True)
        GetDlgItem(IDC_SLIDER_EXTENT).EnableWindow(True)
        GetDlgItem(IDC_SLIDER_SCALE).EnableWindow(True)
        GetDlgItem(IDC_SLIDER_EXTENT_RAND).EnableWindow(True)
        GetDlgItem(IDC_EDIT_MPS).EnableWindow(True)
        GetDlgItem(IDC_EDIT_SCALE).EnableWindow(True)
        GetDlgItem(IDC_EDIT_EXTENT).EnableWindow(True)
        GetDlgItem(IDC_EDIT_EXTENT_RAND).EnableWindow(True)

        GetDlgItem(IDC_EDIT_DIST).EnableWindow(True)
    UpdateData(True)

    pHeatHaze = CNtlPLHeatHazeObject(pEntity)

    m_StringPosX.Format("%.2f", pHeatHaze.m_HeatHazeObjectSwap.vTrans.x)
    m_StringPosY.Format("%.2f", pHeatHaze.m_HeatHazeObjectSwap.vTrans.y)
    m_StringPosZ.Format("%.2f", pHeatHaze.m_HeatHazeObjectSwap.vTrans.y)

    m_StringRotY.Format("%.2f", pHeatHaze.m_HeatHazeObjectSwap.vRotate.y)

    m_StringSclX.Format("%.2f", pHeatHaze.m_HeatHazeObjectSwap.vScale.x)
    m_StringSclY.Format("%.2f", pHeatHaze.m_HeatHazeObjectSwap.vScale.y)

    m_StringDist.Format("%.2f", pHeatHaze.GetDistance())

    pHeatHazeData = pHeatHaze.HeatHazeData()

    if bScrollUpdate:
        m_SliderMps.SetPos(RwInt32(pHeatHazeData._MetersPerSec * 10000.0))
        m_SliderExtent.SetPos(RwInt32(pHeatHazeData._Extent * 10000.0))
        m_SliderExtentRand.SetPos(RwInt32(pHeatHazeData._Extent_Rand * 10000.0))
        m_SliderScale.SetPos(RwInt32(pHeatHazeData._Scale * 10000.0))

    if bEditUpdate:
        m_StringMps.Format("%f", pHeatHazeData._MetersPerSec)
        m_StringExtent.Format("%f", pHeatHazeData._Extent)
        m_StringExtentRand.Format("%f", pHeatHazeData._Extent_Rand)
        m_StringScale.Format("%f", pHeatHazeData._Scale)

    if pHeatHazeData._MetersPerSec > 0.0 and pHeatHazeData._Scale > 0.0 and (pHeatHazeData._Extent + pHeatHazeData._Extent_Rand) > 0.0:
        pHeatHazeData._HeatHazeExistence = True
    else:
        pHeatHazeData._HeatHazeExistence = False

    UpdateData(False)

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    pHeatHazeData = dGETHDL().m_pSelectedHeatHaze.HeatHazeData()
    if pScrollBar.GetSafeHwnd() == m_SliderMps.GetSafeHwnd():
        pHeatHazeData._MetersPerSec = RwReal(m_SliderMps.GetPos()) * 0.0001
    if pScrollBar.GetSafeHwnd() == m_SliderExtent.GetSafeHwnd():
        pHeatHazeData._Extent = RwReal(m_SliderExtent.GetPos()) * 0.0001
    if pScrollBar.GetSafeHwnd() == m_SliderExtentRand.GetSafeHwnd():
        pHeatHazeData._Extent_Rand = RwReal(m_SliderExtentRand.GetPos()) * 0.0001
    if pScrollBar.GetSafeHwnd() == m_SliderScale.GetSafeHwnd():
        pHeatHazeData._Scale = RwReal(m_SliderScale.GetPos()) * 0.0001

    UpdatePropertyData(dGETHDL().m_pSelectedHeatHaze, False)
    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)
