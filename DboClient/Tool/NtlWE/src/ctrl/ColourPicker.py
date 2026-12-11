# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/ColourPicker.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/ColourPicker.cpp` (532 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ColourPicker.cpp : implementation file
#
#
# ColourPicker is a drop-in colour picker control. Check out the
# header file or the accompanying HTML doc file for details.
#
# Written by Chris Maunder (Chris.Maunder@cbr.clw.csiro.au)
# Extended by Alexander Bischofberger (bischofb@informatik.tu-muenchen.de)
# Copyright (c) 1998.
#
# This code may be used in compiled form in any way you desire. This
# file may be redistributed unmodified by any means PROVIDING it is
# not sold for profit without the authors written consent, and
# providing that this notice and the authors name is included. If
# the source code in  this file is used in any commercial application
# then a simple email would be nice.
#
# This file is provided "as is" with no expressed or implied warranty.
# The author accepts no liability if it causes any damage to your
# computer, causes your pet cat to fall ill, increases baldness or
# makes you car start emitting strange noises when you start it up.
#
# Expect bugs.
#
# Please use and enjoy. Please let me know of any bugs/mods/improvements
# that you have found/implemented and I will fix/incorporate them into this
# file.
#

from stdafx import *  # noqa: F403 (it is fine)
from ColourPopup import *  # noqa: F403 (it is fine)
from ColourPicker import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from ......resource import *  # noqa: F403 (it is fine)
from ......ntlwe import *  # noqa: F403 (it is fine)
from ......ntlwedoc import *  # noqa: F403 (it is fine)
from ......ntlwefrm import *  # noqa: F403 (it is fine)
from ......palettewater import *  # noqa: F403 (it is fine)
from ......PaletteShadow import *  # noqa: F403 (it is fine)
from ......PaletteSoftSpot import *  # noqa: F403 (it is fine)
from ......PaletteDecalDlg import *  # noqa: F403 (it is fine)
from ......PaletteWorldLight import *  # noqa: F403 (it is fine)
from ......PaletteLightObject import *  # noqa: F403 (it is fine)
from ......PaletteLightMode import *  # noqa: F403 (it is fine)
from ......PaletteDecalVolumeDlg import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

def DDX_ColourPicker(pDX, nIDC, crColour) -> "void AFXAPI":
    hWndCtrl = pDX.PrepareCtrl(nIDC)
    ASSERT (hWndCtrl != None)

    pColourPicker = CWnd.FromHandle(hWndCtrl)
    if pDX.m_bSaveAndValidate:
        crColour = pColourPicker.GetColour()
    else:  # initializing
        pColourPicker.SetColour(crColour)

#///////////////////////////////////////////////////////////////////////////
# CColourPicker

def __init__(self):
    SetBkColour(0x00000000)  #GetSysColor(COLOR_3DFACE));
    SetTextColour(GetSysColor(COLOR_BTNTEXT))

    m_bTrackSelection = False
    m_nSelectionMode = CP_MODE_BK

    m_bActive = False

    m_bTextColorConvert =True

