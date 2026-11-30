#include "stdafx.h"
#include "UITheme.h"

#include <uxtheme.h>
#include <vssym32.h>
#include <dwmapi.h>
#pragma comment(lib, "uxtheme.lib")
#pragma comment(lib, "dwmapi.lib")
#pragma comment(lib, "comctl32.lib")

#ifndef DWMWA_USE_IMMERSIVE_DARK_MODE
#define DWMWA_USE_IMMERSIVE_DARK_MODE   20
#endif

namespace UITheme
{

static BOOL s_bDark = FALSE;

static const COLORREF DARK_BACK         = RGB(37, 37, 38);
static const COLORREF DARK_FIELD        = RGB(30, 30, 30);
static const COLORREF DARK_GROUP        = RGB(51, 51, 55);
static const COLORREF DARK_LINE         = RGB(63, 63, 70);
static const COLORREF DARK_TEXT         = RGB(241, 241, 241);
static const COLORREF DARK_TEXT_GRAY    = RGB(128, 128, 128);
static const COLORREF DARK_ACCENT       = RGB(86, 156, 214);

static SPalette MakeDarkPalette()
{
    SPalette pal;
    pal.clrBar              = RGB(45, 45, 48);
    pal.clrBack             = DARK_BACK;
    pal.clrField            = DARK_FIELD;
    pal.clrMenu             = RGB(27, 27, 28);
    pal.clrMenuBorder       = RGB(51, 51, 55);
    pal.clrHover            = RGB(62, 62, 64);
    pal.clrPressed          = RGB(0, 122, 204);
    pal.clrChecked          = RGB(0, 84, 140);
    pal.clrAccent           = RGB(0, 122, 204);
    pal.clrAccentHover      = RGB(28, 151, 234);
    pal.clrText             = DARK_TEXT;
    pal.clrTextDim          = RGB(170, 170, 170);
    pal.clrTextDisabled     = RGB(110, 110, 110);
    pal.clrBorder           = DARK_LINE;
    pal.clrCaption          = RGB(45, 45, 48);
    pal.clrGroup            = DARK_GROUP;
    return pal;
}

static SPalette MakeLightPalette()
{
    SPalette pal;
    pal.clrBar              = RGB(238, 238, 242);
    pal.clrBack             = GetSysColor(COLOR_BTNFACE);
    pal.clrField            = RGB(255, 255, 255);
    pal.clrMenu             = RGB(249, 249, 249);
    pal.clrMenuBorder       = RGB(204, 206, 219);
    pal.clrHover            = RGB(214, 230, 248);
    pal.clrPressed          = RGB(0, 120, 212);
    pal.clrChecked          = RGB(196, 222, 246);
    pal.clrAccent           = RGB(0, 120, 212);
    pal.clrAccentHover      = RGB(40, 145, 230);
    pal.clrText             = RGB(30, 30, 30);
    pal.clrTextDim          = RGB(90, 90, 90);
    pal.clrTextDisabled     = RGB(160, 160, 160);
    pal.clrBorder           = RGB(204, 206, 219);
    pal.clrCaption          = RGB(238, 238, 242);
    pal.clrGroup            = RGB(225, 228, 236);
    return pal;
}

BOOL IsDark()
{
    return s_bDark;
}

void SetDark(BOOL bDark)
{
    s_bDark = bDark;
}

const SPalette& GetPalette()
{
    static SPalette s_dark = MakeDarkPalette();
    static SPalette s_light;
    if(s_bDark)
        return s_dark;

    // the pane backgrounds follow the windows colors
    s_light = MakeLightPalette();
    return s_light;
}

COLORREF GetBackColor()
{
    return s_bDark ? DARK_BACK : GetSysColor(COLOR_BTNFACE);
}

COLORREF GetFieldColor()
{
    return s_bDark ? DARK_FIELD : GetSysColor(COLOR_WINDOW);
}

COLORREF GetTextColor()
{
    return s_bDark ? DARK_TEXT : GetSysColor(COLOR_WINDOWTEXT);
}

COLORREF GetAccentColor()
{
    return s_bDark ? DARK_ACCENT : RGB(0, 0, 255);
}

static CBrush& GetBackBrush()
{
    static CBrush s_brush(DARK_BACK);
    return s_brush;
}

static CBrush& GetFieldBrush()
{
    static CBrush s_brush(DARK_FIELD);
    return s_brush;
}

static void SetTheme(HWND hWnd, LPCWSTR szDark, LPCWSTR szLight)
{
    SetWindowTheme(hWnd, s_bDark ? szDark : szLight, NULL);
}

static const UINT_PTR SUBCLASS_ID = 0x4D54;  ///< 'MT'

/// group boxes: a flat 1 pixel frame and a light caption in the dark look (the classic one is etched and black)
static LRESULT CALLBACK GroupBoxProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam, UINT_PTR uIdSubclass, DWORD_PTR /*dwRefData*/)
{
    if(uMsg == WM_PAINT && s_bDark)
    {
        const SPalette& pal = GetPalette();
        PAINTSTRUCT ps;
        HDC hDC = BeginPaint(hWnd, &ps);

        RECT rc;
        GetClientRect(hWnd, &rc);
        HGDIOBJ hOldFont = SelectObject(hDC, (HFONT)SendMessage(hWnd, WM_GETFONT, 0, 0));

        TCHAR szText[256] = {0};
        GetWindowText(hWnd, szText, _countof(szText));
        RECT rcText = { 0, 0, 0, 0 };
        DrawText(hDC, szText, -1, &rcText, DT_SINGLELINE | DT_CALCRECT);
        const int nTextHeight = rcText.bottom - rcText.top;

        RECT rcFrame = rc;
        rcFrame.top += nTextHeight / 2;
        HBRUSH hBorder = CreateSolidBrush(pal.clrBorder);
        FrameRect(hDC, &rcFrame, hBorder);
        DeleteObject(hBorder);

        if(szText[0])
        {
            // the caption over the line, on the color of the pane
            OffsetRect(&rcText, rc.left + 8, rc.top);
            rcText.right += 6;
            HBRUSH hBack = CreateSolidBrush(pal.clrBack);
            FillRect(hDC, &rcText, hBack);
            DeleteObject(hBack);

            OffsetRect(&rcText, 3, 0);
            SetBkMode(hDC, TRANSPARENT);
            SetTextColor(hDC, IsWindowEnabled(hWnd) ? pal.clrText : pal.clrTextDisabled);
            DrawText(hDC, szText, -1, &rcText, DT_SINGLELINE | DT_LEFT);
        }

        SelectObject(hDC, hOldFont);
        EndPaint(hWnd, &ps);
        return 0;
    }

    if(uMsg == WM_NCDESTROY)
        RemoveWindowSubclass(hWnd, GroupBoxProc, uIdSubclass);

    return DefSubclassProc(hWnd, uMsg, wParam, lParam);
}

