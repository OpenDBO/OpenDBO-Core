# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldColorPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/FieldColorPropDlg.cpp` (203 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# FieldColorPropDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from WorldViewDlg import *  # noqa: F403 (it is fine)

from FieldColorPropDlg import *  # noqa: F403 (it is fine)


# CFieldColorPropDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CFieldColorPropDlg::IDD, pParent)
        def m_strColorR(_T) -> ",":
            def m_strColorG(_T) -> ",":
                def m_strColorB(_T) -> ",":
                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_ATTR_FIELDCOLOR_R, m_strColorR)
    DDX_Text(pDX, IDC_ATTR_FIELDCOLOR_G, m_strColorG)
    DDX_Text(pDX, IDC_ATTR_FIELDCOLOR_B, m_strColorB)
    DDX_Control(pDX, IDC_FIELDCOLOR_PICKER, m_clrPicker)
    DDX_ColourPicker(pDX, IDC_FIELDCOLOR_PICKER, m_clrDiffuser)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def END_MESSAGE_MAP():


                # CFieldColorPropDlg 메시지 처리기입니다.

                def PreTranslateMessage(self, pMsg) -> "BOOL":
                    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                        if pMsg.hwnd == GetDlgItem(IDC_ATTR_FIELDCOLOR_R).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ATTR_FIELDCOLOR_G).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_ATTR_FIELDCOLOR_B).m_hWnd:
                            UpdateData(True)
                            clr: "RwRGBA" = None
                            clr.red = RwUInt8(.atoi(m_strColorR.GetBuffer(0)))
                            clr.green = RwUInt8(.atoi(m_strColorG.GetBuffer(0)))
                            clr.blue = RwUInt8(.atoi(m_strColorB.GetBuffer(0)))

                            ApplyData(clr)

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

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_clr.red = 255
    m_clr.green = 255
    m_clr.blue = 255

    NtlFieldProp: "sNTL_FIELD_PROP" = None
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    if dGETDOC().GetFieldProp(NtlFieldProp):
        ApplyData(NtlFieldProp._FieldColor)
    else:
        ApplyData(None)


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
    # 				DBO_TRACE(FALSE, "CFieldColorPropDlg::OnInitDialog, can't get a field property.");
    # 			}
    #
    # 			ApplyData(&NtlFieldProp._FieldColor);
    # 		}
    # 		else
    # 		{
    # 			ApplyData(NULL);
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
    # 			ApplyData(&NtlFieldProp._FieldColor);
    # 		}
    # 		else
    # 		{
    # 			ApplyData(NULL);
    # 		}
    # 	}

    UpdateData(False)

    return True

def ApplyData(self, pClr) -> None:
    UpdateData(True)

    if pClr:
        m_clr = *pClr

    m_strColorR.Format("%d", m_clr.red)
    m_strColorG.Format("%d", m_clr.green)
    m_strColorB.Format("%d", m_clr.blue)

    m_clrDiffuser = RGB(m_clr.red, m_clr.green, m_clr.blue)

    UpdateData(False)

def SetColor(self, r, g, b) -> None:
    clr: "RwRGBA" = None
    clr.red = r
    clr.green = g
    clr.blue = b
    ApplyData(clr)
def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._FieldColor = m_clr

    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()
