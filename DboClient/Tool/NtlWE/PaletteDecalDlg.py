# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteDecalDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteDecalDlg.cpp` (333 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteDecalDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteDecalDlg import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLWorldDecal import *  # noqa: F403 (it is fine)
from DecalIOHandler import *  # noqa: F403 (it is fine)


# CPaletteDecalDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteDecalDlg::IDD, pParent)
        def m_StrAlphaValue(_T) -> ",":
            def m_StrTexAng(_T) -> ",":
                def m_StrTexScl(_T) -> ",":
                    def m_StrDecalSizeX(_T) -> ",":
                        def m_StrDecalSizeZ(_T) -> ",":
                            def m_StrVisibilityDist(_T) -> ",":
                                def m_UVAniSpeed(_T) -> ",":
                                    def m_UVAniOffset(_T) -> ",":
                                        def m_DecalColorR(_T) -> ",":
                                            def m_DecalColorG(_T) -> ",":
                                                def m_DecalColorB(_T) -> ",":
                                                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_ColourPicker(pDX, IDC_DECAL_COLOR_PICKER, m_clrDiffuser)
    DDX_Control(pDX, IDC_DECAL_LISTBOX, m_DecalTexList)
    DDX_Text(pDX, IDC_ALPHA_VALUE, m_StrAlphaValue)
    DDX_Text(pDX, IDC_TEX_ANG, m_StrTexAng)
    DDX_Text(pDX, IDC_TEX_SCALE, m_StrTexScl)
    DDX_Text(pDX, IDC_DECAL_SIZE_X, m_StrDecalSizeX)
    DDX_Text(pDX, IDC_DECAL_SIZE_Z, m_StrDecalSizeZ)
    DDX_Text(pDX, IDC_VISIBLE_DISTANCE, m_StrVisibilityDist)
    DDX_Control(pDX, IDC_UV_ANI_CHECK, m_UVAniCheck)
    DDX_Text(pDX, IDC_UV_SPEED, m_UVAniSpeed)
    DDX_Text(pDX, IDC_UV_OFFSET, m_UVAniOffset)
    DDX_Control(pDX, IDC_UV_PATTERN, m_UVAniPattern)
    DDX_Control(pDX, IDC_DECAL_COLOR_PICKER, m_DecalColor)
    DDX_Text(pDX, IDC_DECAL_COLOR_R, m_DecalColorR)
    DDX_Text(pDX, IDC_DECAL_COLOR_G, m_DecalColorG)
    DDX_Text(pDX, IDC_DECAL_COLOR_B, m_DecalColorB)
    DDX_Control(pDX, IDC_DECAL_MODE, m_DecalMode)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeDecalListbox):
        def ON_BN_CLICKED(arg0, OnBnClickedApply):
            def END_MESSAGE_MAP():


                # CPaletteDecalDlg 메시지 처리기입니다.
                def SetColor(self, r, g, b) -> None:
                    UpdateData()

                    m_DecalColorR.Format("%d", r)
                    m_DecalColorG.Format("%d", g)
                    m_DecalColorB.Format("%d", b)

                    m_clrDiffuser = RGB(r, g, b)

                    UpdateData(False)

def GetDecalParam(self) -> "sDECAL_PROP_PARAM":
    Refresh()
    return m_DecalPropParam

def InitializeWorldData(self) -> "VOID":
    UpdateData(True)

    # texture list
    m_DecalTexList.ResetContent()

    pMgr = dGETMGR()
    CntTex = 0

    finder: "CFileFind" = None
    bWorking = finder.FindFile(".\\texture\\ntlwe\\Decal\\*.dds")
    while bWorking:
        bWorking = finder.FindNextFile()

        if finder.IsDots() or finder.IsDirectory():
            continue

        m_DecalTexList.InsertString(CntTex += 1, finder.GetFileTitle().GetBuffer(0))

    m_DecalTexList.SetCurSel(0)

    # default values
    m_StrAlphaValue = "255"
    m_StrTexAng = "0"
    m_StrTexScl = "1.00"
    m_StrDecalSizeX = "0"
    m_StrDecalSizeZ = "0"
    m_StrVisibilityDist = "300"
    m_UVAniSpeed = "0"
    m_UVAniOffset = "0"
    m_DecalColorR = "255"
    m_DecalColorG = "255"
    m_DecalColorB = "255"
    m_clrDiffuser = RGB(255, 255, 255)
    m_UVAniPattern.SetCurSel(0)
    m_DecalMode.SetCurSel(0)
    m_UVAniCheck.SetCheck(False)

    UpdateData(False)

    Refresh()

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    return True  # return TRUE unless you set the focus to a controldf
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DECAL
            dGETHDL().DeleteAllPaletteDummies()

            break

    return CDialog.WindowProc(message, wParam, lParam)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_DECAL_COLOR_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_DECAL_COLOR_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_DECAL_COLOR_B).m_hWnd:

            UpdateData(True)

            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

            r = atoi(m_DecalColorR) << 16
            g = atoi(m_DecalColorG) << 8
            b = atoi(m_DecalColorB) << 0

            m_clrDiffuser = RGB(r >> 16, g >> 8, b)
            dGET_WORLD_PARAM().ClrDiffuserPicker = r | g | b

            UpdateData(False)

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

def OnLbnSelchangeDecalListbox(self) -> None:
    strDecalTexName: "CString" = None
    m_DecalTexList.GetText(m_DecalTexList.GetCurSel(), strDecalTexName)

    strcpy_s(m_DecalPropParam._TexName, strDecalTexName.GetBuffer(0))

