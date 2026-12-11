# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/LightPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/LightPropDlg.cpp` (497 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# LightPropDlg.cpp : implementation file


from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from LightPropDlg import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from WorldViewDlg import *  # noqa: F403 (it is fine)


#CLightPropDlg dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CLightPropDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_COLOR_PICKER_AMBIENT, m_PickerAmbient)
    DDX_ColourPicker(pDX, IDC_COLOR_PICKER_AMBIENT, m_ColorAmbient)
    DDX_Control(pDX, IDC_COLOR_PICKER_DIRECTIONAL1, m_PickerDirectional[0])
    DDX_ColourPicker(pDX, IDC_COLOR_PICKER_DIRECTIONAL1, m_ColorDirectional[0])
    DDX_Control(pDX, IDC_COLOR_PICKER_DIRECTIONAL2, m_PickerDirectional[1])
    DDX_ColourPicker(pDX, IDC_COLOR_PICKER_DIRECTIONAL2, m_ColorDirectional[1])
    DDX_Control(pDX, IDC_COLOR_PICKER_DIRECTIONAL3, m_PickerDirectional[2])
    DDX_ColourPicker(pDX, IDC_COLOR_PICKER_DIRECTIONAL3, m_ColorDirectional[2])

    DDX_Text(pDX, IDC_EDIT_COLOR_R_AMBIENT, m_strColorRAmbient)
    DDX_Text(pDX, IDC_EDIT_COLOR_G_AMBIENT, m_strColorGAmbient)
    DDX_Text(pDX, IDC_EDIT_COLOR_B_AMBIENT, m_strColorBAmbient)

    DDX_Text(pDX, IDC_EDIT_COLOR_R_DIRECTIONAL1, m_strColorRDirectional[0])
    DDX_Text(pDX, IDC_EDIT_COLOR_G_DIRECTIONAL1, m_strColorGDirectional[0])
    DDX_Text(pDX, IDC_EDIT_COLOR_B_DIRECTIONAL1, m_strColorBDirectional[0])

    DDX_Text(pDX, IDC_EDIT_ANGLE_X_DIRECTIONAL1, m_strAngleXDirectional[0])
    DDX_Text(pDX, IDC_EDIT_ANGLE_Y_DIRECTIONAL1, m_strAngleYDirectional[0])
    DDX_Text(pDX, IDC_EDIT_ANGLE_Z_DIRECTIONAL1, m_strAngleZDirectional[0])

    DDX_Text(pDX, IDC_EDIT_COLOR_R_DIRECTIONAL2, m_strColorRDirectional[1])
    DDX_Text(pDX, IDC_EDIT_COLOR_G_DIRECTIONAL2, m_strColorGDirectional[1])
    DDX_Text(pDX, IDC_EDIT_COLOR_B_DIRECTIONAL2, m_strColorBDirectional[1])

    DDX_Text(pDX, IDC_EDIT_ANGLE_X_DIRECTIONAL2, m_strAngleXDirectional[1])
    DDX_Text(pDX, IDC_EDIT_ANGLE_Y_DIRECTIONAL2, m_strAngleYDirectional[1])
    DDX_Text(pDX, IDC_EDIT_ANGLE_Z_DIRECTIONAL2, m_strAngleZDirectional[1])

    DDX_Text(pDX, IDC_EDIT_COLOR_R_DIRECTIONAL3, m_strColorRDirectional[2])
    DDX_Text(pDX, IDC_EDIT_COLOR_G_DIRECTIONAL3, m_strColorGDirectional[2])
    DDX_Text(pDX, IDC_EDIT_COLOR_B_DIRECTIONAL3, m_strColorBDirectional[2])

    DDX_Text(pDX, IDC_EDIT_ANGLE_X_DIRECTIONAL3, m_strAngleXDirectional[2])
    DDX_Text(pDX, IDC_EDIT_ANGLE_Y_DIRECTIONAL3, m_strAngleYDirectional[2])
    DDX_Text(pDX, IDC_EDIT_ANGLE_Z_DIRECTIONAL3, m_strAngleZDirectional[2])

    DDX_Control(pDX, IDC_CHECK_AMBIENT, m_btnCheckAmbient)
    DDX_Control(pDX, IDC_CHECK_DIRECTIONAL1, m_btnCheckDirectional[0])
    DDX_Control(pDX, IDC_CHECK_DIRECTIONAL2, m_btnCheckDirectional[1])
    DDX_Control(pDX, IDC_CHECK_DIRECTIONAL3, m_btnCheckDirectional[2])


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def END_MESSAGE_MAP():

            #CLightPropDlg message handlers

            def PreTranslateMessage(self, pMsg) -> "BOOL":
                if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                    if pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_R_AMBIENT).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_G_AMBIENT).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_B_AMBIENT).m_hWnd:

                        UpdateData(True)

                        rgba: "RwRGBA" = None
                        rgba.red = .atoi(m_strColorRAmbient.GetBuffer())
                        rgba.green = .atoi(m_strColorGAmbient.GetBuffer())
                        rgba.blue = .atoi(m_strColorBAmbient.GetBuffer())

                        rgbaf: "RwRGBAReal" = None
                        RwRGBARealFromRwRGBA(rgbaf, rgba)

                        UpdateData(False)

                        SetAmbient(rgbaf)

                    if pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_R_DIRECTIONAL1).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_G_DIRECTIONAL1).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_B_DIRECTIONAL1).m_hWnd:

                        iIdx = 0

                        UpdateData(True)

                        rgba: "RwRGBA" = None
                        rgba.red = .atoi(m_strColorRDirectional[iIdx].GetBuffer())
                        rgba.green = .atoi(m_strColorGDirectional[iIdx].GetBuffer())
                        rgba.blue = .atoi(m_strColorBDirectional[iIdx].GetBuffer())

                        rgbaf: "RwRGBAReal" = None
                        RwRGBARealFromRwRGBA(rgbaf, rgba)

                        UpdateData(False)

                        SetDirectional(iIdx, rgbaf)

                    if pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_R_DIRECTIONAL2).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_G_DIRECTIONAL2).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_B_DIRECTIONAL2).m_hWnd:

                        iIdx = 1

                        UpdateData(True)

                        rgba: "RwRGBA" = None
                        rgba.red = .atoi(m_strColorRDirectional[iIdx].GetBuffer())
                        rgba.green = .atoi(m_strColorGDirectional[iIdx].GetBuffer())
                        rgba.blue = .atoi(m_strColorBDirectional[iIdx].GetBuffer())

                        rgbaf: "RwRGBAReal" = None
                        RwRGBARealFromRwRGBA(rgbaf, rgba)

                        UpdateData(False)

                        SetDirectional(iIdx, rgbaf)

                    if pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_R_DIRECTIONAL3).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_G_DIRECTIONAL3).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_COLOR_B_DIRECTIONAL3).m_hWnd:

                        iIdx = 2

                        UpdateData(True)

                        rgba: "RwRGBA" = None
                        rgba.red = .atoi(m_strColorRDirectional[iIdx].GetBuffer())
                        rgba.green = .atoi(m_strColorGDirectional[iIdx].GetBuffer())
                        rgba.blue = .atoi(m_strColorBDirectional[iIdx].GetBuffer())

                        rgbaf: "RwRGBAReal" = None
                        RwRGBARealFromRwRGBA(rgbaf, rgba)

                        UpdateData(False)

                        SetDirectional(iIdx, rgbaf)

                    if pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_X_DIRECTIONAL1).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_Y_DIRECTIONAL1).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_Z_DIRECTIONAL1).m_hWnd:

                        iIdx = 0

                        UpdateData(True)

                        vAngle: "RwV3d" = None
                        vAngle.x = RwReal(.atof(m_strAngleXDirectional[iIdx].GetBuffer()))
                        vAngle.y = RwReal(.atof(m_strAngleYDirectional[iIdx].GetBuffer()))
                        vAngle.z = RwReal(.atof(m_strAngleZDirectional[iIdx].GetBuffer()))

                        UpdateData(False)

                        SetDirectional(iIdx, vAngle)

                    if pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_X_DIRECTIONAL2).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_Y_DIRECTIONAL2).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_Z_DIRECTIONAL2).m_hWnd:

                        iIdx = 1

                        UpdateData(True)

                        vAngle: "RwV3d" = None
                        vAngle.x = RwReal(.atof(m_strAngleXDirectional[iIdx].GetBuffer()))
                        vAngle.y = RwReal(.atof(m_strAngleYDirectional[iIdx].GetBuffer()))
                        vAngle.z = RwReal(.atof(m_strAngleZDirectional[iIdx].GetBuffer()))

                        UpdateData(False)

                        SetDirectional(iIdx, vAngle)

                    if pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_X_DIRECTIONAL3).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_Y_DIRECTIONAL3).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_ANGLE_Z_DIRECTIONAL3).m_hWnd:

                        iIdx = 2

                        UpdateData(True)

                        vAngle: "RwV3d" = None
                        vAngle.x = RwReal(.atof(m_strAngleXDirectional[iIdx].GetBuffer()))
                        vAngle.y = RwReal(.atof(m_strAngleYDirectional[iIdx].GetBuffer()))
                        vAngle.z = RwReal(.atof(m_strAngleZDirectional[iIdx].GetBuffer()))

                        UpdateData(False)

                        SetDirectional(iIdx, vAngle)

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

    NtlFieldProp: "sNTL_FIELD_PROP" = None
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    if dGETDOC().GetFieldProp(NtlFieldProp):
        SetAmbient(NtlFieldProp._ClrLightAmbient)
        for i in range(0, 3):
            SetDirectional(i, NtlFieldProp._ClrLightDirectional[i])
            SetDirectional(i, NtlFieldProp._AngLightDirectional[i])
    else:
        rgbafTemp: "RwRGBAReal" = None
        vTemp: "RwV3d" = None
        vTemp.x = 135.0
        vTemp.y = 45.0
        vTemp.z = 0.0
        rgbafTemp.alpha = 0.0
        rgbafTemp.red = 0.0
        rgbafTemp.green = 0.0
        rgbafTemp.blue = 0.0

        SetAmbient(rgbafTemp)
        for i in range(0, 3):
            SetDirectional(i, rgbafTemp)
            SetDirectional(i, vTemp)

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
    # 				DBO_TRACE(FALSE, "CLightPropDlg::OnInitDialog, can't get a field property.");
    # 			}
    #
    # 			SetAmbient(NtlFieldProp._ClrLightAmbient);
    # 			for (int i = 0; i < 3; ++i)
    # 			{
    # 				SetDirectional(i, NtlFieldProp._ClrLightDirectional[i]);
    # 				SetDirectional(i, NtlFieldProp._AngLightDirectional[i]);
    # 			}
    # 		}
    # 		else
    # 		{
    # 			RwRGBAReal	rgbafTemp;
    # 			RwV3d		vTemp;
    # 			vTemp.x			= 135.0f;
    # 			vTemp.y			= 45.0f;
    # 			vTemp.z			= 0.0f;
    # 			rgbafTemp.alpha = 0.0f;
    # 			rgbafTemp.red	= 0.0f;
    # 			rgbafTemp.green = 0.0f;
    # 			rgbafTemp.blue	= 0.0f;
    #
    # 			SetAmbient(rgbafTemp);
    # 			for (int i = 0; i < 3; ++i)
    # 			{
    # 				SetDirectional(i, rgbafTemp);
    # 				SetDirectional(i, vTemp);
    # 			}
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
    # 				DBO_TRACE(FALSE, "CLightPropDlg::OnInitDialog, can't get a field property.");
    # 			}
    #
    # 			SetAmbient(NtlFieldProp._ClrLightAmbient);
    # 			for (int i = 0; i < 3; ++i)
    # 			{
    # 				SetDirectional(i, NtlFieldProp._ClrLightDirectional[i]);
    # 				SetDirectional(i, NtlFieldProp._AngLightDirectional[i]);
    # 			}
    # 		}
    # 		else
    # 		{
    # 			RwRGBAReal	rgbafTemp;
    # 			RwV3d		vTemp;
    # 			vTemp.x = vTemp.y = vTemp.z = rgbafTemp.alpha = rgbafTemp.red = rgbafTemp.green = rgbafTemp.blue = 0.0f;
    #
    # 			SetAmbient(rgbafTemp);
    # 			for (int i = 0; i < 3; ++i)
    # 			{
    # 				SetDirectional(i, rgbafTemp);
    # 				SetDirectional(i, vTemp);
    # 			}
    # 		}
    # 	}

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        GetDlgItem(IDC_EDIT_ANGLE_X_DIRECTIONAL1).EnableWindow(False)
        GetDlgItem(IDC_EDIT_ANGLE_Y_DIRECTIONAL1).EnableWindow(False)
        GetDlgItem(IDC_EDIT_ANGLE_Z_DIRECTIONAL1).EnableWindow(False)

        GetDlgItem(IDC_COLOR_PICKER_DIRECTIONAL2).EnableWindow(False)
        GetDlgItem(IDC_EDIT_COLOR_R_DIRECTIONAL2).EnableWindow(False)
        GetDlgItem(IDC_EDIT_COLOR_G_DIRECTIONAL2).EnableWindow(False)
        GetDlgItem(IDC_EDIT_COLOR_B_DIRECTIONAL2).EnableWindow(False)
        GetDlgItem(IDC_EDIT_ANGLE_X_DIRECTIONAL2).EnableWindow(False)
        GetDlgItem(IDC_EDIT_ANGLE_Y_DIRECTIONAL2).EnableWindow(False)
        GetDlgItem(IDC_EDIT_ANGLE_Z_DIRECTIONAL2).EnableWindow(False)

        GetDlgItem(IDC_COLOR_PICKER_DIRECTIONAL3).EnableWindow(False)
        GetDlgItem(IDC_EDIT_COLOR_R_DIRECTIONAL3).EnableWindow(False)
        GetDlgItem(IDC_EDIT_COLOR_G_DIRECTIONAL3).EnableWindow(False)
        GetDlgItem(IDC_EDIT_COLOR_B_DIRECTIONAL3).EnableWindow(False)
        GetDlgItem(IDC_EDIT_ANGLE_X_DIRECTIONAL3).EnableWindow(False)
        GetDlgItem(IDC_EDIT_ANGLE_Y_DIRECTIONAL3).EnableWindow(False)
        GetDlgItem(IDC_EDIT_ANGLE_Z_DIRECTIONAL3).EnableWindow(False)

        GetDlgItem(IDC_CHECK_DIRECTIONAL2).EnableWindow(False)
        GetDlgItem(IDC_CHECK_DIRECTIONAL3).EnableWindow(False)

    return True

