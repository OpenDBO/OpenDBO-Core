# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SLPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/SLPropDlg.cpp` (240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SLPropDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from SLPropDlg import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

# CSLPropDlg dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSLPropDlg::IDD, pParent)
        def m_StrSoftness(_T) -> ",":
            def m_StrSLClrR(_T) -> ",":
                def m_StrSLClrG(_T) -> ",":
                    def m_StrSLClrB(_T) -> ",":
                        def m_StrBrightnessMin(_T) -> ",":
                            def m_StrBrightnessMax(_T) -> ",":
                                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_SL_SOFTNESS, m_StrSoftness)
    DDX_Control(pDX, IDC_SL_COLOR_PICKER, m_SLClrPickeer)
    DDX_Text(pDX, IDC_SL_COLOR_R, m_StrSLClrR)
    DDX_Text(pDX, IDC_SL_COLOR_G, m_StrSLClrG)
    DDX_Text(pDX, IDC_SL_COLOR_B, m_StrSLClrB)
    DDX_Text(pDX, IDC_SL_BRIGHTNESS_MIN, m_StrBrightnessMin)
    DDX_Text(pDX, IDC_SL_BRIGHTNESS_MAX, m_StrBrightnessMax)
    DDX_Control(pDX, IDC_SL_DIRECTION, m_SLDirCombo)
    DDX_Control(pDX, IDC_SL_INTERPOLATION, m_ApplySlopeLighting)
    DDX_ColourPicker(pDX, IDC_SL_COLOR_PICKER, m_ClrSL)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CSLPropDlg message handlers
        def SetColor(self, r, g, b) -> None:
            UpdateData()

            m_StrSLClrR.Format("%d", r)
            m_StrSLClrG.Format("%d", g)
            m_StrSLClrB.Format("%d", b)

            UpdateData(False)

def DestroyWindow(self) -> "BOOL":
    if not m_StrSoftness.IsEmpty() and not m_StrSLClrR.IsEmpty() and not m_StrSLClrG.IsEmpty() and not m_StrSLClrB.IsEmpty() and not m_StrBrightnessMin.IsEmpty() and not m_StrBrightnessMax.IsEmpty():
        NtlWorldSL = CNtlWEDoc(((AfxGetApp())).m_pDoc).m_NtlWorldSL

        NtlWorldSL._Clr.red = RwReal(.atof(m_StrSLClrR.GetBuffer(0))) / 255.0
        NtlWorldSL._Clr.green = RwReal(.atof(m_StrSLClrG.GetBuffer(0))) / 255.0
        NtlWorldSL._Clr.blue = RwReal(.atof(m_StrSLClrB.GetBuffer(0))) / 255.0
        NtlWorldSL.m_Brightness[0] = RwReal(.atof(m_StrBrightnessMin.GetBuffer(0)))
        NtlWorldSL.m_Brightness[1] = RwReal(.atof(m_StrBrightnessMax.GetBuffer(0)))
        NtlWorldSL.m_Dir = m_SLDirCombo.GetCurSel()
        NtlWorldSL.m_Softness = RwReal(.atof(m_StrSoftness.GetBuffer(0)))
        NtlWorldSL._Clr.alpha = RwReal(m_ApplySlopeLighting.GetCheck())
    else:
        AfxMessageBox("Fill all of the empty spaces plz.", MB_OK)

    return CDialog.DestroyWindow()

def SetData(self, NtlWorldSL, IsMultipleSelected) -> None:
    UpdateData(True)

    if not IsMultipleSelected:
        m_StrSoftness.Format("%.1f", NtlWorldSL.m_Softness)
        m_StrSLClrR.Format("%d", RwInt32(NtlWorldSL._Clr.red * 255.0))
        m_StrSLClrG.Format("%d", RwInt32(NtlWorldSL._Clr.green * 255.0))
        m_StrSLClrB.Format("%d", RwInt32(NtlWorldSL._Clr.blue * 255.0))
        m_StrBrightnessMin.Format("%.1f", RwReal(NtlWorldSL.m_Brightness[0]))
        m_StrBrightnessMax.Format("%.1f", RwReal(NtlWorldSL.m_Brightness[1]))
        m_ClrSL = RGB(RwInt32(NtlWorldSL._Clr.red * 255.0), RwInt32(NtlWorldSL._Clr.green * 255.0), RwInt32(NtlWorldSL._Clr.blue * 255.0))
        m_ApplySlopeLighting.SetCheck(RwInt32(NtlWorldSL._Clr.alpha))
        m_SLDirCombo.SetCurSel(NtlWorldSL.m_Dir)
    else:
        m_StrSoftness.Format("10.0")
        m_StrSLClrR.Format("0")
        m_StrSLClrG.Format("0")
        m_StrSLClrB.Format("0")
        m_StrBrightnessMin.Format("0.1")
        m_StrBrightnessMax.Format("1.0")
        m_ClrSL = RGB(0, 0, 0)
        m_ApplySlopeLighting.SetCheck(True)
        m_SLDirCombo.SetCurSel(NtlWorldSL.m_Dir)

    UpdateData(False)

def GetSLData(self, Pos, NtlWorldSL) -> "RwBool":
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
    Idx = pFieldMgr.GetFieldIdx(Pos)

    # just test the first sector in the field where all the same prop. exist.
    IdxSector = pFieldMgr.CNtlWorldSectorManager.GetSectorIdx(Pos)

    if Idx == -1:
        return False
    else:
        if not pFieldMgr.IsFieldLoaded(Idx):
            _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
            _chdir("swap")
            _chdir("sl")

            pFile = None
            .sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.sl", IdxSector)
            if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb") != 0:
                DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
                ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
                return False
            else:
                .fread(NtlWorldSL, len(sNTL_WORLD_SL), 1, pFile)
                .fclose(pFile)

            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

            return True
        else:
            NtlWorldSL = *pFieldMgr.m_pSectors[IdxSector].m_pNtlWorldSL

            return True

    return False

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    IsAField = dGETHDL().m_pFieldUIManager.IsSingleSelected()
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
    NtlWorldSL: "sNTL_WORLD_SL" = None

    if IsAField:
        CurFieldMidPosInUI = dGETHDL().m_pFieldUIManager.GetFieldMidPos()
        CurFieldMidPosInWorld = dGETHDL().m_pFieldUIManager.GetWorldPT(CurFieldMidPosInUI)
        ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(CurFieldMidPosInWorld, False)

        DBO_TRACE(GetSLData(CurFieldMidPosInWorld, NtlWorldSL), "CSLPropDlg::OnInitDialog, get data failed.")

        SetData(NtlWorldSL, False)
    else:
        SetData(NtlWorldSL, True)

    return True

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # color picker
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_SL_COLOR_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SL_COLOR_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SL_COLOR_B).m_hWnd:

            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

            UpdateData(True)

            r = int(RwReal(.atof(m_StrSLClrR))) << 16
            g = int(RwReal(.atof(m_StrSLClrG))) << 8
            b = int(RwReal(.atof(m_StrSLClrB))) << 0

            m_ClrSL = RGB(r >> 16, g >> 8, b)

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
