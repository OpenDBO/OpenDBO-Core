# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteShadow.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteShadow.cpp` (376 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteShadow.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteShadow import *  # noqa: F403 (it is fine)
from NtlWorldShadowManager import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)


# CPaletteShadow dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteShadow::IDD, pParent)
        def m_PSColorR(_T) -> ",":
            def m_PSColorG(_T) -> ",":
                def m_PSColorB(_T) -> ",":
                    def m_StrPSOpa(_T) -> ",":
                        def m_strDoodadPropInfo(_T) -> ",":
                            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_ANTIALIAS, m_AntiAlias)
    DDX_Control(pDX, IDC_FADE, m_Fade)
    DDX_Control(pDX, IDC_DIRECTION, m_Direction)
    DDX_Control(pDX, IDC_BLUR_PASS, m_BlurPass)
    DDX_Control(pDX, IDC_MAPSIZE, m_MapSize)
    DDX_Text(pDX, IDC_SHADOW_PICKER_R, m_PSColorR)
    DDX_Text(pDX, IDC_SHADOW_PICKER_G, m_PSColorG)
    DDX_Text(pDX, IDC_SHADOW_PICKER_B, m_PSColorB)
    DDX_Control(pDX, IDC_PS_PICKER, m_ShadowClrPicker)
    DDX_ColourPicker(pDX, IDC_PS_PICKER, m_clrDiffuser)
    DDX_Control(pDX, IDC_PS_OPACITY_SLIDER, m_PSOpaSlider)
    DDX_Text(pDX, IDC_PS_OPACITY_EDIT, m_StrPSOpa)
    DDX_Text(pDX, IDC_DOODAD_PROP_LABEL, m_strDoodadPropInfo)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedCreateShadow):
        def ON_BN_CLICKED(arg0, OnBnClickedDeleteShadow):
            def ON_WM_HSCROLL():
                def ON_BN_CLICKED(arg0, OnBnClickedCreateObjShadow):
                    def ON_BN_CLICKED(arg0, OnBnClickedDeleteObjShadow):
                        def ON_BN_CLICKED(arg0, OnBnClickedCreateShadowProp):
                            def ON_BN_CLICKED(arg0, OnBnClickedDeleteShadowProp):
                                def ON_BN_CLICKED(arg0, OnBnClickedUpdateParam):
                                    def END_MESSAGE_MAP():


                                        # CPaletteShadow message handlers
                                        def InitializeWorldData(self) -> None:
                                            UpdateData(True)

                                            m_AntiAlias.SetCheck(True)
                                            m_Fade.SetCheck(False)
                                            m_Direction.SetCurSel(3)
                                            m_BlurPass.SetCurSel(0)
                                            m_MapSize.SetCurSel(2)

                                            m_clrDiffuser = RGB(128, 128, 128)
                                            SetColor(128, 128, 128)

                                            m_PSOpaSlider.SetRange(1, 100)
                                            m_PSOpaSlider.SetPos(RwInt32(CNtlWorldShadowManager.GetInst().m_Opacity * 100.0))

                                            m_StrPSOpa.Format("%.2f", CNtlWorldShadowManager.GetInst().m_Opacity)

                                            UpdateData(False)

def SetShadowAttr(self, pNtlWorldShadow) -> None:
    UpdateData(True)

    if pNtlWorldShadow.m_pTexShadow:
        # terrain PS map prop.
        SetColor( pNtlWorldShadow.m_NtlWorldShadowParam._RGBA.red, pNtlWorldShadow.m_NtlWorldShadowParam._RGBA.green, pNtlWorldShadow.m_NtlWorldShadowParam._RGBA.blue)

        m_AntiAlias.SetCheck(True)
        m_Fade.SetCheck(False)
        m_Direction.SetCurSel(pNtlWorldShadow.m_NtlWorldShadowParam._LightDir)
        m_BlurPass.SetCurSel(pNtlWorldShadow.m_NtlWorldShadowParam._BlurPass)

        Size = pNtlWorldShadow.m_NtlWorldShadowParam._TexSize
        BitCnt = 0
        while Size != 32:
            Size >>= 1
            BitCnt += 1
        m_MapSize.SetCurSel(BitCnt)

    if pNtlWorldShadow.m_pNtlWorldShadowParam4Doodads:
        m_strDoodadPropInfo.Format("%d, %d, %d, (%d, %d, %d)", pNtlWorldShadow.m_pNtlWorldShadowParam4Doodads._LightDir, pNtlWorldShadow.m_pNtlWorldShadowParam4Doodads._BlurPass, pNtlWorldShadow.m_pNtlWorldShadowParam4Doodads._TexSize, pNtlWorldShadow.m_pNtlWorldShadowParam4Doodads._RGBA.red, pNtlWorldShadow.m_pNtlWorldShadowParam4Doodads._RGBA.green, pNtlWorldShadow.m_pNtlWorldShadowParam4Doodads._RGBA.blue)
    else:
        m_strDoodadPropInfo.Format("3, 0, 128, (128, 128, 128)")

    UpdateData(False)