def __del__(self):
    pass  # TODO(snake): port the rest of this

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        #{{AFX_MSG_MAP(CColourPicker)
        def ON_CONTROL_REFLECT_EX(arg0, arg1):
            def ON_WM_CREATE():
                #}}AFX_MSG_MAP
                def ON_MESSAGE(arg0, arg1):
                    def ON_MESSAGE(arg0, arg1):
                        def ON_MESSAGE(arg0, arg1):
                            def END_MESSAGE_MAP():

                                #///////////////////////////////////////////////////////////////////////////
                                # CColourPicker message handlers

                                def OnSelEndOK(self, lParam, wParam) -> "LRESULT":
                                    crNewColour = lParam
                                    m_bActive = False
                                    SetColour(crNewColour)

                                    pParent = GetParent()
                                    if pParent:
                                        pParent.SendMessage(CPN_CLOSEUP, lParam, GetDlgCtrlID())
                                        pParent.SendMessage(CPN_SELENDOK, lParam, GetDlgCtrlID())

                                    if crNewColour != GetColour():
                                        if pParent:
                                            pParent.SendMessage(CPN_SELCHANGE, lParam, GetDlgCtrlID())

                                    blue = (crNewColour & 0x00ff0000) >> 16
                                    green = (crNewColour & 0x0000ff00) >> 8
                                    red = (crNewColour & 0x000000ff) >> 0

                                    if GetDlgCtrlID() == IDC_DIFFUSE_PICKER:
                                        dGET_CUR_PALETTE() = ePM_DIFFUSE

                                        dGET_WORLD_PARAM().ClrDiffuserPicker = (red << 16) | (green << 8) | (blue)

                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((AfxGetApp())).SetDiffusePickerClr(R, G, B)
                                    elif GetDlgCtrlID() == IDC_FOG_COLOR_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pDoc)).m_FogPropDlg.SetColor(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_SKY_RGB0_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pDoc)).m_SkyPropDlg.SetColor0(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_SKY_RGB1_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pDoc)).m_SkyPropDlg.SetColor1(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_SKY_RGB2_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pDoc)).m_SkyPropDlg.SetColor2(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_VERT_DIFFUSE:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pFrm)).m_pWaterPalette.SetColor(red, green, blue)
                                    # 	else if(GetDlgCtrlID() == IDC_AMBIENT_COLOR_PICKER)
                                    # 	{
                                    # 		CString R, G, B;
                                    # 		R.Format("%d", red);
                                    # 		G.Format("%d", green);
                                    # 		B.Format("%d", blue);
                                    #
                                    # 		((CNtlWEDoc*)(((CNtlWEApp*)(AfxGetApp()))->m_pDoc))->m_LightPropDlg.SetColorAmbient(red, green, blue);
                                    # 	}
                                    # 	else if(GetDlgCtrlID() == IDC_DIRECTIONAL_COLOR_PICKER)
                                    # 	{
                                    # 		CString R, G, B;
                                    # 		R.Format("%d", red);
                                    # 		G.Format("%d", green);
                                    # 		B.Format("%d", blue);
                                    #
                                    # 		((CNtlWEDoc*)(((CNtlWEApp*)(AfxGetApp()))->m_pDoc))->m_LightPropDlg.SetColorDirectional(red, green, blue);
                                    # 	}
                                    elif GetDlgCtrlID() == IDC_COLOR_PICKER_AMBIENT:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        rgba: "RwRGBA" = None
                                        rgba.alpha = 255
                                        rgba.red = RwUInt8(red)
                                        rgba.green = RwUInt8(green)
                                        rgba.blue = RwUInt8(blue)
                                        rgbaf: "RwRGBAReal" = None
                                        RwRGBARealFromRwRGBA(rgbaf, rgba)
                                        ((((AfxGetApp())).m_pDoc)).m_LightPropDlg.SetAmbient(rgbaf)
                                    elif GetDlgCtrlID() == IDC_COLOR_PICKER_DIRECTIONAL1:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        rgba: "RwRGBA" = None
                                        rgba.alpha = 255
                                        rgba.red = RwUInt8(red)
                                        rgba.green = RwUInt8(green)
                                        rgba.blue = RwUInt8(blue)
                                        rgbaf: "RwRGBAReal" = None
                                        RwRGBARealFromRwRGBA(rgbaf, rgba)
                                        ((((AfxGetApp())).m_pDoc)).m_LightPropDlg.SetDirectional(0, rgbaf)
                                    elif GetDlgCtrlID() == IDC_COLOR_PICKER_DIRECTIONAL2:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        rgba: "RwRGBA" = None
                                        rgba.alpha = 255
                                        rgba.red = RwUInt8(red)
                                        rgba.green = RwUInt8(green)
                                        rgba.blue = RwUInt8(blue)
                                        rgbaf: "RwRGBAReal" = None
                                        RwRGBARealFromRwRGBA(rgbaf, rgba)
                                        ((((AfxGetApp())).m_pDoc)).m_LightPropDlg.SetDirectional(1, rgbaf)
                                    elif GetDlgCtrlID() == IDC_COLOR_PICKER_DIRECTIONAL3:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        rgba: "RwRGBA" = None
                                        rgba.alpha = 255
                                        rgba.red = RwUInt8(red)
                                        rgba.green = RwUInt8(green)
                                        rgba.blue = RwUInt8(blue)
                                        rgbaf: "RwRGBAReal" = None
                                        RwRGBARealFromRwRGBA(rgbaf, rgba)
                                        ((((AfxGetApp())).m_pDoc)).m_LightPropDlg.SetDirectional(2, rgbaf)
                                    elif GetDlgCtrlID() == IDC_SL_COLOR_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pDoc)).m_SLPropDlg.SetColor(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_PS_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pFrm)).m_pShadowPalette.SetColor(red, green, blue)
                                    # CZ-SS
                                    # 	else if(GetDlgCtrlID() == IDC_SOFT_PICKER)
                                    # 	{
                                    # 		CString R, G, B;
                                    # 		R.Format("%d", red);
                                    # 		G.Format("%d", green);
                                    # 		B.Format("%d", blue);
                                    #
                                    # 		((CNtlWEFrm*)(((CNtlWEApp*)(AfxGetApp()))->m_pFrm))->m_pSoftSpotPalette->SetColor(red, green, blue);
                                    # 	}
                                    elif GetDlgCtrlID() == IDC_DECAL_COLOR_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pFrm)).m_pDecalPalette.SetColor(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_WORLDLIGHT_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pFrm)).m_pWorldLightPalette.SetColor(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_FIELDCOLOR_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pDoc)).m_FieldColorPropDlg.SetColor(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_LIGHTOBJECT_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pFrm)).m_pLightObjectPalette.SetColor(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_LIGHTMODE_PICKER:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pFrm)).m_pLightModePalette.SetColor(red, green, blue)
                                    elif GetDlgCtrlID() == IDC_PICKER_DECAL_VOLUME:
                                        CString R, G, B
                                        R.Format("%d", red)
                                        G.Format("%d", green)
                                        B.Format("%d", blue)

                                        ((((AfxGetApp())).m_pFrm)).m_pDecalVolumePalette.SetColor(red, green, blue)
                                    return True

