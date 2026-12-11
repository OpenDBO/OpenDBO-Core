# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FogPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/FogPropDlg.cpp` (227 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# FogPropDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from FogPropDlg import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from WorldViewDlg import *  # noqa: F403 (it is fine)

# CFogPropDlg dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CFogPropDlg::IDD, pParent)
        def m_AttrFogClrR(_T) -> ",":
            def m_AttrFogClrG(_T) -> ",":
                def m_AttrFogClrB(_T) -> ",":
                    def m_AttrFogNear(_T) -> ",":
                        def m_AttrFogFar(_T) -> ",":
                            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_FOG_COLOR_PICKER, m_AttrFogClrPicker)
    DDX_Text(pDX, IDC_ATTR_FOG_R, m_AttrFogClrR)
    DDX_Text(pDX, IDC_ATTR_FOG_G, m_AttrFogClrG)
    DDX_Text(pDX, IDC_ATTR_FOG_B, m_AttrFogClrB)
    DDX_Text(pDX, IDC_ATTR_FOG_NEAR, m_AttrFogNear)
    DDX_Text(pDX, IDC_ATTR_FOG_FAR, m_AttrFogFar)
    DDX_ColourPicker(pDX, IDC_FOG_COLOR_PICKER, m_clrDiffuser)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_WM_CLOSE():
            def ON_WM_DESTROY():
                def END_MESSAGE_MAP():


                    # CFogPropDlg message handlers

                    def OnBnClickedOk(self) -> None:
                        # TODO: Add your control notification handler code here
                        OnOK()

def SetColor(self, r, g, b) -> None:
    UpdateData()

    m_AttrFogClrR.Format("%d", r)
    m_AttrFogClrG.Format("%d", g)
    m_AttrFogClrB.Format("%d", b)

    UpdateData(False)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # diffuse picker
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
        if pMsg.hwnd == GetDlgItem(IDC_ATTR_FOG_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ATTR_FOG_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ATTR_FOG_B).m_hWnd:

            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

            UpdateData(True)

            r = .atoi(m_AttrFogClrR) << 16
            g = .atoi(m_AttrFogClrG) << 8
            b = .atoi(m_AttrFogClrB) << 0

            m_clrDiffuser = RGB(r >> 16, g >> 8, b)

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

def ApplyData(self, FogColor, FogCamPlane, IsMultipleSelected) -> None:
    UpdateData(True)

    if not IsMultipleSelected:
        m_AttrFogClrR.Format("%d", FogColor.red)
        m_AttrFogClrG.Format("%d", FogColor.green)
        m_AttrFogClrB.Format("%d", FogColor.blue)
        m_AttrFogNear.Format("%.2f", FogCamPlane[0])
        m_AttrFogFar.Format("%.2f", FogCamPlane[1])
        m_clrDiffuser = RGB(FogColor.red, FogColor.green, FogColor.blue)
    else:
        m_AttrFogClrR = _T("255")
        m_AttrFogClrG = _T("255")
        m_AttrFogClrB = _T("255")
        m_AttrFogNear = _T("10.00")
        m_AttrFogFar = _T("456.00")
        m_clrDiffuser = RGB(255, 255, 255)

    UpdateData(False)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    NtlFieldProp: "sNTL_FIELD_PROP" = None
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    if dGETDOC().GetFieldProp(NtlFieldProp):
        ApplyData(NtlFieldProp._FogColor, NtlFieldProp._FogCamPlane, False)
    else:
        ApplyData(NtlFieldProp._FogColor, NtlFieldProp._FogCamPlane, True)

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
    # 				DBO_TRACE(FALSE, "CFogPropDlg::OnInitDialog, can't get a field property.");
    # 			}
    #
    # 			ApplyData(NtlFieldProp._FogColor, NtlFieldProp._FogCamPlane, FALSE);
    # 		}
    # 		else
    # 		{
    # 			ApplyData(NtlFieldProp._FogColor, NtlFieldProp._FogCamPlane, TRUE);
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
    # 				DBO_TRACE(FALSE, "CFogPropDlg::OnInitDialog, can't get a field property.");
    # 			}
    # 			ApplyData(NtlFieldProp._FogColor, NtlFieldProp._FogCamPlane, FALSE);
    # 		}
    # 		else
    # 		{
    # 			ApplyData(NtlFieldProp._FogColor, NtlFieldProp._FogCamPlane, TRUE);
    # 		}
    # 	}

    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE

def OnClose(self) -> None:
    CDialog.OnClose()

def OnDestroy(self) -> None:
    if not m_AttrFogClrR.IsEmpty() and not m_AttrFogClrG.IsEmpty() and not m_AttrFogClrB.IsEmpty() and not m_AttrFogNear.IsEmpty() and not m_AttrFogFar.IsEmpty():
        # TODO: Add your message handler code here
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._FogColor.red = .atoi(m_AttrFogClrR.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._FogColor.green = .atoi(m_AttrFogClrG.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._FogColor.blue = .atoi(m_AttrFogClrB.GetBuffer(0))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._FogCamPlane[0] = RwReal(.atof(m_AttrFogNear.GetBuffer(0)))
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._FogCamPlane[1] = RwReal(.atof(m_AttrFogFar.GetBuffer(0)))
    else:
        AfxMessageBox("Fill all of the empty spaces plz.", MB_OK)

    CDialog.OnDestroy()
