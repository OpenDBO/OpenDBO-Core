# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/BtnST.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/BtnST.cpp` (892 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BtnST import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CButtonST

def __init__(self):
    m_MouseOnButton = False

    m_hIconIn = None
    m_hIconOut = None
    m_cxIcon = 0
    m_cyIcon = 0
    m_hCursor = None

    # Default type is "flat" button
    m_bIsFlat = True

    # By default draw border in "flat" button
    m_bDrawBorder = True

    # By default icon is aligned horizontally
    m_nAlign = ST_ALIGN_HORIZ

    # By default show the text button
    m_bShowText = True

    # By default, for "flat" button, don't draw the focus rect
    m_bDrawFlatFocus = False

    # By default the button is not the default button
    m_bIsDefault = False

    SetDefaultInactiveBgColor()
    SetDefaultInactiveFgColor()
    SetDefaultActiveBgColor()
    SetDefaultActiveFgColor()

    # No tooltip created
    m_ToolTip.m_hWnd = None
    m_ToolTipString = _T("")

    # Do not draw as a transparent button
    m_bDrawTransparent = False
    m_pbmpOldBk = None

    Selected = False
# End of CButtonST


def __del__(self):
    # Restore old bitmap (if any)
    if m_dcBk.m_hDC != None and m_pbmpOldBk != None:
        m_dcBk.SelectObject(m_pbmpOldBk)

    # Destroy the icons (if any)
    # Note: the following two lines MUST be here! even if
    # BoundChecker says they are unnecessary!
    if m_hIconIn != None:
        .DestroyIcon(m_hIconIn)
    if m_hIconOut != None:
        .DestroyIcon(m_hIconOut)
    # Destroy the cursor (if any)
    if m_hCursor != None:
        .DestroyCursor(m_hCursor)
# End of ~CButtonST


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CButtonST)
    def ON_WM_CAPTURECHANGED():
        def ON_WM_SETCURSOR():
            def ON_WM_KILLFOCUS():
                def ON_WM_MOUSEMOVE():
                    def ON_WM_CTLCOLOR_REFLECT():
                        def ON_WM_SYSCOLORCHANGE():
                            #}}AFX_MSG_MAP
                            def END_MESSAGE_MAP():


                                def SetIcon(self, nIconInId, nIconOutId) -> None:
                                    hIconIn: "HICON" = None
                                    hIconOut: "HICON" = None
                                    hInstResource = AfxFindResourceHandle(MAKEINTRESOURCE(nIconInId), RT_GROUP_ICON)

                                    # Set icon when the mouse is IN the button
                                    hIconIn = (HICON).LoadImage(hInstResource/*AfxGetApp().m_hInstance*/, MAKEINTRESOURCE(nIconInId), IMAGE_ICON, 0, 0, 0)
                                    # Set icon when the mouse is OUT the button
                                    hIconOut = (nIconOutId == None) ? None : (HICON).LoadImage(hInstResource/*AfxGetApp().m_hInstance*/, MAKEINTRESOURCE(nIconOutId), IMAGE_ICON, 0, 0, 0)

                                    SetIcon(hIconIn, hIconOut)
                                    #
                                    # // Note: the following two lines MUST be here! even if
                                    # // BoundChecker says they are unnecessary!
                                    # if (m_hIconIn != NULL) ::DestroyIcon(m_hIconIn);
                                    # if (m_hIconOut != NULL) ::DestroyIcon(m_hIconOut);
                                    #
                                    # // Set icon when the mouse is IN the button
                                    # m_hIconIn = (HICON)::LoadImage(hInstResource, MAKEINTRESOURCE(nIconInId), IMAGE_ICON, 0, 0, 0);
                                    # // Set icon when the mouse is OUT the button
                                    # m_hIconOut = (nIconOutId == NULL) ? m_hIconIn : (HICON)::LoadImage(hInstResource, MAKEINTRESOURCE(nIconOutId), IMAGE_ICON, 0, 0, 0);
                                    #
                                    # ICONINFO ii;
                                    #
                                    # // Get icon dimension
                                    # ZeroMemory(&ii, sizeof(ICONINFO));
                                    # ::GetIconInfo(m_hIconIn, &ii);
                                    #
                                    # m_cxIcon = (BYTE)(ii.xHotspot * 2);
                                    # m_cyIcon = (BYTE)(ii.yHotspot * 2);
                                    # ::DeleteObject(ii.hbmMask);
                                    # ::DeleteObject(ii.hbmColor);
                                    #
                                    # RedrawWindow();