def SetColor(self, r, g, b) -> None:
    UpdateData()

    m_PSColorR.Format("%d", r)
    m_PSColorG.Format("%d", g)
    m_PSColorB.Format("%d", b)

    m_clrDiffuser = RGB(r, g, b)

    UpdateData(False)

def OnBnClickedCreateShadow(self) -> None:
    UpdateData(True)

    if not dGETHDL().GetCapturedShadowSectorsNum():
        AfxMessageBox("There are no sectors selected to create shadows.")
    else:
        sNtlWorldShadowParam: "sNTL_WORLD_SHADOW_PARAM" = None
        sNtlWorldShadowParam._AntiAlias = m_AntiAlias.GetCheck()
        sNtlWorldShadowParam._Fade = m_Fade.GetCheck()
        sNtlWorldShadowParam._LightDir = m_Direction.GetCurSel()
        sNtlWorldShadowParam._BlurPass = m_BlurPass.GetCurSel()
        sNtlWorldShadowParam._TexSize = 32 << m_MapSize.GetCurSel()
        sNtlWorldShadowParam._RGBA.red = RwUInt8(.atoi(m_PSColorR.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.green = RwUInt8(.atoi(m_PSColorG.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.blue = RwUInt8(.atoi(m_PSColorB.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.alpha = 255

        dGETHDL().OnShadowProc(0, sNtlWorldShadowParam)

def OnBnClickedDeleteShadow(self) -> None:
    UpdateData(True)

    if not dGETHDL().GetCapturedShadowSectorsNum():
        AfxMessageBox("There are no sectors selected to delete shadows.")
    else:
        sNtlWorldShadowParam: "sNTL_WORLD_SHADOW_PARAM" = None
        sNtlWorldShadowParam._AntiAlias = m_AntiAlias.GetCheck()
        sNtlWorldShadowParam._Fade = m_Fade.GetCheck()
        sNtlWorldShadowParam._LightDir = m_Direction.GetCurSel()
        sNtlWorldShadowParam._BlurPass = m_BlurPass.GetCurSel()
        sNtlWorldShadowParam._TexSize = 32 << m_MapSize.GetCurSel()
        sNtlWorldShadowParam._RGBA.red = RwUInt8(.atoi(m_PSColorR.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.green = RwUInt8(.atoi(m_PSColorG.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.blue = RwUInt8(.atoi(m_PSColorB.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.alpha = 255

        dGETHDL().OnShadowProc(1, sNtlWorldShadowParam)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.hwnd == GetDlgItem(IDC_PS_OPACITY_EDIT).m_hWnd and pMsg.wParam == VK_RETURN:
        UpdateData(True)

        m_PSOpaSlider.SetPos(int(.atof(m_StrPSOpa.GetBuffer(0)) * 100.0))
        CNtlWorldShadowManager.GetInst().m_Opacity = (m_PSOpaSlider.GetPos() / 100.0)

        UpdateData(False)

    # prevent keys; escape, return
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
def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    UpdateData(True)

    m_StrPSOpa.Format("%.2f", float(m_PSOpaSlider.GetPos() / 100.0))
    CNtlWorldShadowManager.GetInst().m_Opacity = (m_PSOpaSlider.GetPos() / 100.0)

    UpdateData(False)

    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)

def OnBnClickedCreateObjShadow(self) -> None:
    UpdateData(True)

    if not dGETHDL().GetCapturedShadowSectorsNum():
        AfxMessageBox("There are no sectors selected to create obj shadow.")
    else:
        sNtlWorldShadowParam: "sNTL_WORLD_SHADOW_PARAM" = None
        sNtlWorldShadowParam._AntiAlias = m_AntiAlias.GetCheck()
        sNtlWorldShadowParam._Fade = m_Fade.GetCheck()
        sNtlWorldShadowParam._LightDir = m_Direction.GetCurSel()
        sNtlWorldShadowParam._BlurPass = m_BlurPass.GetCurSel()
        sNtlWorldShadowParam._TexSize = 32 << m_MapSize.GetCurSel()
        sNtlWorldShadowParam._RGBA.red = RwUInt8(.atoi(m_PSColorR.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.green = RwUInt8(.atoi(m_PSColorG.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.blue = RwUInt8(.atoi(m_PSColorB.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.alpha = 255

        dGETHDL().OnShadowProc(2, sNtlWorldShadowParam)

def OnBnClickedDeleteObjShadow(self) -> None:
    UpdateData(True)

    if not dGETHDL().GetCapturedShadowSectorsNum():
        AfxMessageBox("There are no sectors selected to create obj shadow.")
    else:
        sNtlWorldShadowParam: "sNTL_WORLD_SHADOW_PARAM" = None
        sNtlWorldShadowParam._AntiAlias = m_AntiAlias.GetCheck()
        sNtlWorldShadowParam._Fade = m_Fade.GetCheck()
        sNtlWorldShadowParam._LightDir = m_Direction.GetCurSel()
        sNtlWorldShadowParam._BlurPass = m_BlurPass.GetCurSel()
        sNtlWorldShadowParam._TexSize = 32 << m_MapSize.GetCurSel()
        sNtlWorldShadowParam._RGBA.red = RwUInt8(.atoi(m_PSColorR.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.green = RwUInt8(.atoi(m_PSColorG.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.blue = RwUInt8(.atoi(m_PSColorB.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.alpha = 255

        dGETHDL().OnShadowProc(3, sNtlWorldShadowParam)

def OnBnClickedCreateShadowProp(self) -> None:
    UpdateData(True)

    if not dGETHDL().GetCapturedShadowSectorsNum():
        AfxMessageBox("There are no sectors selected to create obj shadow.")
    else:
        sNtlWorldShadowParam: "sNTL_WORLD_SHADOW_PARAM" = None
        sNtlWorldShadowParam._AntiAlias = m_AntiAlias.GetCheck()
        sNtlWorldShadowParam._Fade = m_Fade.GetCheck()
        sNtlWorldShadowParam._LightDir = m_Direction.GetCurSel()
        sNtlWorldShadowParam._BlurPass = m_BlurPass.GetCurSel()
        sNtlWorldShadowParam._TexSize = 32 << m_MapSize.GetCurSel()
        sNtlWorldShadowParam._RGBA.red = RwUInt8(.atoi(m_PSColorR.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.green = RwUInt8(.atoi(m_PSColorG.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.blue = RwUInt8(.atoi(m_PSColorB.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.alpha = 255

        dGETHDL().OnShadowProc(4, sNtlWorldShadowParam)

def OnBnClickedDeleteShadowProp(self) -> None:
    UpdateData(True)

    if not dGETHDL().GetCapturedShadowSectorsNum():
        AfxMessageBox("There are no sectors selected to create obj shadow.")
    else:
        sNtlWorldShadowParam: "sNTL_WORLD_SHADOW_PARAM" = None
        sNtlWorldShadowParam._AntiAlias = m_AntiAlias.GetCheck()
        sNtlWorldShadowParam._Fade = m_Fade.GetCheck()
        sNtlWorldShadowParam._LightDir = m_Direction.GetCurSel()
        sNtlWorldShadowParam._BlurPass = m_BlurPass.GetCurSel()
        sNtlWorldShadowParam._TexSize = 32 << m_MapSize.GetCurSel()
        sNtlWorldShadowParam._RGBA.red = RwUInt8(.atoi(m_PSColorR.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.green = RwUInt8(.atoi(m_PSColorG.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.blue = RwUInt8(.atoi(m_PSColorB.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.alpha = 255

        dGETHDL().OnShadowProc(5, sNtlWorldShadowParam)

def OnBnClickedUpdateParam(self) -> None:
    UpdateData(True)

    if not dGETHDL().GetCapturedShadowSectorsNum():
        AfxMessageBox("There are no sectors selected to create obj shadow.")
    else:
        sNtlWorldShadowParam: "sNTL_WORLD_SHADOW_PARAM" = None
        sNtlWorldShadowParam._AntiAlias = m_AntiAlias.GetCheck()
        sNtlWorldShadowParam._Fade = m_Fade.GetCheck()
        sNtlWorldShadowParam._LightDir = m_Direction.GetCurSel()
        sNtlWorldShadowParam._BlurPass = m_BlurPass.GetCurSel()
        sNtlWorldShadowParam._TexSize = 32 << m_MapSize.GetCurSel()
        sNtlWorldShadowParam._RGBA.red = RwUInt8(.atoi(m_PSColorR.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.green = RwUInt8(.atoi(m_PSColorG.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.blue = RwUInt8(.atoi(m_PSColorB.GetBuffer(0)))
        sNtlWorldShadowParam._RGBA.alpha = 255

        dGETHDL().OnShadowProc(6, sNtlWorldShadowParam)
