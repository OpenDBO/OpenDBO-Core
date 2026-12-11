# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SkyPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/SkyPropDlg.cpp` (582 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SkyPropDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from SkyPropDlg import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from NtlPLSky import *  # noqa: F403 (it is fine)
from WorldViewDlg import *  # noqa: F403 (it is fine)

# CSkyPropDlg dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSkyPropDlg::IDD, pParent)
        def m_SkyRGB0RStr(_T) -> ",":
            def m_SkyRGB0GStr(_T) -> ",":
                def m_SkyRGB0BStr(_T) -> ",":
                    def m_SkyRGB1RStr(_T) -> ",":
                        def m_SkyRGB1GStr(_T) -> ",":
                            def m_SkyRGB1BStr(_T) -> ",":
                                def m_SkyRGB2RStr(_T) -> ",":
                                    def m_SkyRGB2GStr(_T) -> ",":
                                        def m_SkyRGB2BStr(_T) -> ",":
                                            def m_SkyBaseTextureNameStr(_T) -> ",":
                                                def m_SkyBaseSpeedStr(_T) -> ",":
                                                    def m_SkyBlendedTexture0SpeedStr(_T) -> ",":
                                                        def m_SkyBlendedTexture1SpeedStr(_T) -> ",":
                                                            def m_SkyBlendedTexture0StrName(_T) -> ",":
                                                                def m_SkyBlendedTexture1StrName(_T) -> ",":
                                                                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SKY_RGB0_PICKER, m_SkyRGBPicker0)
    DDX_Control(pDX, IDC_SKY_RGB1_PICKER, m_SkyRGBPicker1)
    DDX_Control(pDX, IDC_SKY_RGB2_PICKER, m_SkyRGBPicker2)
    DDX_Text(pDX, IDC_SKY_RGB0_R, m_SkyRGB0RStr)
    DDX_Text(pDX, IDC_SKY_RGB0_G, m_SkyRGB0GStr)
    DDX_Text(pDX, IDC_SKY_RGB0_B, m_SkyRGB0BStr)
    DDX_Text(pDX, IDC_SKY_RGB1_R, m_SkyRGB1RStr)
    DDX_Text(pDX, IDC_SKY_RGB1_G, m_SkyRGB1GStr)
    DDX_Text(pDX, IDC_SKY_RGB1_B, m_SkyRGB1BStr)
    DDX_Text(pDX, IDC_SKY_RGB2_R, m_SkyRGB2RStr)
    DDX_Text(pDX, IDC_SKY_RGB2_G, m_SkyRGB2GStr)
    DDX_Text(pDX, IDC_SKY_RGB2_B, m_SkyRGB2BStr)
    DDX_Text(pDX, IDC_SKY_BASE_TEXTURE_NAME, m_SkyBaseTextureNameStr)
    DDX_Text(pDX, IDC_SKY_BASE_SPEED, m_SkyBaseSpeedStr)
    DDX_Text(pDX, IDC_SKY_BLENDED_TEXTURE0_SPEED, m_SkyBlendedTexture0SpeedStr)
    DDX_Text(pDX, IDC_SKY_BLENDED_TEXTURE1_SPEED, m_SkyBlendedTexture1SpeedStr)
    DDX_Text(pDX, IDC_SKY_BLENDED_TEXTURE0_NAME, m_SkyBlendedTexture0StrName)
    DDX_Text(pDX, IDC_SKY_BLENDED_TEXTURE1_NAME, m_SkyBlendedTexture1StrName)
    DDX_ColourPicker(pDX, IDC_SKY_RGB0_PICKER, m_clrDiffuser[0])
    DDX_ColourPicker(pDX, IDC_SKY_RGB1_PICKER, m_clrDiffuser[1])
    DDX_ColourPicker(pDX, IDC_SKY_RGB2_PICKER, m_clrDiffuser[2])


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedSkyBaseTextureLoad):
        def ON_BN_CLICKED(arg0, OnBnClickedSkyBlendedTexture0Load):
            def ON_BN_CLICKED(arg0, OnBnClickedSkyBlendedTexture1Load):
                def ON_BN_CLICKED(arg0, OnBnClickedOk):
                    def ON_BN_CLICKED(arg0, OnBnClickedBaseskyColor):
                        def ON_BN_CLICKED(arg0, OnBnClickedBaseskyTexture):
                            def ON_WM_DESTROY():
                                def ON_BN_CLICKED(arg0, OnBnClickedSkyBlendedTexture1Del):
                                    def ON_BN_CLICKED(arg0, OnBnClickedSkyBlendedTexture0Del):
                                        def END_MESSAGE_MAP():


                                            # CSkyPropDlg message handlers

                                            def SetColor0(self, r, g, b) -> None:
                                                UpdateData()

                                                m_SkyRGB0RStr.Format("%d", r)
                                                m_SkyRGB0GStr.Format("%d", g)
                                                m_SkyRGB0BStr.Format("%d", b)

                                                UpdateData(False)