# End of SetIcon

def setBtnImage(self, uPopBitmapID, uPushBitmapID) -> None:
    pDC = GetDC()

    POP_BTNIMAGE.Create( pDC, uPopBitmapID )

    if uPushBitmapID:
        PUSH_BTNIMAGE.Create( pDC, uPushBitmapID )

    ReleaseDC( pDC )

def SetIcon(self, hIconIn, hIconOut) -> None:
    # Note: the following two lines MUST be here! even if
    # BoundChecker says they are unnecessary!
    if m_hIconIn != None:
        .DestroyIcon(m_hIconIn)
    if m_hIconOut != None:
        .DestroyIcon(m_hIconOut)

    # Set icon when the mouse is IN the button
    m_hIconIn = hIconIn
    # Set icon when the mouse is OUT the button
    m_hIconOut = (hIconOut == None) ? m_hIconIn : hIconOut

    ii: "ICONINFO" = None

    # Get icon dimension
    ZeroMemory(ii, len(ICONINFO))
    .GetIconInfo(m_hIconIn, ii)

    m_cxIcon = (ii.xHotspot * 2)
    m_cyIcon = (ii.yHotspot * 2)
    .DeleteObject(ii.hbmMask)
    .DeleteObject(ii.hbmColor)

    RedrawWindow()
# End of SetIcon

def SetBtnCursor(self, nCursorId) -> "BOOL":
    hInstResource: "HINSTANCE" = None
    # Destroy any previous cursor
    if m_hCursor != None:
        .DestroyCursor(m_hCursor)
    m_hCursor = None

    # If we want a cursor
    if nCursorId != -1:
        hInstResource = AfxFindResourceHandle(MAKEINTRESOURCE(nCursorId), RT_GROUP_CURSOR)
        # Load icon resource
        m_hCursor = (HCURSOR).LoadImage(hInstResource/*AfxGetApp().m_hInstance*/, MAKEINTRESOURCE(nCursorId), IMAGE_CURSOR, 0, 0, 0)
        # If something wrong then return FALSE
        if m_hCursor == None:
            return False

    return True
# End of SetBtnCursor


def SetFlat(self, bState) -> None:
    m_bIsFlat = bState
    Invalidate()
# End of SetFlat


def GetFlat(self) -> "BOOL":
    return m_bIsFlat
# End of GetFlat


def SetAlign(self, nAlign) -> None:
    match nAlign:
        case ST_ALIGN_HORIZ:
            m_nAlign = ST_ALIGN_HORIZ
        break
        case ST_ALIGN_HORIZ_RIGHT:
            m_nAlign = ST_ALIGN_HORIZ_RIGHT
        break
        case ST_ALIGN_VERT:
            m_nAlign = ST_ALIGN_VERT
        break
    Invalidate()
# End of SetAlign


def GetAlign(self) -> "int":
    return m_nAlign
# End of GetAlign


def DrawBorder(self, bEnable) -> None:
    m_bDrawBorder = bEnable
# End of DrawBorder


def GetVersionC(self) -> "char":
    return "2.6"
# End of GetVersionC


def GetVersionI(self) -> "short":
    return 26  # Divide by 10 to get actual version
# End of GetVersionI


def SetShowText(self, bShow) -> None:
    m_bShowText = bShow
    Invalidate()
# End of SetShowText