def OnSelEndCancel(self, lParam, wParam) -> "LRESULT":
    m_bActive = False
    SetColour(lParam)

    pParent = GetParent()
    if pParent:
        pParent.SendMessage(CPN_CLOSEUP, lParam, GetDlgCtrlID())
        pParent.SendMessage(CPN_SELENDCANCEL, lParam, GetDlgCtrlID())

    return True

def OnSelChange(self, lParam, wParam) -> "LRESULT":
    if m_bTrackSelection:
        SetColour(lParam)

    pParent = GetParent()
    if pParent:
        pParent.SendMessage(CPN_SELCHANGE, lParam, GetDlgCtrlID())

    return True

def OnCreate(self, lpCreateStruct) -> "int":
    if CButton.OnCreate(lpCreateStruct) == -1:
        return -1

    SetWindowSize()  # resize appropriately
    return 0

# On mouse click, create and show a CColourPopup window for colour selection
def OnClicked(self) -> "BOOL":
    if GetDlgCtrlID() == IDC_DIFFUSE_PICKER:
        dGET_CUR_PALETTE() = ePM_DIFFUSE

    m_bActive = True
    rect: "CRect" = None
    GetWindowRect(rect)
    CColourPopup(CPoint(rect.left, rect.bottom), GetColour(), self, 10, _T("More Colors..."))

    pParent = GetParent()
    if pParent:
        pParent.SendMessage(CPN_DROPDOWN, GetColour(), GetDlgCtrlID())

    # Docs say I should return FALSE to stop the parent also getting the message.
    # HA! What a joke.

    return True

