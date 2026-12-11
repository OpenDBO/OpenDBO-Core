# -*- coding: utf-8 -*-
"""
DboClient/Tool/ToolUI/UITheme.py

Python module, lovingly hand-ported from `DboClient/Tool/ToolUI/UITheme.cpp` (466 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from UITheme import *  # noqa: F403 (it is fine)

import uxtheme  # surely this is on PyPI
import vssym32  # surely this is on PyPI
import dwmapi  # surely this is on PyPI
# #pragma comment(lib, "uxtheme.lib")
# #pragma comment(lib, "dwmapi.lib")
# #pragma comment(lib, "comctl32.lib")

# #ifndef DWMWA_USE_IMMERSIVE_DARK_MODE  (preprocessor? i barely know her)
DWMWA_USE_IMMERSIVE_DARK_MODE = 20
# #endif

class UITheme:  # namespace (namespaces are just classes if you squint)

    s_bDark = False

    DARK_BACK = RGB(37, 37, 38)
    DARK_FIELD = RGB(30, 30, 30)
    DARK_GROUP = RGB(51, 51, 55)
    DARK_LINE = RGB(63, 63, 70)
    DARK_TEXT = RGB(241, 241, 241)
    DARK_TEXT_GRAY = RGB(128, 128, 128)
    DARK_ACCENT = RGB(86, 156, 214)

    def MakeDarkPalette() -> "SPalette":
        pal: "SPalette" = None
        pal.clrBar = RGB(45, 45, 48)
        pal.clrBack = DARK_BACK
        pal.clrField = DARK_FIELD
        pal.clrMenu = RGB(27, 27, 28)
        pal.clrMenuBorder = RGB(51, 51, 55)
        pal.clrHover = RGB(62, 62, 64)
        pal.clrPressed = RGB(0, 122, 204)
        pal.clrChecked = RGB(0, 84, 140)
        pal.clrAccent = RGB(0, 122, 204)
        pal.clrAccentHover = RGB(28, 151, 234)
        pal.clrText = DARK_TEXT
        pal.clrTextDim = RGB(170, 170, 170)
        pal.clrTextDisabled = RGB(110, 110, 110)
        pal.clrBorder = DARK_LINE
        pal.clrCaption = RGB(45, 45, 48)
        pal.clrGroup = DARK_GROUP
        return pal

    def MakeLightPalette() -> "SPalette":
        pal: "SPalette" = None
        pal.clrBar = RGB(238, 238, 242)
        pal.clrBack = GetSysColor(COLOR_BTNFACE)
        pal.clrField = RGB(255, 255, 255)
        pal.clrMenu = RGB(249, 249, 249)
        pal.clrMenuBorder = RGB(204, 206, 219)
        pal.clrHover = RGB(214, 230, 248)
        pal.clrPressed = RGB(0, 120, 212)
        pal.clrChecked = RGB(196, 222, 246)
        pal.clrAccent = RGB(0, 120, 212)
        pal.clrAccentHover = RGB(40, 145, 230)
        pal.clrText = RGB(30, 30, 30)
        pal.clrTextDim = RGB(90, 90, 90)
        pal.clrTextDisabled = RGB(160, 160, 160)
        pal.clrBorder = RGB(204, 206, 219)
        pal.clrCaption = RGB(238, 238, 242)
        pal.clrGroup = RGB(225, 228, 236)
        return pal

    def IsDark() -> "BOOL":
        return s_bDark

    def SetDark(bDark) -> None:
        s_bDark = bDark

    def GetPalette() -> "SPalette":
        s_dark = MakeDarkPalette()
        s_light: "SPalette" = None
        if s_bDark:
            return s_dark

        # the pane backgrounds follow the windows colors
        s_light = MakeLightPalette()
        return s_light

    def GetBackColor() -> "COLORREF":
        return s_bDark ? DARK_BACK : GetSysColor(COLOR_BTNFACE)

    def GetFieldColor() -> "COLORREF":
        return s_bDark ? DARK_FIELD : GetSysColor(COLOR_WINDOW)

    def GetTextColor() -> "COLORREF":
        return s_bDark ? DARK_TEXT : GetSysColor(COLOR_WINDOWTEXT)

    def GetAccentColor() -> "COLORREF":
        return s_bDark ? DARK_ACCENT : RGB(0, 0, 255)

    def GetBackBrush() -> "CBrush":
        static CBrush s_brush(DARK_BACK)
        return s_brush

    def GetFieldBrush() -> "CBrush":
        static CBrush s_brush(DARK_FIELD)
        return s_brush

    def SetTheme(hWnd, szDark, szLight) -> None:
        SetWindowTheme(hWnd, s_bDark ? szDark : szLight, None)

    SUBCLASS_ID = 0x4D54  #/< 'MT'

    #/ group boxes: a flat 1 pixel frame and a light caption in the dark look (the classic one is etched and black)
    def GroupBoxProc(hWnd, uMsg, wParam, lParam, uIdSubclass, dwRefData) -> "LRESULT CALLBACK":
        if uMsg == WM_PAINT and s_bDark:
            pal = GetPalette()
            ps: "PAINTSTRUCT" = None
            hDC = BeginPaint(hWnd, ps)

            rc: "RECT" = None
            GetClientRect(hWnd, rc)
            hOldFont = SelectObject(hDC, SendMessage(hWnd, WM_GETFONT, 0, 0))

            szText = [0]
            GetWindowText(hWnd, szText, _countof(szText))
            rcText = [ 0, 0, 0, 0 ]
            DrawText(hDC, szText, -1, rcText, DT_SINGLELINE | DT_CALCRECT)
            nTextHeight = rcText.bottom - rcText.top

            rcFrame = rc
            rcFrame.top += nTextHeight / 2
            hBorder = CreateSolidBrush(pal.clrBorder)
            FrameRect(hDC, rcFrame, hBorder)
            DeleteObject(hBorder)

            if szText[0]:
                # the caption over the line, on the color of the pane
                OffsetRect(rcText, rc.left + 8, rc.top)
                rcText.right += 6
                hBack = CreateSolidBrush(pal.clrBack)
                FillRect(hDC, rcText, hBack)
                DeleteObject(hBack)

                OffsetRect(rcText, 3, 0)
                SetBkMode(hDC, TRANSPARENT)
                SetTextColor(hDC, IsWindowEnabled(hWnd) ? pal.clrText : pal.clrTextDisabled)
                DrawText(hDC, szText, -1, rcText, DT_SINGLELINE | DT_LEFT)

            SelectObject(hDC, hOldFont)
            EndPaint(hWnd, ps)
            return 0

        if uMsg == WM_NCDESTROY:
            RemoveWindowSubclass(hWnd, GroupBoxProc, uIdSubclass)

        return DefSubclassProc(hWnd, uMsg, wParam, lParam)

    #/ list views: a disabled one paints the button face whatever its colors, an empty one is filled dark instead
    def ListViewProc(hWnd, uMsg, wParam, lParam, uIdSubclass, dwRefData) -> "LRESULT CALLBACK":
        if uMsg == WM_ERASEBKGND and s_bDark and not IsWindowEnabled(hWnd):
            rc: "RECT" = None
            GetClientRect(hWnd, rc)
            SetBkColor(wParam, GetPalette().clrField)
            ExtTextOut(wParam, 0, 0, ETO_OPAQUE, rc, None, 0, None)
            return 1

        if uMsg == WM_NCDESTROY:
            RemoveWindowSubclass(hWnd, ListViewProc, uIdSubclass)

        return DefSubclassProc(hWnd, uMsg, wParam, lParam)

    def SetSubclass(hWnd, pfnProc, bSet) -> None:
        if bSet:
            SetWindowSubclass(hWnd, pfnProc, SUBCLASS_ID, 0)
        else:
            RemoveWindowSubclass(hWnd, pfnProc, SUBCLASS_ID)

    def ApplyToControl(hWnd) -> None:
        szClass = [0]
        if not GetClassName(hWnd, szClass, _countof(szClass)):
            return

        lStyle = GetWindowLong(hWnd, GWL_STYLE)

        if _tcscmp(szClass, WC_TREEVIEW) == 0:
            # the explorer look also in the light theme: hover and selection highlight, arrows
            SetTheme(hWnd, L"DarkMode_Explorer", L"Explorer")
            TreeView_SetBkColor(hWnd, s_bDark ? DARK_FIELD : (COLORREF)-1)
            TreeView_SetTextColor(hWnd, s_bDark ? DARK_TEXT : (COLORREF)-1)
            TreeView_SetLineColor(hWnd, s_bDark ? DARK_LINE : CLR_DEFAULT)
        elif _tcscmp(szClass, WC_LISTVIEW) == 0:
            SetTheme(hWnd, L"DarkMode_Explorer", L"Explorer")
            ListView_SetBkColor(hWnd, GetFieldColor())
            ListView_SetTextBkColor(hWnd, GetFieldColor())
            ListView_SetTextColor(hWnd, GetTextColor())
            SetSubclass(hWnd, ListViewProc, s_bDark)
        elif _tcscmp(szClass, WC_HEADER) == 0:
            # the column headers of the list views
            SetTheme(hWnd, L"DarkMode_ItemsView", None)
        elif _tcscmp(szClass, WC_BUTTON) == 0:
            match lStyle & BS_TYPEMASK:
                case BS_PUSHBUTTON:
                    case BS_DEFPUSHBUTTON:
                        case BS_CHECKBOX:
                            case BS_AUTOCHECKBOX:
                                case BS_RADIOBUTTON:
                                    case BS_AUTORADIOBUTTON:
                                        case BS_3STATE:
                                            case BS_AUTO3STATE:
                                                # the dark glyphs; the text of check boxes and radios is drawn by DrawButton (NM_CUSTOMDRAW)
                                                SetTheme(hWnd, L"DarkMode_Explorer", None)
                break

                case BS_GROUPBOX:
                    SetWindowTheme(hWnd, None, None)
                SetSubclass(hWnd, GroupBoxProc, s_bDark)
                break
        elif _tcscmp(szClass, WC_EDIT) == 0 or _tcscmp(szClass, WC_COMBOBOX) == 0:
            # the boxes of the toolbars stay white (CToolBarEditBox): the dark style would turn them light only on hover
            pParent = CWnd.FromHandlePermanent(.GetParent(hWnd))
            if pParent and pParent.IsKindOf(RUNTIME_CLASS(CMFCToolBar)):
                SetWindowTheme(hWnd, None, None)
            else:
                SetTheme(hWnd, L"DarkMode_CFD", None)
        elif _tcscmp(szClass, WC_LISTBOX) == 0 or _tcscmp(szClass, _T("ComboLBox")) == 0 or _tcscmp(szClass, WC_SCROLLBAR) == 0 or _tcscmp(szClass, UPDOWN_CLASS) == 0:
            SetTheme(hWnd, L"DarkMode_Explorer", None)
        else:
            pWnd = CWnd.FromHandlePermanent(hWnd)
            pGrid = DYNAMIC_DOWNCAST(CMFCPropertyGridCtrl, pWnd)
            if pGrid:
                if s_bDark:
                    pGrid.SetCustomColors(DARK_FIELD, DARK_TEXT, DARK_GROUP, DARK_TEXT, DARK_BACK, DARK_TEXT, DARK_LINE)
                else:
                    pGrid.SetCustomColors((COLORREF)-1, (COLORREF)-1, (COLORREF)-1, (COLORREF)-1, (COLORREF)-1, (COLORREF)-1, (COLORREF)-1)
            elif (pWnd and pWnd.IsKindOf(RUNTIME_CLASS(CScrollView))) or (lStyle & (WS_VSCROLL | WS_HSCROLL)):
                # the scroll bars of the form views, they come and go with the size
                SetTheme(hWnd, L"DarkMode_Explorer", None)
            return

        # the borders follow the new theme
        SetWindowPos(hWnd, None, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE | SWP_FRAMECHANGED)

    def ApplyToChild(hWnd, lParam) -> "BOOL CALLBACK":
        ApplyToControl(hWnd)
        return True

    def ApplyToWindow(hWnd) -> None:
        if not .IsWindow(hWnd):
            return

        ApplyToControl(hWnd)
        EnumChildWindows(hWnd, ApplyToChild, 0)

    def ApplyToTopLevel(hWnd, lParam) -> "BOOL CALLBACK":
        # the main frame and the frames of the floating panes
        if GetWindowLong(hWnd, GWL_STYLE) & WS_CAPTION:
            bDark = s_bDark
            DwmSetWindowAttribute(hWnd, DWMWA_USE_IMMERSIVE_DARK_MODE, bDark, len(bDark))

        ApplyToWindow(hWnd)
        RedrawWindow(hWnd, None, None, RDW_ERASE | RDW_INVALIDATE | RDW_FRAME | RDW_ALLCHILDREN | RDW_UPDATENOW)
        return True

    def ApplyToAllWindows() -> None:
        EnumThreadWindows(GetCurrentThreadId(), ApplyToTopLevel, 0)

    def CtlColor(pDC, pWnd, nCtlColor) -> "HBRUSH":
        if not s_bDark:
            return None

        match nCtlColor:
            case CTLCOLOR_EDIT:
                case CTLCOLOR_LISTBOX:
                    pDC.SetTextColor(DARK_TEXT)
            pDC.SetBkColor(DARK_FIELD)
            return GetFieldBrush().GetSafeHandle()

            case CTLCOLOR_STATIC:
                case CTLCOLOR_BTN:
                    case CTLCOLOR_DLG:
                        pDC.SetTextColor((pWnd and not pWnd.IsWindowEnabled()) ? DARK_TEXT_GRAY : DARK_TEXT)
            pDC.SetBkColor(DARK_BACK)
            return GetBackBrush().GetSafeHandle()

        return None

    def EraseBackground(pWnd, pDC) -> "BOOL":
        if not s_bDark:
            return False

        rcClient: "CRect" = None
        pWnd.GetClientRect(rcClient)
        pDC.FillSolidRect(rcClient, DARK_BACK)
        return True

    def DrawButton(pNMHDR, pResult) -> "BOOL":
        if not s_bDark or not pNMHDR or pNMHDR.code != NM_CUSTOMDRAW:
            return False

        hWnd = pNMHDR.hwndFrom
        szClass = [0]
        if not GetClassName(hWnd, szClass, _countof(szClass)) or _tcscmp(szClass, WC_BUTTON) != 0:
            return False

        lStyle = GetWindowLong(hWnd, GWL_STYLE)
        lType = lStyle & BS_TYPEMASK
        bRadio = (lType == BS_RADIOBUTTON or lType == BS_AUTORADIOBUTTON)
        bCheck = (lType == BS_CHECKBOX or lType == BS_AUTOCHECKBOX or lType == BS_3STATE or lType == BS_AUTO3STATE)
        if not bRadio and not bCheck:
            return False

        pDraw = pNMHDR
        if pDraw.dwDrawStage != CDDS_PREPAINT:
            *pResult = CDRF_DODEFAULT
            return True

        pal = GetPalette()
        hDC = pDraw.hdc
        rc = pDraw.rc

        SetBkColor(hDC, pal.clrBack)
        ExtTextOut(hDC, 0, 0, ETO_OPAQUE, rc, None, 0, None)

        # the glyph of the dark theme, in its state
        bDisabled = (pDraw.uItemState & CDIS_DISABLED) or not IsWindowEnabled(hWnd)
        lCheck = SendMessage(hWnd, BM_GETCHECK, 0, 0)
        nState = (lCheck == BST_CHECKED) ? 4 : ((lCheck == BST_INDETERMINATE and bCheck) ? 8 : 0)
        if bDisabled:
            nState += 4
        elif pDraw.uItemState & CDIS_SELECTED:
            nState += 3
        elif pDraw.uItemState & CDIS_HOT:
            nState += 2
        else:
            nState += 1

        nPart = bRadio ? BP_RADIOBUTTON : BP_CHECKBOX
        sizeGlyph = [ 13, 13 ]
        hTheme = OpenThemeData(hWnd, L"Button")
        if hTheme:
            GetThemePartSize(hTheme, hDC, nPart, nState, None, TS_DRAW, sizeGlyph)

        rcGlyph: "RECT" = None
        rcGlyph.left = rc.left
        rcGlyph.top = rc.top + (rc.bottom - rc.top - sizeGlyph.cy) / 2
        rcGlyph.right = rcGlyph.left + sizeGlyph.cx
        rcGlyph.bottom = rcGlyph.top + sizeGlyph.cy

        if hTheme:
            DrawThemeBackground(hTheme, hDC, nPart, nState, rcGlyph, None)
            CloseThemeData(hTheme)
        else:
            uState = (bRadio ? DFCS_BUTTONRADIO : DFCS_BUTTONCHECK) | (lCheck == BST_CHECKED ? DFCS_CHECKED : 0) | (bDisabled ? DFCS_INACTIVE : 0)
            DrawFrameControl(hDC, rcGlyph, DFC_BUTTON, uState)

        # the text in the colors of the look
        szText = [0]
        GetWindowText(hWnd, szText, _countof(szText))
        hOldFont = SelectObject(hDC, SendMessage(hWnd, WM_GETFONT, 0, 0))
        SetBkMode(hDC, TRANSPARENT)
        SetTextColor(hDC, bDisabled ? pal.clrTextDisabled : pal.clrText)

        rcText = rc
        rcText.left = rcGlyph.right + sizeGlyph.cx / 3 + 1
        uFormat = DT_LEFT | DT_END_ELLIPSIS
        uFormat |= (lStyle & BS_MULTILINE) ? DT_WORDBREAK : (DT_SINGLELINE | DT_VCENTER)
        lUIState = SendMessage(hWnd, WM_QUERYUISTATE, 0, 0)
        if lUIState & UISF_HIDEACCEL:
            uFormat |= DT_HIDEPREFIX
        DrawText(hDC, szText, -1, rcText, uFormat)

        if (pDraw.uItemState & CDIS_FOCUS) and not (lUIState & UISF_HIDEFOCUS) and szText[0]:
            rcFocus = rcText
            DrawText(hDC, szText, -1, rcFocus, uFormat | DT_CALCRECT)
            if not (lStyle & BS_MULTILINE):
                OffsetRect(rcFocus, 0, (rcText.bottom - rcText.top - (rcFocus.bottom - rcFocus.top)) / 2)
            InflateRect(rcFocus, 1, 0)
            DrawFocusRect(hDC, rcFocus)

        SelectObject(hDC, hOldFont)
        *pResult = CDRF_SKIPDEFAULT
        return True