def GetShowText(self) -> "BOOL":
    return m_bShowText
# End of GetShowText


def OnMouseMove(self, nFlags, point) -> None:
    pWnd: "CWnd" = None  # Finestra attiva
    pParent: "CWnd" = None  # Finestra che contiene il bottone

    CButton.OnMouseMove(nFlags, point)

    # If the mouse enter the button with the left button pressed
    # then do nothing
    if nFlags & MK_LBUTTON and m_MouseOnButton == False:
        return

    # If our button is not flat then do nothing
    if m_bIsFlat == False:
        return

    pWnd = GetActiveWindow()
    pParent = GetOwner()

    if (GetCapture() != self) and ( #ifndef ST_LIKEIE pWnd != None and #endif pParent != None):
        m_MouseOnButton = True
        #SetFocus();	// Thanks Ralph!
        SetCapture()
        Invalidate()
    else:
        #
        # CRect rc;
        # GetClientRect(&rc);
        # if (!rc.PtInRect(point))
        # {

        p2 = point
        ClientToScreen(p2)
        wndUnderMouse = WindowFromPoint(p2)
        #		if (wndUnderMouse != this)
        if wndUnderMouse and wndUnderMouse.m_hWnd != self.m_hWnd:
            # Redraw only if mouse goes out
            if m_MouseOnButton:
                m_MouseOnButton = False
                Invalidate()
            # If user is NOT pressing left button then release capture!
            if not (nFlags & MK_LBUTTON):
                ReleaseCapture()
# End of OnMouseMove


def OnKillFocus(self, pNewWnd) -> None:
    CButton.OnKillFocus(pNewWnd)

    # If our button is not flat then do nothing
    if m_bIsFlat == False:
        return

    if m_MouseOnButton:
        m_MouseOnButton = False
        Invalidate()
# End of OnKillFocus


def OnCaptureChanged(self, pWnd) -> None:
    if m_MouseOnButton == True:
        ReleaseCapture()
        Invalidate()

    # Call base message handler
    CButton.OnCaptureChanged(pWnd)
# End of OnCaptureChanged


def DrawItem(self, lpDIS) -> None:
    # #ifdef ST_USE_MEMDC
    pdrawDC = CDC.FromHandle(lpDIS.hDC)
    CBtnMemDC memDC(pdrawDC)
    pDC = &memDC
    # #else
    pDC = CDC.FromHandle(lpDIS.hDC)
    # #endif

    pOldPen: "CPen" = None
    bIsPressed = (lpDIS.itemState & ODS_SELECTED)
    bIsFocused = (lpDIS.itemState & ODS_FOCUS)
    bIsDisabled = (lpDIS.itemState & ODS_DISABLED)

    itemRect = lpDIS.rcItem

    pDC.SetBkMode(TRANSPARENT)

    if m_bIsFlat == False:
        if bIsFocused or (GetDefault() == True):
            CBrush br(RGB(0,0,0))
            pDC.FrameRect(itemRect, br)
            itemRect.DeflateRect(1, 1)

    # Prepare draw... paint button's area with background color
    bgColor: "COLORREF" = None
    if (m_MouseOnButton == True) or (bIsPressed):
        bgColor = GetActiveBgColor()
    else:
        bgColor = GetInactiveBgColor()

    CBrush br(bgColor)
    # Draw transparent?
    if m_bDrawTransparent == True:
        PaintBk(pDC)
        #//////pDC->FillRect(&itemRect, &br)
    else:
        pDC.FillRect(itemRect, br)

    if self.Selected:
        if self.PUSH_BTNIMAGE.m_Bitmap != None:
            self.PUSH_BTNIMAGE.PasteToDC( pDC, 1,1 )
        elif self.POP_BTNIMAGE.m_Bitmap:
            self.POP_BTNIMAGE.PasteToDC( pDC, 1,1 )
    else:
        if self.POP_BTNIMAGE.m_Bitmap:
            self.POP_BTNIMAGE.PasteToDC( pDC, 1,1 )

    # Disegno lo sfondo del bottone
    #CBrush br(GetSysColor(COLOR_BTNFACE));
    #pDC->FillRect(&itemRect, &br);

    # Draw pressed button
    if bIsPressed:
        if m_bIsFlat == True:
            if m_bDrawBorder == True:
                pDC.Draw3dRect(itemRect, .GetSysColor(COLOR_BTNSHADOW), .GetSysColor(COLOR_BTNHILIGHT))
        else:
            CBrush brBtnShadow(GetSysColor(COLOR_BTNSHADOW))
            pDC.FrameRect(itemRect, brBtnShadow)
    else:  # ...else draw non pressed button
        if m_bIsFlat == True:
            if m_MouseOnButton == True and m_bDrawBorder == True:
                pDC.Draw3dRect(itemRect, .GetSysColor(COLOR_BTNHILIGHT), .GetSysColor(COLOR_BTNSHADOW))
                #
                # // Disegno i bordi a sinistra e in alto
                # // White line
                # pOldPen = pDC->SelectObject(&penBtnHiLight);
                # pDC->MoveTo(itemRect.left, itemRect.bottom-1);
                # pDC->LineTo(itemRect.left, itemRect.top);
                # pDC->LineTo(itemRect.right, itemRect.top);
                # // Disegno i bordi a destra e in basso
                # // Dark gray line
                # pDC->SelectObject(penBtnShadow);
                # pDC->MoveTo(itemRect.left, itemRect.bottom-1);
                # pDC->LineTo(itemRect.right-1, itemRect.bottom-1);
                # pDC->LineTo(itemRect.right-1, itemRect.top-1);
                # //
                # pDC->SelectObject(pOldPen);
        else:
            CPen penBtnHiLight(PS_SOLID, 0, GetSysColor(COLOR_BTNHILIGHT))  # White
            CPen pen3DLight(PS_SOLID, 0, GetSysColor(COLOR_3DLIGHT))  # Light gray
            CPen penBtnShadow(PS_SOLID, 0, GetSysColor(COLOR_BTNSHADOW))  # Dark gray
            CPen pen3DDKShadow(PS_SOLID, 0, GetSysColor(COLOR_3DDKSHADOW))  # Black

            # Disegno i bordi a sinistra e in alto
            # White line
            pOldPen = pDC.SelectObject(penBtnHiLight)
            pDC.MoveTo(itemRect.left, itemRect.bottom-1)
            pDC.LineTo(itemRect.left, itemRect.top)
            pDC.LineTo(itemRect.right, itemRect.top)
            # Light gray line
            pDC.SelectObject(pen3DLight)
            pDC.MoveTo(itemRect.left+1, itemRect.bottom-1)
            pDC.LineTo(itemRect.left+1, itemRect.top+1)
            pDC.LineTo(itemRect.right, itemRect.top+1)
            # Disegno i bordi a destra e in basso
            # Black line
            pDC.SelectObject(pen3DDKShadow)
            pDC.MoveTo(itemRect.left, itemRect.bottom-1)
            pDC.LineTo(itemRect.right-1, itemRect.bottom-1)
            pDC.LineTo(itemRect.right-1, itemRect.top-1)
            # Dark gray line
            pDC.SelectObject(penBtnShadow)
            pDC.MoveTo(itemRect.left+1, itemRect.bottom-2)
            pDC.LineTo(itemRect.right-2, itemRect.bottom-2)
            pDC.LineTo(itemRect.right-2, itemRect.top)
            #
            pDC.SelectObject(pOldPen)

    # Read the button's title
    sTitle: "CString" = None
    GetWindowText(sTitle)

    # If we don't want the title displayed
    if m_bShowText == False:
        sTitle.Empty()

    captionRect = lpDIS.rcItem

    # Draw the icon
    if m_hIconIn != None:
        DrawTheIcon(pDC, sTitle, lpDIS.rcItem, captionRect, bIsPressed, bIsDisabled)

    # Write the button title (if any)
    if sTitle.IsEmpty() == False:
        # Disegno la caption del bottone
        # Se il bottone e' premuto muovo la captionRect di conseguenza
        if bIsPressed:
            captionRect.OffsetRect(1, 1)

        # ONLY FOR DEBUG
        # Evidenzia il rettangolo in cui verra' centrata la caption
        #CBrush brBtnShadow(RGB(255, 0, 0));
        #pDC->FrameRect(&captionRect, &brBtnShadow);

        # #ifdef ST_USE_MEMDC
        # Get dialog's font
        pCurrentFont = GetFont()
        pOldFont = pDC.SelectObject(pCurrentFont)
        # #endif
        if (m_MouseOnButton == True) or (bIsPressed):
            pDC.SetTextColor(GetActiveFgColor())
            pDC.SetBkColor(GetActiveBgColor())
        else:
            pDC.SetTextColor(GetInactiveFgColor())
            pDC.SetBkColor(GetInactiveBgColor())
        # Center text
        centerRect = captionRect
        pDC.DrawText(sTitle, -1, captionRect, DT_SINGLELINE|DT_CALCRECT)
        captionRect.OffsetRect((centerRect.Width() - captionRect.Width())/2, (centerRect.Height() - captionRect.Height())/2)
        # RFU
        # captionRect.OffsetRect(0, (centerRect.Height() - captionRect.Height())/2);
        # captionRect.OffsetRect((centerRect.Width() - captionRect.Width())-4, (centerRect.Height() - captionRect.Height())/2);

        pDC.SetBkMode(TRANSPARENT)
        pDC.DrawState(captionRect.TopLeft(), captionRect.Size(), sTitle, (bIsDisabled ? DSS_DISABLED : DSS_NORMAL), True, 0, None)
        # #ifdef ST_USE_MEMDC
        pDC.SelectObject(pOldFont)
        # #endif

    if m_bIsFlat == False or (m_bIsFlat == True and m_bDrawFlatFocus == True):
        # Draw the focus rect
        if bIsFocused:
            focusRect = itemRect
            focusRect.DeflateRect(3, 3)
            pDC.DrawFocusRect(focusRect)

    if self.Selected and not self.PUSH_BTNIMAGE.m_Bitmap:
        pDC.Draw3dRect(itemRect, .GetSysColor(COLOR_BTNHILIGHT),.GetSysColor(COLOR_BTNSHADOW) )

# End of DrawItem


def DrawTheIcon(self, pDC, title, rcItem, captionRect, IsPressed, IsDisabled) -> None:
    iconRect = rcItem
    btnRect: "CRect" = None

    match m_nAlign:
        case ST_ALIGN_HORIZ:
            if title.IsEmpty():
                # Center the icon horizontally
                iconRect.left += ((iconRect.Width() - m_cxIcon)/2)
        else:
            # L'icona deve vedersi subito dentro il focus rect
            iconRect.left += 3
            captionRect.left += m_cxIcon + 3
        # Center the icon vertically
        iconRect.top += ((iconRect.Height() - m_cyIcon)/2)
        break
        case ST_ALIGN_HORIZ_RIGHT:
            GetClientRect(btnRect)
        if title.IsEmpty():
            # Center the icon horizontally
            iconRect.left += ((iconRect.Width() - m_cxIcon)/2)
        else:
            # L'icona deve vedersi subito dentro il focus rect
            captionRect.right = captionRect.Width() - m_cxIcon - 3
            captionRect.left = 3
            iconRect.left = btnRect.right - m_cxIcon - 3
            # Center the icon vertically
            iconRect.top += ((iconRect.Height() - m_cyIcon)/2)
        break
        case ST_ALIGN_VERT:
            # Center the icon horizontally
            iconRect.left += ((iconRect.Width() - m_cxIcon)/2)
        if title.IsEmpty():
            # Center the icon vertically
            iconRect.top += ((iconRect.Height() - m_cyIcon)/2)
        else:
            captionRect.top += m_cyIcon
        break

    # If button is pressed then press the icon also
    if IsPressed:
        iconRect.OffsetRect(1, 1)
    # Ole'!
    pDC.DrawState( iconRect.TopLeft(), iconRect.Size(), (m_MouseOnButton == True or IsPressed) ? m_hIconIn : m_hIconOut, (IsDisabled ? DSS_DISABLED : DSS_NORMAL), None)
# End of DrawTheIcon


def PreSubclassWindow(self) -> None:
    nBS: "UINT" = None

    nBS = GetButtonStyle()

    # Check if this is the default button
    if nBS & BS_DEFPUSHBUTTON:
        m_bIsDefault = True

    # Add BS_OWNERDRAW style
    SetButtonStyle(nBS | BS_OWNERDRAW)

    CButton.PreSubclassWindow()
# End of PreSubclassWindow


def PreTranslateMessage(self, pMsg) -> "BOOL":
    InitToolTip()
    m_ToolTip.RelayEvent(pMsg)

    return CButton.PreTranslateMessage(pMsg)
# End of PreTranslateMessage


def DefWindowProc(self, message, wParam, lParam) -> "LRESULT":
    if message == WM_LBUTTONDBLCLK:
        message = WM_LBUTTONDOWN
    return CButton.DefWindowProc(message, wParam, lParam)
# End of DefWindowProc


def SetDefaultInactiveBgColor(self, bRepaint) -> None:
    m_crInactiveBg = .GetSysColor(COLOR_BTNFACE)
    if bRepaint == True:
        Invalidate()
# End of SetDefaultInactiveBgColor


def SetInactiveBgColor(self, crNew, bRepaint) -> None:
    m_crInactiveBg = crNew
    if bRepaint == True:
        Invalidate()
# End of SetInactiveBgColor


def GetInactiveBgColor(self) -> "COLORREF":
    return m_crInactiveBg
# End of GetInactiveBgColor


def SetDefaultInactiveFgColor(self, bRepaint) -> None:
    m_crInactiveFg = .GetSysColor(COLOR_BTNTEXT)
    if bRepaint == True:
        Invalidate()
# End of SetDefaultInactiveFgColor


def SetInactiveFgColor(self, crNew, bRepaint) -> None:
    m_crInactiveFg = crNew
    if bRepaint == True:
        Invalidate()
# End of SetInactiveFgColor


def GetInactiveFgColor(self) -> "COLORREF":
    return m_crInactiveFg
# End of GetInactiveFgColor


def SetDefaultActiveBgColor(self, bRepaint) -> None:
    m_crActiveBg = .GetSysColor(COLOR_BTNFACE)
    if bRepaint == True:
        Invalidate()
# End of SetDefaultActiveBgColor


def SetActiveBgColor(self, crNew, bRepaint) -> None:
    m_crActiveBg = crNew
    if bRepaint == True:
        Invalidate()
# End of SetActiveBgColor


def GetActiveBgColor(self) -> "COLORREF":
    return m_crActiveBg
# End of GetActiveBgColor


def SetDefaultActiveFgColor(self, bRepaint) -> None:
    m_crActiveFg = .GetSysColor(COLOR_BTNTEXT)
    if bRepaint == True:
        Invalidate()
# End of SetDefaultActiveFgColor


def SetActiveFgColor(self, crNew, bRepaint) -> None:
    m_crActiveFg = crNew
    if bRepaint == True:
        Invalidate()
# End of SetActiveFgColor


def GetActiveFgColor(self) -> "COLORREF":
    return m_crActiveFg
# End of GetActiveFgColor


def SetFlatFocus(self, bDrawFlatFocus, bRepaint) -> None:
    m_bDrawFlatFocus = bDrawFlatFocus

    # Repaint the button
    if bRepaint == True:
        Invalidate()
# End of SetFlatFocus


def GetFlatFocus(self) -> "BOOL":
    return m_bDrawFlatFocus
# End of GetFlatFocus


def OnSetCursor(self, pWnd, nHitTest, message) -> "BOOL":
    # If a cursor was specified then use it!
    if m_hCursor != None:
        .SetCursor(m_hCursor)
        return True

    return CButton.OnSetCursor(pWnd, nHitTest, message)
# End of OnSetCursor


def SetTooltipText(self, spText, bActivate) -> None:
    # We cannot accept NULL pointer
    if spText == None:
        return

    # Initialize ToolTip
    InitToolTip()

    # If there is no tooltip defined then add it
    if m_ToolTip.GetToolCount() == 0:
        rectBtn: "CRect" = None
        GetClientRect(rectBtn)
        m_ToolTip.AddTool(self, (LPCTSTR)*spText, rectBtn, 1)

    m_ToolTipString = *spText

    # Set text for tooltip
    m_ToolTip.UpdateTipText((LPCTSTR)*spText, self, 1)
    m_ToolTip.Activate(bActivate)
# End of SetTooltipText


def GetTooltipText(self, spText) -> None:
    (*spText) = m_ToolTipString


def SetTooltipText(self, nId, bActivate) -> None:
    sText: "CString" = None

    # load string resource
    sText.LoadString(nId)
    # If string resource is not empty
    if sText.IsEmpty() == False:
        SetTooltipText(sText, bActivate)
# End of SetTooltipText


def ActivateTooltip(self, bActivate) -> None:
    # If there is no tooltip then do nothing
    if m_ToolTip.GetToolCount() == 0:
        return

    # Activate tooltip
    m_ToolTip.Activate(bActivate)
# End of EnableTooltip


def GetDefault(self) -> "BOOL":
    return m_bIsDefault
# End of GetDefault


def DrawTransparent(self, bRepaint) -> None:
    m_bDrawTransparent = True

    # Restore old bitmap (if any)
    if m_dcBk.m_hDC != None and m_pbmpOldBk != None:
        m_dcBk.SelectObject(m_pbmpOldBk)

    m_bmpBk.Detach()
    m_dcBk.Detach()

    # Repaint the button
    if bRepaint == True:
        Invalidate()
# End of DrawTransparent


def InitToolTip(self) -> None:
    if m_ToolTip.m_hWnd == None:
        # Create ToolTip control
        m_ToolTip.Create(self)
        # Create inactive
        m_ToolTip.Activate(False)
        #m_ToolTip.SetDelayTime( 100 );
# End of InitToolTip


def PaintBk(self, pDC) -> None:
    CClientDC clDC(GetParent())
    rect: "CRect" = None
    rect1: "CRect" = None

    GetClientRect(rect)

    GetWindowRect(rect1)
    GetParent().ScreenToClient(rect1)

    if m_dcBk.m_hDC == None:
        m_dcBk.CreateCompatibleDC(clDC)
        m_bmpBk.CreateCompatibleBitmap(clDC, rect.Width(), rect.Height())
        m_pbmpOldBk = m_dcBk.SelectObject(m_bmpBk)
        m_dcBk.BitBlt(0, 0, rect.Width(), rect.Height(), clDC, rect1.left, rect1.top, SRCCOPY)

    pDC.BitBlt(0, 0, rect.Width(), rect.Height(), m_dcBk, 0, 0, SRCCOPY)
# End of PaintBk


def CtlColor(self, pDC, nCtlColor) -> "HBRUSH":
    return (HBRUSH).GetStockObject(NULL_BRUSH)
# End of CtlColor


def OnSysColorChange(self) -> None:
    CButton.OnSysColorChange()

    m_dcBk.DeleteDC()
    m_bmpBk.DeleteObject()
# End of OnSysColorChange


# #undef ST_USE_MEMDC
# #undef ST_LIKEIE