def SetColor1(self, r, g, b) -> None:
    UpdateData()

    m_SkyRGB1RStr.Format("%d", r)
    m_SkyRGB1GStr.Format("%d", g)
    m_SkyRGB1BStr.Format("%d", b)

    UpdateData(False)

def SetColor2(self, r, g, b) -> None:
    UpdateData()

    m_SkyRGB2RStr.Format("%d", r)
    m_SkyRGB2GStr.Format("%d", g)
    m_SkyRGB2BStr.Format("%d", b)

    UpdateData(False)

def ApplyData(self, NtlFieldProp, IsMultipleSelected) -> None:
    UpdateData(True)

    if not IsMultipleSelected:
        if NtlFieldProp._BaseSkyMode == eBSM_RGB_MODE:
            ((GetDlgItem(IDC_BASESKY_COLOR))).SetCheck(True)
            ((GetDlgItem(IDC_BASESKY_TEXTURE))).SetCheck(False)
            ((GetDlgItem(IDC_BASESKY_NOTHING))).SetCheck(False)
        elif NtlFieldProp._BaseSkyMode == eBSM_TEX_MODE:
            ((GetDlgItem(IDC_BASESKY_COLOR))).SetCheck(False)
            ((GetDlgItem(IDC_BASESKY_TEXTURE))).SetCheck(True)
            ((GetDlgItem(IDC_BASESKY_NOTHING))).SetCheck(False)
        elif NtlFieldProp._BaseSkyMode == eBSM_NOTHING:
            ((GetDlgItem(IDC_BASESKY_COLOR))).SetCheck(False)
            ((GetDlgItem(IDC_BASESKY_TEXTURE))).SetCheck(False)
            ((GetDlgItem(IDC_BASESKY_NOTHING))).SetCheck(True)

        m_SkyRGB0RStr.Format("%d", NtlFieldProp._RGBSkyColor[0].red)
        m_SkyRGB0GStr.Format("%d", NtlFieldProp._RGBSkyColor[0].green)
        m_SkyRGB0BStr.Format("%d", NtlFieldProp._RGBSkyColor[0].blue)
        m_SkyRGB1RStr.Format("%d", NtlFieldProp._RGBSkyColor[1].red)
        m_SkyRGB1GStr.Format("%d", NtlFieldProp._RGBSkyColor[1].green)
        m_SkyRGB1BStr.Format("%d", NtlFieldProp._RGBSkyColor[1].blue)
        m_SkyRGB2RStr.Format("%d", NtlFieldProp._RGBSkyColor[2].red)
        m_SkyRGB2GStr.Format("%d", NtlFieldProp._RGBSkyColor[2].green)
        m_SkyRGB2BStr.Format("%d", NtlFieldProp._RGBSkyColor[2].blue)
        m_SkyBlendedTexture0StrName.Format("%s", NtlFieldProp._BlendedTexName[0])
        m_SkyBlendedTexture1StrName.Format("%s", NtlFieldProp._BlendedTexName[1])
        m_SkyBaseTextureNameStr.Format("%s", NtlFieldProp._BaseSkyTexName)
        m_clrDiffuser[0] = RGB(NtlFieldProp._RGBSkyColor[0].red, NtlFieldProp._RGBSkyColor[0].green, NtlFieldProp._RGBSkyColor[0].blue)
        m_clrDiffuser[1] = RGB(NtlFieldProp._RGBSkyColor[1].red, NtlFieldProp._RGBSkyColor[1].green, NtlFieldProp._RGBSkyColor[1].blue)
        m_clrDiffuser[2] = RGB(NtlFieldProp._RGBSkyColor[2].red, NtlFieldProp._RGBSkyColor[2].green, NtlFieldProp._RGBSkyColor[2].blue)
        m_SkyBaseSpeedStr.Format("%.5f", NtlFieldProp._BaseSkySpeed)
        m_SkyBlendedTexture0SpeedStr.Format("%.5f", NtlFieldProp._BlendedTexSpeed[0])
        m_SkyBlendedTexture1SpeedStr.Format("%.5f", NtlFieldProp._BlendedTexSpeed[1])
    else:
        ((GetDlgItem(IDC_BASESKY_COLOR))).SetCheck(True)
        ((GetDlgItem(IDC_BASESKY_TEXTURE))).SetCheck(False)
        ((GetDlgItem(IDC_BASESKY_NOTHING))).SetCheck(False)

        m_SkyRGB0RStr.Format("255")
        m_SkyRGB0GStr.Format("255")
        m_SkyRGB0BStr.Format("255")
        m_SkyRGB1RStr.Format("255")
        m_SkyRGB1GStr.Format("255")
        m_SkyRGB1BStr.Format("255")
        m_SkyRGB2RStr.Format("255")
        m_SkyRGB2GStr.Format("255")
        m_SkyRGB2BStr.Format("255")
        m_SkyBlendedTexture0StrName.Format("null")
        m_SkyBlendedTexture1StrName.Format("null")
        m_SkyBaseTextureNameStr.Format("sky")
        m_clrDiffuser[0] = RGB(255, 255, 255)
        m_clrDiffuser[1] = RGB(255, 255, 255)
        m_clrDiffuser[2] = RGB(255, 255, 255)
        m_SkyBaseSpeedStr.Format("0.00")
        m_SkyBlendedTexture0SpeedStr.Format("0.00")
        m_SkyBlendedTexture1SpeedStr.Format("0.00")

    UpdateData(False)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    NtlFieldProp: "sNTL_FIELD_PROP" = None
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    if dGETDOC().GetFieldProp(NtlFieldProp):
        ApplyData(NtlFieldProp, False)
    else:
        ApplyData(NtlFieldProp, True)

    # 	if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
    # 	{
    # 		RwBool					IsAField	= dGETHDL()->m_pFieldUIManager->IsSingleSelected();
    #
    # 		if(IsAField)
    # 		{
    # 			RwV3d CurFieldMidPosInUI	= dGETHDL()->m_pFieldUIManager->GetFieldMidPos();
    # 			RwV3d CurFieldMidPosInWorld = dGETHDL()->m_pFieldUIManager->GetWorldPT(CurFieldMidPosInUI);
    # 			((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.GetNtlGameCamera()->ClampTranslation(CurFieldMidPosInWorld, FALSE);
    #
    # 			if(!pFieldMgr->GetAFieldProp(CurFieldMidPosInWorld, NtlFieldProp))
    # 			{
    # 				DBO_TRACE(FALSE, "CSkyPropDlg::OnInitDialog, can't get a field property.");
    # 			}
    #
    # 			ApplyData(NtlFieldProp, FALSE);
    # 		}
    # 		else
    # 		{
    # 			ApplyData(NtlFieldProp, TRUE);
    # 		}
    # 	}
    # 	else if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
    # 	{
    # 		RwInt32 iXNum, iYNum;
    # 		dGETFRM()->m_pWorldViewDlg->GetSelectBlockNum(&iXNum, &iYNum);
    # 		if (dGETFRM()->m_pWorldViewDlg->GetBlockMode() == EBLOCK_MODE_BLOCK && iXNum == 1 && iYNum == 1)
    # 		{
    # 			if(!pFieldMgr->GetAFieldProp(dGETFRM()->m_pWorldViewDlg->GetSelectBlockMidPos(), NtlFieldProp))
    # 			{
    # 				DBO_TRACE(FALSE, "CSkyPropDlg::OnInitDialog, can't get a field property.");
    # 			}
    # 			ApplyData(NtlFieldProp, FALSE);
    # 		}
    # 		else
    # 		{
    # 			ApplyData(NtlFieldProp, TRUE);
    # 		}
    # 	}

    if dGET_WORLD_PARAM().IdxSkyType == eSTI_SPHERE:
        GetDlgItem(IDC_BASESKY_COLOR).EnableWindow(False)
        GetDlgItem(IDC_BASESKY_TEXTURE).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB0_PICKER).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB1_PICKER).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB2_PICKER).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB0_R).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB0_G).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB0_B).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB1_R).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB1_G).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB1_B).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB2_R).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB2_G).EnableWindow(False)
        GetDlgItem(IDC_SKY_RGB2_B).EnableWindow(False)
    elif dGET_WORLD_PARAM().IdxSkyType == eSTI_HEMISPHERE:
        GetDlgItem(IDC_BASESKY_COLOR).EnableWindow(True)
        GetDlgItem(IDC_BASESKY_TEXTURE).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB0_PICKER).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB1_PICKER).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB2_PICKER).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB0_R).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB0_G).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB0_B).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB1_R).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB1_G).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB1_B).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB2_R).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB2_G).EnableWindow(True)
        GetDlgItem(IDC_SKY_RGB2_B).EnableWindow(True)

    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # diffuse picker
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_SKY_RGB0_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SKY_RGB0_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SKY_RGB0_B).m_hWnd:

            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

            UpdateData(True)

            r = .atoi(m_SkyRGB0RStr) << 16
            g = .atoi(m_SkyRGB0GStr) << 8
            b = .atoi(m_SkyRGB0BStr) << 0

            m_clrDiffuser[0] = RGB(r >> 16, g >> 8, b)

            UpdateData(False)

    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_SKY_RGB1_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SKY_RGB1_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SKY_RGB1_B).m_hWnd:

            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

            UpdateData(True)

            r = .atoi(m_SkyRGB1RStr) << 16
            g = .atoi(m_SkyRGB1GStr) << 8
            b = .atoi(m_SkyRGB1BStr) << 0

            m_clrDiffuser[1] = RGB(r >> 16, g >> 8, b)

            UpdateData(False)

    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_SKY_RGB2_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SKY_RGB2_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_SKY_RGB2_B).m_hWnd:

            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

            UpdateData(True)

            r = .atoi(m_SkyRGB2RStr) << 16
            g = .atoi(m_SkyRGB2GStr) << 8
            b = .atoi(m_SkyRGB2BStr) << 0

            m_clrDiffuser[2] = RGB(r >> 16, g >> 8, b)

            UpdateData(False)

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