/// list views: a disabled one paints the button face whatever its colors, an empty one is filled dark instead
static LRESULT CALLBACK ListViewProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam, UINT_PTR uIdSubclass, DWORD_PTR /*dwRefData*/)
{
    if(uMsg == WM_ERASEBKGND && s_bDark && !IsWindowEnabled(hWnd))
    {
        RECT rc;
        GetClientRect(hWnd, &rc);
        SetBkColor((HDC)wParam, GetPalette().clrField);
        ExtTextOut((HDC)wParam, 0, 0, ETO_OPAQUE, &rc, NULL, 0, NULL);
        return 1;
    }

    if(uMsg == WM_NCDESTROY)
        RemoveWindowSubclass(hWnd, ListViewProc, uIdSubclass);

    return DefSubclassProc(hWnd, uMsg, wParam, lParam);
}

static void SetSubclass(HWND hWnd, SUBCLASSPROC pfnProc, BOOL bSet)
{
    if(bSet)
        SetWindowSubclass(hWnd, pfnProc, SUBCLASS_ID, 0);
    else
        RemoveWindowSubclass(hWnd, pfnProc, SUBCLASS_ID);
}

static void ApplyToControl(HWND hWnd)
{
    TCHAR szClass[64] = {0};
    if(!GetClassName(hWnd, szClass, _countof(szClass)))
        return;

    const LONG lStyle = GetWindowLong(hWnd, GWL_STYLE);

    if(_tcscmp(szClass, WC_TREEVIEW) == 0)
    {
        // the explorer look also in the light theme: hover and selection highlight, arrows
        SetTheme(hWnd, L"DarkMode_Explorer", L"Explorer");
        TreeView_SetBkColor(hWnd, s_bDark ? DARK_FIELD : (COLORREF)-1);
        TreeView_SetTextColor(hWnd, s_bDark ? DARK_TEXT : (COLORREF)-1);
        TreeView_SetLineColor(hWnd, s_bDark ? DARK_LINE : CLR_DEFAULT);
    }
    else if(_tcscmp(szClass, WC_LISTVIEW) == 0)
    {
        SetTheme(hWnd, L"DarkMode_Explorer", L"Explorer");
        ListView_SetBkColor(hWnd, GetFieldColor());
        ListView_SetTextBkColor(hWnd, GetFieldColor());
        ListView_SetTextColor(hWnd, GetTextColor());
        SetSubclass(hWnd, ListViewProc, s_bDark);
    }
    else if(_tcscmp(szClass, WC_HEADER) == 0)
    {
        // the column headers of the list views
        SetTheme(hWnd, L"DarkMode_ItemsView", NULL);
    }
    else if(_tcscmp(szClass, WC_BUTTON) == 0)
    {
        switch(lStyle & BS_TYPEMASK)
        {
        case BS_PUSHBUTTON:
        case BS_DEFPUSHBUTTON:
        case BS_CHECKBOX:
        case BS_AUTOCHECKBOX:
        case BS_RADIOBUTTON:
        case BS_AUTORADIOBUTTON:
        case BS_3STATE:
        case BS_AUTO3STATE:
            // the dark glyphs; the text of check boxes and radios is drawn by DrawButton (NM_CUSTOMDRAW)
            SetTheme(hWnd, L"DarkMode_Explorer", NULL);
            break;

        case BS_GROUPBOX:
            SetWindowTheme(hWnd, NULL, NULL);
            SetSubclass(hWnd, GroupBoxProc, s_bDark);
            break;
        }
    }
    else if(_tcscmp(szClass, WC_EDIT) == 0 || _tcscmp(szClass, WC_COMBOBOX) == 0)
    {
        // the boxes of the toolbars stay white (CMTToolBarEditBox): the dark style would turn them light only on hover
        CWnd* pParent = CWnd::FromHandlePermanent(::GetParent(hWnd));
        if(pParent && pParent->IsKindOf(RUNTIME_CLASS(CMFCToolBar)))
            SetWindowTheme(hWnd, NULL, NULL);
        else
            SetTheme(hWnd, L"DarkMode_CFD", NULL);
    }
    else if(_tcscmp(szClass, WC_LISTBOX) == 0 || _tcscmp(szClass, _T("ComboLBox")) == 0 ||
            _tcscmp(szClass, WC_SCROLLBAR) == 0 || _tcscmp(szClass, UPDOWN_CLASS) == 0)
    {
        SetTheme(hWnd, L"DarkMode_Explorer", NULL);
    }
    else
    {
        CWnd* pWnd = CWnd::FromHandlePermanent(hWnd);
        CMFCPropertyGridCtrl* pGrid = DYNAMIC_DOWNCAST(CMFCPropertyGridCtrl, pWnd);
        if(pGrid)
        {
            if(s_bDark)
                pGrid->SetCustomColors(DARK_FIELD, DARK_TEXT, DARK_GROUP, DARK_TEXT, DARK_BACK, DARK_TEXT, DARK_LINE);
            else
                pGrid->SetCustomColors((COLORREF)-1, (COLORREF)-1, (COLORREF)-1, (COLORREF)-1, (COLORREF)-1, (COLORREF)-1, (COLORREF)-1);
        }
        else if((pWnd && pWnd->IsKindOf(RUNTIME_CLASS(CScrollView))) || (lStyle & (WS_VSCROLL | WS_HSCROLL)))
        {
            // the scroll bars of the form views, they come and go with the size
            SetTheme(hWnd, L"DarkMode_Explorer", NULL);
        }
        return;
    }

    // the borders follow the new theme
    SetWindowPos(hWnd, NULL, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE | SWP_FRAMECHANGED);
}