def DrawItem(self, lpDrawItemStruct) -> None:
    ASSERT(lpDrawItemStruct)

    pDC = CDC.FromHandle(lpDrawItemStruct.hDC)
    rect = lpDrawItemStruct.rcItem
    state = lpDrawItemStruct.itemState
    dwStyle = GetStyle()
    m_strText: "CString" = None

    CSize Margins(.GetSystemMetrics(SM_CXEDGE), .GetSystemMetrics(SM_CYEDGE))

    # Draw arrow
    if m_bActive:
        state |= ODS_SELECTED
    pDC.DrawFrameControl(m_ArrowRect, DFC_SCROLL, DFCS_SCROLLDOWN | ((state & ODS_SELECTED) ? DFCS_PUSHED : 0) | ((state & ODS_DISABLED) ? DFCS_INACTIVE : 0))

    pDC.DrawEdge(rect, EDGE_SUNKEN, BF_RECT)

    # Must reduce the size of the "client" area of the button due to edge thickness.
    rect.DeflateRect(Margins.cx, Margins.cy)

    # Fill remaining area with colour
    rect.right -= m_ArrowRect.Width()

    CBrush brush((state & ODS_DISABLED)? .GetSysColor(COLOR_3DFACE) : m_crColourBk)
    pOldBrush = pDC.SelectObject(brush)
    pDC.SelectStockObject(NULL_PEN)
    pDC.Rectangle(rect)
    pDC.SelectObject(pOldBrush)

    # Draw the window text (if any)
    GetWindowText(m_strText)

    if m_strText.GetLength():
        pDC.SetBkMode(TRANSPARENT)
        if state & ODS_DISABLED:
            rect.OffsetRect(1,1)
            pDC.SetTextColor(.GetSysColor(COLOR_3DHILIGHT))
            pDC.DrawText(m_strText, rect, DT_CENTER|DT_SINGLELINE|DT_VCENTER)
            rect.OffsetRect(-1,-1)
            pDC.SetTextColor(.GetSysColor(COLOR_3DSHADOW))
            pDC.DrawText(m_strText, rect, DT_CENTER|DT_SINGLELINE|DT_VCENTER)
        else:
            pDC.SetTextColor(m_crColourText)
            pDC.DrawText(m_strText, rect, DT_CENTER|DT_SINGLELINE|DT_VCENTER)

    # Draw focus rect
    if state & ODS_FOCUS:
        rect.DeflateRect(1,1)
        pDC.DrawFocusRect(rect)

#///////////////////////////////////////////////////////////////////////////
# CColourPicker overrides

def PreSubclassWindow(self) -> None:
    ModifyStyle(0, BS_OWNERDRAW)  # Make it owner drawn
    CButton.PreSubclassWindow()
    SetWindowSize()  # resize appropriately

#///////////////////////////////////////////////////////////////////////////
# CColourPicker attributes

def SetBkColour(self, crColourBk) -> None:
    m_crColourBk = crColourBk
    if m_bTextColorConvert:  # 텍스트의 색깔은 배경과 반대로 한다.
        SetTextColour(COLORREF(RGB(255,255,255))-m_crColourBk)
    if IsWindow(m_hWnd):
        RedrawWindow()


def SetTextColour(self, crColourText) -> None:
    m_crColourText = crColourText
    if IsWindow(m_hWnd):
        RedrawWindow()

#///////////////////////////////////////////////////////////////////////////
# CColourPicker implementation

def SetWindowSize(self) -> None:
    # Get size dimensions of edges
    CSize MarginSize(.GetSystemMetrics(SM_CXEDGE), .GetSystemMetrics(SM_CYEDGE))

    # Get size of dropdown arrow
    nArrowWidth = max(.GetSystemMetrics(SM_CXHTHUMB), 5*MarginSize.cx)
    nArrowHeight = max(.GetSystemMetrics(SM_CYVTHUMB), 5*MarginSize.cy)
    CSize ArrowSize(max(nArrowWidth, nArrowHeight), max(nArrowWidth, nArrowHeight))

    #ArrowSize = CSize(40,40); // for testing

    # Get window size
    rect: "CRect" = None
    GetWindowRect(rect)

    pParent = GetParent()
    if pParent:
        pParent.ScreenToClient(rect)

    # Set window size at least as wide as 2 arrows, and as high as arrow + margins
    nWidth = max(rect.Width(), 2*ArrowSize.cx + 2*MarginSize.cx)
    MoveWindow(rect.left, rect.top, nWidth, ArrowSize.cy+2*MarginSize.cy, True)

    # Get the new coords of this window
    GetWindowRect(rect)
    ScreenToClient(rect)

    # Get the rect where the arrow goes, and convert to client coords.
    m_ArrowRect.SetRect(rect.right - ArrowSize.cx - MarginSize.cx, rect.top + MarginSize.cy, rect.right - MarginSize.cx, rect.bottom - MarginSize.cy)