def OnBnClickedOk(self) -> None:
    UpdateData(True)
    if m_btnCheckAmbient.GetCheck():
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightAmbient.alpha = 1.0
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightAmbient.red = RwReal(.atof(m_strColorRAmbient.GetBuffer(0)) / 255.0)
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightAmbient.green = RwReal(.atof(m_strColorGAmbient.GetBuffer(0)) / 255.0)
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightAmbient.blue = RwReal(.atof(m_strColorBAmbient.GetBuffer(0)) / 255.0)
    else:
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightAmbient.alpha = 0.0
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightAmbient.red = 0.0
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightAmbient.green = 0.0
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightAmbient.blue = 0.0

    for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
        if m_btnCheckDirectional[i].GetCheck() and (RwReal(.atof(m_strColorRDirectional[i].GetBuffer(0)) / 255.0) != 0.0 or RwReal(.atof(m_strColorGDirectional[i].GetBuffer(0)) / 255.0) != 0.0 or RwReal(.atof(m_strColorBDirectional[i].GetBuffer(0)) / 255.0) != 0.0):
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightDirectional[i].alpha= 1.0
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightDirectional[i].red = RwReal(.atof(m_strColorRDirectional[i].GetBuffer(0)) / 255.0)
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightDirectional[i].green= RwReal(.atof(m_strColorGDirectional[i].GetBuffer(0)) / 255.0)
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightDirectional[i].blue = RwReal(.atof(m_strColorBDirectional[i].GetBuffer(0)) / 255.0)
            if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
                CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].x = 135.0
                CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].y = 45.0
                CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].z = 0.0
            else:
                CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].x = RwReal(.atof(m_strAngleXDirectional[i].GetBuffer(0)))
                CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].y = RwReal(.atof(m_strAngleYDirectional[i].GetBuffer(0)))
                CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].z = RwReal(.atof(m_strAngleZDirectional[i].GetBuffer(0)))
        else:
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightDirectional[i].alpha= 0.0
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightDirectional[i].red = 0.0
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightDirectional[i].green= 0.0
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._ClrLightDirectional[i].blue = 0.0

            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].x = 135.0
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].y = 45.0
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._AngLightDirectional[i].z = 0.0

    UpdateData(False)

    OnOK()