static BOOL CALLBACK ApplyToChild(HWND hWnd, LPARAM /*lParam*/)
{
    ApplyToControl(hWnd);
    return TRUE;
}

void ApplyToWindow(HWND hWnd)
{
    if(!::IsWindow(hWnd))
        return;

    ApplyToControl(hWnd);
    EnumChildWindows(hWnd, ApplyToChild, 0);
}

static BOOL CALLBACK ApplyToTopLevel(HWND hWnd, LPARAM /*lParam*/)
{
    // the main frame and the frames of the floating panes
    if(GetWindowLong(hWnd, GWL_STYLE) & WS_CAPTION)
    {
        BOOL bDark = s_bDark;
        DwmSetWindowAttribute(hWnd, DWMWA_USE_IMMERSIVE_DARK_MODE, &bDark, sizeof(bDark));
    }

    ApplyToWindow(hWnd);
    RedrawWindow(hWnd, NULL, NULL, RDW_ERASE | RDW_INVALIDATE | RDW_FRAME | RDW_ALLCHILDREN | RDW_UPDATENOW);
    return TRUE;
}

void ApplyToAllWindows()
{
    EnumThreadWindows(GetCurrentThreadId(), ApplyToTopLevel, 0);
}

HBRUSH CtlColor(CDC* pDC, CWnd* pWnd, UINT nCtlColor)
{
    if(!s_bDark)
        return NULL;

    switch(nCtlColor)
    {
    case CTLCOLOR_EDIT:
    case CTLCOLOR_LISTBOX:
        pDC->SetTextColor(DARK_TEXT);
        pDC->SetBkColor(DARK_FIELD);
        return (HBRUSH)GetFieldBrush().GetSafeHandle();

    case CTLCOLOR_STATIC:
    case CTLCOLOR_BTN:
    case CTLCOLOR_DLG:
        pDC->SetTextColor((pWnd && !pWnd->IsWindowEnabled()) ? DARK_TEXT_GRAY : DARK_TEXT);
        pDC->SetBkColor(DARK_BACK);
        return (HBRUSH)GetBackBrush().GetSafeHandle();
    }

    return NULL;
}