def OnBnClickedSkyBlendedTexture0Load(self) -> None:
    Floating = False

    if Floating:
        return

    Floating = True


    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(True, "register detail texture layer", "*.png; *.tga; *.dds", OFN_HIDEREADONLY, "Data Files (*.png;*.tga;*.dds)|*.png;*.tga;*.dds||")

    FileDlg.m_ofn.lpstrInitialDir = "texture\\ntlwe\\sky"

    if FileDlg.DoModal() == IDCANCEL:
        Floating = False
        return

    .SetCurrentDirectory(dirBackup)

    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    UpdateData(True)
        m_SkyBlendedTexture0StrName = FileDlg.GetFileTitle().GetBuffer()
    UpdateData(False)

    Floating = False

def OnBnClickedSkyBlendedTexture1Load(self) -> None:
    Floating = False

    if Floating:
        return

    Floating = True


    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(True, "register detail texture layer", "*.png; *.tga; *.dds", OFN_HIDEREADONLY, "Data Files (*.png;*.tga;*.dds)|*.png;*.tga;*.dds||")

    FileDlg.m_ofn.lpstrInitialDir = "texture\\ntlwe\\sky"

    if FileDlg.DoModal() == IDCANCEL:
        Floating = False
        return

    .SetCurrentDirectory(dirBackup)

    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    UpdateData(True)
        m_SkyBlendedTexture1StrName = FileDlg.GetFileTitle().GetBuffer()
    UpdateData(False)

    Floating = False