def Refresh(self, _pEntity) -> "VOID":
    pNtlPLDecal = CNtlPLWorldDecal(_pEntity)

    m_StrAlphaValue.Format("%d", RwInt32(pNtlPLDecal.GetColor().alpha))
    m_StrTexAng.Format("%.2f", pNtlPLDecal.GetRotate())
    m_StrTexScl.Format("%.2f", pNtlPLDecal.GetBaseScale())
    m_StrDecalSizeX.Format("%.2f", pNtlPLDecal.GetSize().x)
    m_StrDecalSizeZ.Format("%.2f", pNtlPLDecal.GetSize().z)
    m_StrVisibilityDist.Format("%.2f", sqrtf(pNtlPLDecal.GetVisibleDist()))
    m_DecalColorR.Format("%d", RwInt32(pNtlPLDecal.GetColor().red))
    m_DecalColorG.Format("%d", RwInt32(pNtlPLDecal.GetColor().green))
    m_DecalColorB.Format("%d", RwInt32(pNtlPLDecal.GetColor().blue))
    m_clrDiffuser = RGB(pNtlPLDecal.GetColor().red, pNtlPLDecal.GetColor().green, pNtlPLDecal.GetColor().blue)

    if (pNtlPLDecal.GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGUVANIM) and pNtlPLDecal.GetUVChunk().fMaxOffset < 0.01:
        m_UVAniCheck.SetCheck(True)
        m_UVAniPattern.SetCurSel(0)
        m_UVAniSpeed.Format("%.2f", pNtlPLDecal.GetUVChunk().fVelocity)
        m_UVAniOffset.Format("%.2f", pNtlPLDecal.GetUVChunk().fMaxOffset)
    elif (pNtlPLDecal.GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGUVANIM) and pNtlPLDecal.GetUVChunk().fMaxOffset > 0.01:
        m_UVAniCheck.SetCheck(True)
        m_UVAniPattern.SetCurSel(1)
        m_UVAniSpeed.Format("%.2f", pNtlPLDecal.GetUVChunk().fVelocity)
        m_UVAniOffset.Format("%.2f", pNtlPLDecal.GetUVChunk().fMaxOffset)
    elif (pNtlPLDecal.GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        m_UVAniCheck.SetCheck(True)
        m_UVAniPattern.SetCurSel(2)

        Ang: "RwReal" = None
        Gap: "RwReal" = None
        pNtlPLDecal.GetRotateActionValue(Ang, Gap)
        m_UVAniSpeed.Format("%.2f", Gap)
        m_UVAniOffset.Format("%.2f", Ang)
    elif (pNtlPLDecal.GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        m_UVAniCheck.SetCheck(True)
        m_UVAniPattern.SetCurSel(3)

        RwReal StartScale, EndScale, TimeGap
        pNtlPLDecal.GetScaleActionValue(StartScale, EndScale, TimeGap)
        m_UVAniSpeed.Format("%.2f", TimeGap)
        m_UVAniOffset.Format("%.2f", EndScale)
    else:
        m_UVAniCheck.SetCheck(False)

    if (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and not (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_WATER):
        m_DecalMode.SetCurSel(0)
    elif not (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_WATER):
        m_DecalMode.SetCurSel(1)
    elif (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_WATER):
        m_DecalMode.SetCurSel(2)
    elif not (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and (pNtlPLDecal.GetEffectFlag() & E_FLAG_DECAL_WATER):
        m_DecalMode.SetCurSel(3)

    m_DecalTexList.SelectString(0, pNtlPLDecal.GetName())

    UpdateData(False)

def Refresh(self) -> "VOID":
    UpdateData(True)

    # fill param. for default
    strDecalTexName: "CString" = None
    m_DecalTexList.GetText(m_DecalTexList.GetCurSel(), strDecalTexName)

    strcpy_s(m_DecalPropParam._TexName, strDecalTexName.GetBuffer(0))
    m_DecalPropParam._RGBA.alpha = RwUInt8(atoi(m_StrAlphaValue.GetBuffer(0)))
    m_DecalPropParam._RGBA.red = RwUInt8(atoi(m_DecalColorR.GetBuffer(0)))
    m_DecalPropParam._RGBA.green = RwUInt8(atoi(m_DecalColorG.GetBuffer(0)))
    m_DecalPropParam._RGBA.blue = RwUInt8(atoi(m_DecalColorB.GetBuffer(0)))
    m_DecalPropParam._TexAngle = RwReal(atof(m_StrTexAng.GetBuffer(0)))
    m_DecalPropParam._TexScale = RwReal(atof(m_StrTexScl.GetBuffer(0)))
    m_DecalPropParam._SizeX = RwReal(atof(m_StrDecalSizeX.GetBuffer(0)))
    m_DecalPropParam._SizeZ = RwReal(atof(m_StrDecalSizeZ.GetBuffer(0)))
    m_DecalPropParam._VisibilityDist = RwReal(atof(m_StrVisibilityDist.GetBuffer(0)))
    m_DecalPropParam._UVAniSpeed = RwReal(atof(m_UVAniSpeed.GetBuffer(0)))
    m_DecalPropParam._UVAniOffset = RwReal(atof(m_UVAniOffset.GetBuffer(0)))
    m_DecalPropParam._UVAniPatternIdx = RwInt32(m_UVAniPattern.GetCurSel())
    m_DecalPropParam._UVAniCheck = RwBool(m_UVAniCheck.GetCheck())
    m_DecalPropParam._DecalMode = RwInt32(m_DecalMode.GetCurSel())

def OnBnClickedApply(self) -> None:
    Refresh()

    ((AfxGetApp())).m_NtlWEApplication.GetInstance().m_pEventHandler.GetDecalIOHandler().ApplyDecalPropParam(m_DecalPropParam)