BOOL EraseBackground(CWnd* pWnd, CDC* pDC)
{
    if(!s_bDark)
        return FALSE;

    CRect rcClient;
    pWnd->GetClientRect(&rcClient);
    pDC->FillSolidRect(rcClient, DARK_BACK);
    return TRUE;
}

BOOL DrawButton(NMHDR* pNMHDR, LRESULT* pResult)
{
    if(!s_bDark || !pNMHDR || pNMHDR->code != NM_CUSTOMDRAW)
        return FALSE;

    HWND hWnd = pNMHDR->hwndFrom;
    TCHAR szClass[16] = {0};
    if(!GetClassName(hWnd, szClass, _countof(szClass)) || _tcscmp(szClass, WC_BUTTON) != 0)
        return FALSE;

    const LONG lStyle = GetWindowLong(hWnd, GWL_STYLE);
    const LONG lType = lStyle & BS_TYPEMASK;
    const BOOL bRadio = (lType == BS_RADIOBUTTON || lType == BS_AUTORADIOBUTTON);
    const BOOL bCheck = (lType == BS_CHECKBOX || lType == BS_AUTOCHECKBOX || lType == BS_3STATE || lType == BS_AUTO3STATE);
    if(!bRadio && !bCheck)
        return FALSE;

    NMCUSTOMDRAW* pDraw = (NMCUSTOMDRAW*)pNMHDR;
    if(pDraw->dwDrawStage != CDDS_PREPAINT)
    {
        *pResult = CDRF_DODEFAULT;
        return TRUE;
    }

    const SPalette& pal = GetPalette();
    HDC hDC = pDraw->hdc;
    RECT rc = pDraw->rc;

    SetBkColor(hDC, pal.clrBack);
    ExtTextOut(hDC, 0, 0, ETO_OPAQUE, &rc, NULL, 0, NULL);

    // the glyph of the dark theme, in its state
    const BOOL bDisabled = (pDraw->uItemState & CDIS_DISABLED) || !IsWindowEnabled(hWnd);
    const LRESULT lCheck = SendMessage(hWnd, BM_GETCHECK, 0, 0);
    int nState = (lCheck == BST_CHECKED) ? 4 : ((lCheck == BST_INDETERMINATE && bCheck) ? 8 : 0);
    if(bDisabled)
        nState += 4;
    else if(pDraw->uItemState & CDIS_SELECTED)
        nState += 3;
    else if(pDraw->uItemState & CDIS_HOT)
        nState += 2;
    else
        nState += 1;

    const int nPart = bRadio ? BP_RADIOBUTTON : BP_CHECKBOX;
    SIZE sizeGlyph = { 13, 13 };
    HTHEME hTheme = OpenThemeData(hWnd, L"Button");
    if(hTheme)
        GetThemePartSize(hTheme, hDC, nPart, nState, NULL, TS_DRAW, &sizeGlyph);

    RECT rcGlyph;
    rcGlyph.left = rc.left;
    rcGlyph.top = rc.top + (rc.bottom - rc.top - sizeGlyph.cy) / 2;
    rcGlyph.right = rcGlyph.left + sizeGlyph.cx;
    rcGlyph.bottom = rcGlyph.top + sizeGlyph.cy;

    if(hTheme)
    {
        DrawThemeBackground(hTheme, hDC, nPart, nState, &rcGlyph, NULL);
        CloseThemeData(hTheme);
    }
    else
    {
        UINT uState = (bRadio ? DFCS_BUTTONRADIO : DFCS_BUTTONCHECK) | (lCheck == BST_CHECKED ? DFCS_CHECKED : 0) | (bDisabled ? DFCS_INACTIVE : 0);
        DrawFrameControl(hDC, &rcGlyph, DFC_BUTTON, uState);
    }

    // the text in the colors of the look
    TCHAR szText[256] = {0};
    GetWindowText(hWnd, szText, _countof(szText));
    HGDIOBJ hOldFont = SelectObject(hDC, (HFONT)SendMessage(hWnd, WM_GETFONT, 0, 0));
    SetBkMode(hDC, TRANSPARENT);
    SetTextColor(hDC, bDisabled ? pal.clrTextDisabled : pal.clrText);

    RECT rcText = rc;
    rcText.left = rcGlyph.right + sizeGlyph.cx / 3 + 1;
    UINT uFormat = DT_LEFT | DT_END_ELLIPSIS;
    uFormat |= (lStyle & BS_MULTILINE) ? DT_WORDBREAK : (DT_SINGLELINE | DT_VCENTER);
    const LRESULT lUIState = SendMessage(hWnd, WM_QUERYUISTATE, 0, 0);
    if(lUIState & UISF_HIDEACCEL)
        uFormat |= DT_HIDEPREFIX;
    DrawText(hDC, szText, -1, &rcText, uFormat);

    if((pDraw->uItemState & CDIS_FOCUS) && !(lUIState & UISF_HIDEFOCUS) && szText[0])
    {
        RECT rcFocus = rcText;
        DrawText(hDC, szText, -1, &rcFocus, uFormat | DT_CALCRECT);
        if(!(lStyle & BS_MULTILINE))
            OffsetRect(&rcFocus, 0, (rcText.bottom - rcText.top - (rcFocus.bottom - rcFocus.top)) / 2);
        InflateRect(&rcFocus, 1, 0);
        DrawFocusRect(hDC, &rcFocus);
    }

    SelectObject(hDC, hOldFont);
    *pResult = CDRF_SKIPDEFAULT;
    return TRUE;
}

}