def OnBnClickedSkyBaseTextureLoad(self) -> None:
    Floating = False

    if Floating:
        return

    Floating = True


    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(True, "register detail texture layer", "*.png; *.tga; *.dds", OFN_HIDEREADONLY, "Data Files (*.png;*.tga;*.dds)|*.png;*.tga;*.dds||")

    FileDlg.m_ofn.lpstrInitialDir = "texture\\ntlwe\\sky"

    if FileDlg.DoModal() == IDCANCEL:
        Floating = False
        return

    .SetCurrentDirectory(dirBackup)

    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    UpdateData(True)
        m_SkyBaseTextureNameStr = FileDlg.GetFileTitle().GetBuffer()
    UpdateData(False)

    Floating = False


def OnBnClickedOk(self) -> None:
    # TODO: Add your control notification handler code here
    OnOK()

def OnBnClickedBaseskyColor(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: Add your control notification handler code here

def OnBnClickedBaseskyTexture(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: Add your control notification handler code here

def OnDestroy(self) -> None:
    if not m_SkyRGB0RStr.IsEmpty() and not m_SkyRGB0GStr.IsEmpty() and not m_SkyRGB0BStr.IsEmpty() and not m_SkyRGB1RStr.IsEmpty() and not m_SkyRGB1GStr.IsEmpty() and not m_SkyRGB1BStr.IsEmpty() and not m_SkyRGB2RStr.IsEmpty() and not m_SkyRGB2GStr.IsEmpty() and not m_SkyRGB2BStr.IsEmpty() and not m_SkyBlendedTexture0StrName.IsEmpty() and not m_SkyBlendedTexture1StrName.IsEmpty() and not m_SkyBaseTextureNameStr.IsEmpty() and not m_SkyBaseSpeedStr.IsEmpty() and not m_SkyBlendedTexture0SpeedStr.IsEmpty() and not m_SkyBlendedTexture1SpeedStr.IsEmpty():
        if ((GetDlgItem(IDC_BASESKY_COLOR))).GetCheck():
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BaseSkyMode = eBSM_RGB_MODE
        elif ((GetDlgItem(IDC_BASESKY_TEXTURE))).GetCheck():
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BaseSkyMode = eBSM_TEX_MODE
        elif ((GetDlgItem(IDC_BASESKY_NOTHING))).GetCheck():
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BaseSkyMode = eBSM_NOTHING

        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[0].red = .atoi(m_SkyRGB0RStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[0].green = .atoi(m_SkyRGB0GStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[0].blue = .atoi(m_SkyRGB0BStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[1].red = .atoi(m_SkyRGB1RStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[1].green = .atoi(m_SkyRGB1GStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[1].blue = .atoi(m_SkyRGB1BStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[2].red = .atoi(m_SkyRGB2RStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[2].green = .atoi(m_SkyRGB2GStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._RGBSkyColor[2].blue = .atoi(m_SkyRGB2BStr.GetBuffer(0))
        strcpy_s(CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BlendedTexName[0], m_SkyBlendedTexture0StrName.GetBuffer(0))
        strcpy_s(CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BlendedTexName[1], m_SkyBlendedTexture1StrName.GetBuffer(0))
        strcpy_s(CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BaseSkyTexName, m_SkyBaseTextureNameStr.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BaseSkySpeed = RwReal(.atof(m_SkyBaseSpeedStr.GetBuffer(0)))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BlendedTexSpeed[0] = RwReal(.atof(m_SkyBlendedTexture0SpeedStr.GetBuffer(0)))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._BlendedTexSpeed[1] = RwReal(.atof(m_SkyBlendedTexture1SpeedStr.GetBuffer(0)))
    else:
        AfxMessageBox("Fill all of the empty spaces plz.", MB_OK)

    CDialog.OnDestroy()

def OnBnClickedSkyBlendedTexture0Del(self) -> None:
    UpdateData(True)

    m_SkyBlendedTexture0StrName.Format("null")

    UpdateData(False)

def OnBnClickedSkyBlendedTexture1Del(self) -> None:
    UpdateData(True)

    m_SkyBlendedTexture1StrName.Format("null")

    UpdateData(False)
