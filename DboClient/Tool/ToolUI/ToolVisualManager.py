# -*- coding: utf-8 -*-
"""
DboClient/Tool/ToolUI/ToolVisualManager.py

Python module, lovingly hand-ported from `DboClient/Tool/ToolUI/ToolVisualManager.cpp` (376 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ToolVisualManager import *  # noqa: F403 (it is fine)
from UITheme import *  # noqa: F403 (it is fine)

def IMPLEMENT_DYNCREATE(arg0, arg1):

    WHITE = RGB(255, 255, 255)

#/ the global data keeps these as HBRUSH of the system colors: they outlive the manager
s_brShadow: "CBrush" = None
s_brHilite: "CBrush" = None
s_brWindow: "CBrush" = None

def ResetBrush(brush, clr) -> None:
    brush.DeleteObject()
    brush.CreateSolidBrush(clr)

def ResetPen(pen, clr) -> None:
    pen.DeleteObject()
    pen.CreatePen(PS_SOLID, 1, clr)

def __init__(self):
    # the constructor of the base already took the colors from Windows
    OnUpdateSystemColors()

def SetGlobalColors(self) -> None:
    # in the light look the Windows colors stay: the panes and their controls use them too
    if not UITheme.IsDark():
        return

    pal = UITheme.GetPalette()
    pData = GetGlobalData()

    pData.clrBarFace = pData.clrBtnFace = pal.clrBar
    pData.clrBarShadow = pData.clrBtnShadow = pal.clrBorder
    pData.clrBarDkShadow = pData.clrBtnDkShadow = RGB(20, 20, 20)
    pData.clrBarLight = pData.clrBtnLight = pal.clrHover
    pData.clrBarHilite = pData.clrBtnHilite = pal.clrBorder
    pData.clrBarText = pData.clrBtnText = pal.clrText
    pData.clrGrayedText = pal.clrTextDisabled
    pData.clrWindowFrame = pal.clrBorder
    pData.clrHilite = pal.clrAccent
    pData.clrTextHilite = WHITE
    pData.clrBarWindow = pData.clrWindow = pal.clrField
    pData.clrWindowText = pal.clrText
    pData.clrCaptionText = WHITE
    pData.clrMenuText = pal.clrText
    pData.clrActiveCaption = pData.clrActiveCaptionGradient = pal.clrAccent
    pData.clrInactiveCaption = pData.clrInactiveCaptionGradient = pal.clrCaption
    pData.clrInactiveCaptionText = pal.clrTextDim
    pData.clrActiveBorder = pData.clrInactiveBorder = pal.clrBorder
    pData.clrHotLinkNormalText = pData.clrHotLinkHoveredText = RGB(86, 156, 214)

    ResetBrush(s_brShadow, pData.clrBtnShadow)
    ResetBrush(s_brHilite, pData.clrBtnHilite)
    ResetBrush(s_brWindow, pData.clrWindow)
    pData.hbrBtnShadow = s_brShadow.GetSafeHandle()
    pData.hbrBtnHilite = s_brHilite.GetSafeHandle()
    pData.hbrWindow = s_brWindow.GetSafeHandle()

    ResetBrush(pData.brBtnFace, pData.clrBtnFace)
    ResetBrush(pData.brBarFace, pData.clrBarFace)
    ResetBrush(pData.brActiveCaption, pData.clrActiveCaption)
    ResetBrush(pData.brInactiveCaption, pData.clrInactiveCaption)
    ResetBrush(pData.brHilite, pData.clrHilite)
    ResetBrush(pData.brBlack, pData.clrBtnDkShadow)
    ResetBrush(pData.brWindow, pData.clrWindow)
    ResetBrush(pData.brLight, pal.clrHover)
    ResetPen(pData.penHilite, pData.clrHilite)
    ResetPen(pData.penBarFace, pData.clrBarFace)
    ResetPen(pData.penBarShadow, pData.clrBarShadow)

def OnUpdateSystemColors(self) -> None:
    SetGlobalColors()

    CMFCVisualManagerOfficeXP.OnUpdateSystemColors()

    # flat: one color per state, the borders of the highlights in the same color
    pal = UITheme.GetPalette()
    m_clrBarBkgnd = pal.clrBar
    m_clrMenuLight = pal.clrMenu
    m_clrMenuRarelyUsed = pal.clrMenu
    m_clrHighlight = pal.clrHover
    m_clrHighlightDn = pal.clrPressed
    m_clrHighlightChecked = pal.clrChecked
    m_clrMenuItemBorder = pal.clrHover
    m_clrMenuBorder = pal.clrMenuBorder
    m_clrSeparator = pal.clrBorder
    m_clrPaneBorder = pal.clrBorder
    m_clrGripper = pal.clrTextDisabled
    m_clrInactiveTabText = pal.clrTextDim
    m_clrPressedButtonBorder = pal.clrPressed

    ResetBrush(m_brBarBkgnd, m_clrBarBkgnd)
    ResetBrush(m_brMenuRarelyUsed, m_clrMenuRarelyUsed)
    ResetBrush(m_brMenuLight, m_clrMenuLight)
    ResetBrush(m_brHighlight, m_clrHighlight)
    ResetBrush(m_brHighlightDn, m_clrHighlightDn)
    ResetBrush(m_brHighlightChecked, m_clrHighlightChecked)
    ResetBrush(m_brTabBack, pal.clrBar)
    ResetBrush(m_brFloatToolBarBorder, pal.clrBorder)
    ResetPen(m_penSeparator, m_clrSeparator)
    ResetPen(m_penMenuItemBorder, m_clrMenuItemBorder)

    # made again from the gripper color when needed
    m_brGripperHorz.DeleteObject()
    m_brGripperVert.DeleteObject()

    # the arrows, checks and pane buttons MFC draws black
    CMenuImages.SetColor(CMenuImages.ImageBlack, UITheme.IsDark() ? pal.clrText : (COLORREF)-1)

def GetWindowColor(self) -> "COLORREF":
    return UITheme.GetPalette().clrField

def DrawImage(self, pDC, id, rect, bLight, bDisabled) -> None:
    eState = CMenuImages.ImageBlack
    if bDisabled:
        eState = CMenuImages.ImageGray
    elif bLight:
        eState = CMenuImages.ImageWhite

    CMenuImages.Draw(pDC, id, rect, eState)

def OnFillBarBackground(self, pDC, pBar, rectClient, rectClip, bNCArea) -> None:
    # the popup menus keep the image column of the base
    if pBar and pBar.IsKindOf(RUNTIME_CLASS(CMFCPopupMenuBar)):
        CMFCVisualManagerOfficeXP.OnFillBarBackground(pDC, pBar, rectClient, rectClip, bNCArea)
        return

    pal = UITheme.GetPalette()
    if pBar and pBar.IsKindOf(RUNTIME_CLASS(CMFCStatusBar)):
        pDC.FillSolidRect(rectClient, pal.clrAccent)
        return

    pDC.FillSolidRect(rectClient, pal.clrBar)

def OnDrawPaneBorder(self, pDC, pBar, rect) -> None:
    pass  # TODO(snake): port the rest of this
    # no bevels around the bars

def OnDrawMenuBorder(self, pDC, pMenu, rect) -> None:
    clr = UITheme.GetPalette().clrMenuBorder
    pDC.Draw3dRect(rect, clr, clr)
    rect.DeflateRect(1, 1)
    pDC.Draw3dRect(rect, UITheme.GetPalette().clrMenu, UITheme.GetPalette().clrMenu)

def GetHighlightedMenuItemTextColor(self, pButton) -> "COLORREF":
    return UITheme.IsDark() ? WHITE : UITheme.GetPalette().clrText

def GetMenuItemTextColor(self, pButton, bHighlighted, bDisabled) -> "COLORREF":
    if bDisabled:
        return UITheme.GetPalette().clrTextDisabled

    return bHighlighted ? GetHighlightedMenuItemTextColor(pButton) : UITheme.GetPalette().clrText

def GetToolbarButtonTextColor(self, pButton, state) -> "COLORREF":
    if pButton and (pButton.m_nStyle & TBBS_DISABLED):
        return UITheme.GetPalette().clrTextDisabled

    if state == ButtonsIsPressed and UITheme.IsDark():
        return WHITE

    return UITheme.GetPalette().clrText

def OnDrawEditBorder(self, pDC, rect, bDisabled, bIsHighlighted, pButton) -> None:
    pal = UITheme.GetPalette()
    clr = bIsHighlighted ? pal.clrAccent : pal.clrBorder
    pDC.Draw3dRect(rect, clr, clr)

def OnDrawPaneCaption(self, pDC, pBar, bActive, rectCaption, rectButtons) -> "COLORREF":
    pal = UITheme.GetPalette()
    pDC.FillSolidRect(rectCaption, bActive ? pal.clrAccent : pal.clrCaption)
    return bActive ? WHITE : pal.clrTextDim

def OnDrawCaptionButton(self, pDC, pButton, bActive, bHorz, bMaximized, bDisabled, nImageID) -> None:
    pal = UITheme.GetPalette()
    rect = pButton.GetRect()

    if not bDisabled and (pButton.m_bPushed or pButton.m_bFocused or pButton.m_bDroppedDown):
        clrFill = bActive ? pal.clrAccentHover : pal.clrHover
        if pButton.m_bPushed:
            clrFill = bActive ? pal.clrChecked : pal.clrPressed
        pDC.FillSolidRect(rect, clrFill)

    id = nImageID < 0 ? pButton.GetIconID(bHorz, bMaximized) : (CMenuImages.IMAGES_IDS)nImageID

    # white on the accent caption and in the dark look
    DrawImage(pDC, id, rect, bActive or UITheme.IsDark() or pButton.m_bPushed, bDisabled)

def OnFillMiniFrameCaption(self, pDC, rectCaption, pFrameWnd, bActive) -> "COLORREF":
    pal = UITheme.GetPalette()
    pDC.FillSolidRect(rectCaption, bActive ? pal.clrAccent : pal.clrCaption)
    return bActive ? WHITE : pal.clrTextDim

def OnDrawMiniFrameBorder(self, pDC, pFrameWnd, rectBorder, rectBorderSize) -> None:
    pal = UITheme.GetPalette()
    pDC.Draw3dRect(rectBorder, pal.clrBorder, pal.clrBorder)

    nSize = max(max(rectBorderSize.left, rectBorderSize.right), max(rectBorderSize.top, rectBorderSize.bottom))
    for i in range(1, nSize):
        rectBorder.DeflateRect(1, 1)
        pDC.Draw3dRect(rectBorder, pal.clrBar, pal.clrBar)

def OnDrawPaneDivider(self, pDC, pSlider, rect, bAutoHideMode) -> None:
    pal = UITheme.GetPalette()
    pDC.FillSolidRect(rect, pal.clrBar)

    # a line in the middle shows where to drag
    rectLine = rect
    if rect.Width() > rect.Height():
        rectLine.top = rect.CenterPoint().y
        rectLine.bottom = rectLine.top + 1
    else:
        rectLine.left = rect.CenterPoint().x
        rectLine.right = rectLine.left + 1
    pDC.FillSolidRect(rectLine, pal.clrBorder)

def OnEraseTabsArea(self, pDC, rect, pTabWnd) -> None:
    pDC.FillSolidRect(rect, UITheme.GetPalette().clrBar)

def OnDrawTab(self, pDC, rectTab, iTab, bIsActive, pTabWnd) -> None:
    pal = UITheme.GetPalette()

    # the active tab has the color of the pane and a line of the accent on the side away from it
    pDC.FillSolidRect(rectTab, bIsActive ? pal.clrBack : pal.clrBar)
    if bIsActive:
        rectLine = rectTab
        if pTabWnd.GetLocation() == CMFCBaseTabCtrl.LOCATION_BOTTOM:
            rectLine.top = rectLine.bottom - 2
        else:
            rectLine.bottom = rectLine.top + 2
        pDC.FillSolidRect(rectLine, pal.clrAccent)

    OnDrawTabContent(pDC, rectTab, iTab, bIsActive, pTabWnd, GetTabTextColor(pTabWnd, iTab, bIsActive))

def OnDrawTabCloseButton(self, pDC, rect, pTabWnd, bIsHighlighted, bIsPressed, bIsDisabled) -> None:
    pal = UITheme.GetPalette()
    if bIsPressed or bIsHighlighted:
        pDC.FillSolidRect(rect, bIsPressed ? pal.clrPressed : pal.clrHover)

    DrawImage(pDC, CMenuImages.IdClose, rect, UITheme.IsDark() or bIsPressed, bIsDisabled)

def GetTabTextColor(self, pTabWnd, iTab, bIsActive) -> "COLORREF":
    pal = UITheme.GetPalette()
    return bIsActive ? pal.clrText : pal.clrTextDim

def OnDrawStatusBarPaneBorder(self, pDC, pBar, rectPane, uiID, nStyle) -> None:
    pass  # TODO(snake): port the rest of this

def GetStatusBarPaneTextColor(self, pStatusBar, pPane) -> "COLORREF":
    if pPane and pPane.clrText != (COLORREF)-1:
        return pPane.clrText

    return WHITE

def OnDrawStatusBarSizeBox(self, pDC, pStatBar, rectSizeBox) -> None:
    pass  # TODO(snake): port the rest of this
    # the frame border resizes the window

def OnFillAutoHideButtonBackground(self, pDC, rect, pButton) -> None:
    pDC.FillSolidRect(rect, UITheme.GetPalette().clrBar)

def OnDrawAutoHideButtonBorder(self, pDC, rectBounds, rectBorderSize, pButton) -> None:
    # a thin line along the pinned pane
    rectLine = rectBounds
    rectLine.top = rectLine.bottom - 2
    pDC.FillSolidRect(rectLine, UITheme.GetPalette().clrBorder)

def GetAutoHideButtonTextColor(self, pButton) -> "COLORREF":
    return UITheme.GetPalette().clrText

def GetPropertyGridGroupColor(self, pPropList) -> "COLORREF":
    return UITheme.GetPalette().clrGroup

def GetPropertyGridGroupTextColor(self, pPropList) -> "COLORREF":
    return UITheme.GetPalette().clrText

def GetSmartDockingBaseGuideColors(self, clrBaseGroupBackground, clrBaseGroupBorder) -> None:
    clrBaseGroupBackground = UITheme.GetPalette().clrBar
    clrBaseGroupBorder = UITheme.GetPalette().clrAccent

def IMPLEMENT_SERIAL(arg0, arg1):

    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __init__(self, uiID, iImage, dwStyle, iWidth):
    super().__init__()  # was a C++ initializer list: CMFCToolBarEditBoxButton(uiID, iImage, dwStyle, iWidth)

def OnCtlColor(self, pDC, nCtlColor) -> "HBRUSH":
    static CBrush s_brWhite(RGB(255, 255, 255))

    pDC.SetTextColor(RGB(20, 20, 20))
    pDC.SetBkColor(RGB(255, 255, 255))
    return s_brWhite.GetSafeHandle()