def SetAmbient(self, rgbafColor) -> None:
    UpdateData(True)

    rgbaColor: "RwRGBA" = None
    RwRGBAFromRwRGBAReal(rgbaColor, rgbafColor)

    m_strColorRAmbient.Format("%d", rgbaColor.red)
    m_strColorGAmbient.Format("%d", rgbaColor.green)
    m_strColorBAmbient.Format("%d", rgbaColor.blue)

    m_btnCheckAmbient.SetCheck((rgbaColor.red != 0 or rgbaColor.green != 0 or rgbaColor.blue != 0))

    m_ColorAmbient = RGB(rgbaColor.red, rgbaColor.green, rgbaColor.blue)

    UpdateData(False)

def SetDirectional(self, iIdx, rgbafColor) -> None:
    UpdateData(True)

    rgbaColor: "RwRGBA" = None
    RwRGBAFromRwRGBAReal(rgbaColor, rgbafColor)

    m_strColorRDirectional[iIdx].Format("%d", rgbaColor.red)
    m_strColorGDirectional[iIdx].Format("%d", rgbaColor.green)
    m_strColorBDirectional[iIdx].Format("%d", rgbaColor.blue)

    m_btnCheckDirectional[iIdx].SetCheck((rgbaColor.red != 0 or rgbaColor.green != 0 or rgbaColor.blue != 0))

    m_ColorDirectional[iIdx] = RGB(rgbaColor.red, rgbaColor.green, rgbaColor.blue)

    UpdateData(False)

def SetDirectional(self, iIdx, vAngle) -> None:
    UpdateData(True)

    m_strAngleXDirectional[iIdx].Format("%.1f", vAngle.x)
    m_strAngleYDirectional[iIdx].Format("%.1f", vAngle.y)
    m_strAngleZDirectional[iIdx].Format("%.1f", vAngle.z)

    UpdateData(False)
