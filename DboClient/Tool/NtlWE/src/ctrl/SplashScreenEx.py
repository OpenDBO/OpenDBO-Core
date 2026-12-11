# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/SplashScreenEx.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/SplashScreenEx.cpp` (416 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SplashScreenEx.cpp : implementation file
# by John O'Byrne 01/10/2002

from stdafx import *  # noqa: F403 (it is fine)
from SplashScreenEx import *  # noqa: F403 (it is fine)

# #ifndef AW_HIDE  (preprocessor? i barely know her)
AW_HIDE = 0x00010000
AW_BLEND = 0x00080000
# #endif

# #ifndef CS_DROPSHADOW
CS_DROPSHADOW = 0x00020000
# #endif

# CSplashScreenEx

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_pWndParent=None
        m_strText=""
        m_hRegion=0
        m_nBitmapWidth=0
        m_nBitmapHeight=0
        m_nxPos=0
        m_nyPos=0
        m_dwTimeout=2000
        m_dwStyle=0
        m_rcText.SetRect(0,0,0,0)
        m_crTextColor=RGB(0,0,0)
        m_uTextFormat=DT_CENTER | DT_VCENTER | DT_WORDBREAK

        hUser32 = GetModuleHandle(_T("USER32.DLL"))
        if hUser32!=None:
            m_fnAnimateWindow = GetProcAddress(hUser32, _T("AnimateWindow"))
        else:
            m_fnAnimateWindow = None

        SetTextDefaultFont()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pWndParent, szText, dwTimeout, dwStyle) -> "BOOL":
    ASSERT(pWndParent!=None)
    m_pWndParent = pWndParent

    if szText!=None:
        m_strText = szText
    else:
        m_strText=""

    m_dwTimeout = dwTimeout
    m_dwStyle = dwStyle

    wcx: "WNDCLASSEX" = None

    wcx.cbSize = len(wcx)
    wcx.lpfnWndProc = AfxWndProc
    wcx.style = CS_DBLCLKS|CS_SAVEBITS
    wcx.cbClsExtra = 0
    wcx.cbWndExtra = 0
    wcx.hInstance = AfxGetInstanceHandle()
    wcx.hIcon = None
    wcx.hCursor = LoadCursor(None,IDC_ARROW)
    wcx.hbrBackground=.GetSysColorBrush(COLOR_WINDOW)
    wcx.lpszMenuName = None
    wcx.lpszClassName = "SplashScreenExClass"
    wcx.hIconSm = None

    if m_dwStyle & CSS_SHADOW:
        wcx.style|=CS_DROPSHADOW

    classAtom = RegisterClassEx(wcx)

    # didn't work? try not using dropshadow (may not be supported)

    if classAtom==None:
        if m_dwStyle & CSS_SHADOW:
            wcx.style &= ~CS_DROPSHADOW
            classAtom = RegisterClassEx(wcx)
        else:
            return False

    if not CreateEx(WS_EX_TOOLWINDOW | WS_EX_TOPMOST,"SplashScreenExClass",None,WS_POPUP,0,0,0,0,pWndParent.m_hWnd,None):
        return False

    return True

def SetBitmap(self, nBitmapID, red, green, blue) -> "BOOL":
    bm: "BITMAP" = None

    m_bitmap.DeleteObject()
    if not m_bitmap.LoadBitmap(nBitmapID):
        return False

    GetObject(m_bitmap.GetSafeHandle(), len(bm), bm)
    m_nBitmapWidth=bm.bmWidth
    m_nBitmapHeight=bm.bmHeight
    m_rcText.SetRect(0,0,bm.bmWidth,bm.bmHeight)

    if m_dwStyle & CSS_CENTERSCREEN:
        m_nxPos=(GetSystemMetrics(SM_CXFULLSCREEN)-bm.bmWidth)/2
        m_nyPos=(GetSystemMetrics(SM_CYFULLSCREEN)-bm.bmHeight)/2
    elif m_dwStyle & CSS_CENTERAPP:
        rcParentWindow: "CRect" = None
        ASSERT(m_pWndParent!=None)
        m_pWndParent.GetWindowRect(rcParentWindow)
        m_nxPos=rcParentWindow.left+(rcParentWindow.right-rcParentWindow.left-bm.bmWidth)/2
        m_nyPos=rcParentWindow.top+(rcParentWindow.bottom-rcParentWindow.top-bm.bmHeight)/2

    if red!=-1 and green!=-1 and blue!=-1:
        m_hRegion=CreateRgnFromBitmap(m_bitmap.GetSafeHandle(),RGB(red,green,blue))
        SetWindowRgn(m_hRegion, True)

    return True

def SetBitmap(self, szFileName, red, green, blue) -> "BOOL":
    bm: "BITMAP" = None
    hBmp: "HBITMAP" = None

    hBmp=(HBITMAP).LoadImage(AfxGetInstanceHandle(),szFileName,IMAGE_BITMAP,0,0, LR_LOADFROMFILE)
    if not hBmp:
        return False

    m_bitmap.DeleteObject()
    m_bitmap.Attach(hBmp)

    GetObject(m_bitmap.GetSafeHandle(), len(bm), bm)
    m_nBitmapWidth=bm.bmWidth
    m_nBitmapHeight=bm.bmHeight
    m_rcText.SetRect(0,0,bm.bmWidth,bm.bmHeight)

    if m_dwStyle & CSS_CENTERSCREEN:
        m_nxPos=(GetSystemMetrics(SM_CXFULLSCREEN)-bm.bmWidth)/2
        m_nyPos=(GetSystemMetrics(SM_CYFULLSCREEN)-bm.bmHeight)/2
    elif m_dwStyle & CSS_CENTERAPP:
        rcParentWindow: "CRect" = None
        ASSERT(m_pWndParent!=None)
        m_pWndParent.GetWindowRect(rcParentWindow)
        m_nxPos=rcParentWindow.left+(rcParentWindow.right-rcParentWindow.left-bm.bmWidth)/2
        m_nyPos=rcParentWindow.top+(rcParentWindow.bottom-rcParentWindow.top-bm.bmHeight)/2

    if red!=-1 and green!=-1 and blue!=-1:
        m_hRegion=CreateRgnFromBitmap(m_bitmap.GetSafeHandle(),RGB(red,green,blue))
        SetWindowRgn(m_hRegion,True)

    return True

def SetTextFont(self, szFont, nSize, nStyle) -> None:
    lf: "LOGFONT" = None
    m_myFont.DeleteObject()
    m_myFont.CreatePointFont(nSize,szFont)
    m_myFont.GetLogFont(lf)

    if nStyle & CSS_TEXT_BOLD:
        lf.lfWeight = FW_BOLD
    else:
        lf.lfWeight = FW_NORMAL

    if nStyle & CSS_TEXT_ITALIC:
        lf.lfItalic=True
    else:
        lf.lfItalic=False

    if nStyle & CSS_TEXT_UNDERLINE:
        lf.lfUnderline=True
    else:
        lf.lfUnderline=False

    m_myFont.DeleteObject()
    m_myFont.CreateFontIndirect(lf)

def SetTextDefaultFont(self) -> None:
    lf: "LOGFONT" = None
    myFont = CFont.FromHandle(GetStockObject(DEFAULT_GUI_FONT))
    myFont.GetLogFont(lf)
    m_myFont.DeleteObject()
    m_myFont.CreateFontIndirect(lf)

def SetText(self, szText) -> None:
    m_strText=szText
    RedrawWindow()

def SetTextColor(self, crTextColor) -> None:
    m_crTextColor=crTextColor
    RedrawWindow()

def SetTextRect(self, rcText) -> None:
    m_rcText=rcText
    RedrawWindow()

def SetTextFormat(self, uTextFormat) -> None:
    m_uTextFormat=uTextFormat

def Show(self) -> None:
    SetWindowPos(None,m_nxPos,m_nyPos,m_nBitmapWidth,m_nBitmapHeight,SWP_NOOWNERZORDER | SWP_NOZORDER | SWP_NOACTIVATE)

    if (m_dwStyle & CSS_FADEIN) and (m_fnAnimateWindow!=None):
        m_fnAnimateWindow(m_hWnd,500,AW_BLEND)
    else:
        ShowWindow(SW_SHOW)

    if m_dwTimeout!=0:
        SetTimer(0,m_dwTimeout,None)

def Hide(self) -> None:
    if (m_dwStyle & CSS_FADEOUT) and (m_fnAnimateWindow!=None):
        m_fnAnimateWindow(m_hWnd,200,AW_HIDE | AW_BLEND)
    else:
        ShowWindow(SW_HIDE)

    DestroyWindow()

def CreateRgnFromBitmap(self, hBmp, color) -> "HRGN":
    # this code is written by Davide Pizzolato

    if not hBmp:
        return None

    bm: "BITMAP" = None
    GetObject( hBmp, len(BITMAP), bm )  # get bitmap attributes

    dcBmp: "CDC" = None
    dcBmp.CreateCompatibleDC(GetDC())  #Creates a memory device context for the bitmap
    dcBmp.SelectObject(hBmp)  #selects the bitmap in the device context

    RDHDR = len(RGNDATAHEADER)
    MAXBUF = 40  # size of one block in RECTs
    # (i.e. MAXBUF*sizeof(RECT) in bytes)
    pRects: "LPRECT" = None
    cBlocks = 0  # number of allocated blocks

    INT i, j  # current position in mask image
    first = 0  # left position of current scan line
    # where mask was found
    wasfirst = False  # set when if mask was found in current scan line
    ismask: "bool" = None  # set when current color is mask color

    # allocate memory for region data
    pRgnData = BYTE[ RDHDR + cBlocks += 1 * MAXBUF * len(RECT) ]
    memset( pRgnData, 0, RDHDR + cBlocks * MAXBUF * len(RECT) )
    # fill it by default
    pRgnData.dwSize = RDHDR
    pRgnData.iType = RDH_RECTANGLES
    pRgnData.nCount = 0
    for i in range(0, bm.bmHeight):
        for j in range(0, bm.bmWidth):
            # get color
            ismask=(dcBmp.GetPixel(j,bm.bmHeight-i-1)!=color)
            # place part of scan line as RECT region if transparent color found after mask color or
            # mask color found at the end of mask image
            if wasfirst and ((ismask and (j==(bm.bmWidth-1))) or (ismask ^ (j<bm.bmWidth))):
                # get offset to RECT array if RGNDATA buffer
                pRects = (pRgnData + RDHDR)
                # save current RECT
                pRects[ pRgnData.nCount += 1 ] = CRect( first, bm.bmHeight - i - 1, j+(j==(bm.bmWidth-1)), bm.bmHeight - i )
                # if buffer full reallocate it
                if pRgnData.nCount >= cBlocks * MAXBUF:
                    pRgnDataNew = BYTE[ RDHDR + cBlocks += 1 * MAXBUF * len(RECT) ]
                    memcpy( pRgnDataNew, pRgnData, RDHDR + (cBlocks - 1) * MAXBUF * len(RECT) )
                    del pRgnData
                    pRgnData = pRgnDataNew
                wasfirst = False
            elif not wasfirst and ismask:  # set wasfirst when mask is found
                first = j
                wasfirst = True
    dcBmp.DeleteDC()  #release the bitmap
    # create region
    # Under WinNT the ExtCreateRegion returns NULL (by Fable@aramszu.net)
    #	HRGN hRgn = ExtCreateRegion( NULL, RDHDR + pRgnData->nCount * sizeof(RECT), (LPRGNDATA)pRgnData );
    # ExtCreateRegion replacement {
    hRgn = CreateRectRgn(0, 0, 0, 0)
    ASSERT( hRgn!=None )
    pRects = (pRgnData + RDHDR)
    for i in range(0, pRgnData.nCount):
        hr = CreateRectRgn(pRects[i].left, pRects[i].top, pRects[i].right, pRects[i].bottom)
        VERIFY(CombineRgn(hRgn, hRgn, hr, RGN_OR)!=ERROR)
        if hr:
            DeleteObject(hr)
    ASSERT( hRgn!=None )
    # } ExtCreateRegion replacement

    del pRgnData
    return hRgn

def DrawWindow(self, pDC) -> None:
    memDC: "CDC" = None
    pOldBitmap: "CBitmap" = None

    # Blit Background
    memDC.CreateCompatibleDC(pDC)
    pOldBitmap=memDC.SelectObject(m_bitmap)
    pDC.BitBlt(0,0,m_nBitmapWidth,m_nBitmapHeight,memDC,0,0,SRCCOPY)
    memDC.SelectObject(pOldBitmap)

    # Draw Text
    pOldFont: "CFont" = None
    pOldFont=pDC.SelectObject(m_myFont)
    pDC.SetBkMode(TRANSPARENT)
    pDC.SetTextColor(m_crTextColor)

    pDC.DrawText(m_strText,-1,m_rcText,m_uTextFormat)

    pDC.SelectObject(pOldFont)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_ERASEBKGND():
        def ON_WM_PAINT():
            def ON_MESSAGE(arg0, arg1):
                def ON_WM_TIMER():
                    def END_MESSAGE_MAP():

                        # CSplashScreenEx message handlers

                        def OnEraseBkgnd(self, pDC) -> "BOOL":
                            return True

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting
    DrawWindow(dc)

def OnPrintClient(self, wParam, lParam) -> "LRESULT":
    pDC = CDC.FromHandle(wParam)
    DrawWindow(pDC)
    return 1

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # If a key is pressed, Hide the Splash Screen and destroy it
    if m_dwStyle & CSS_HIDEONCLICK:
        if pMsg.message == WM_KEYDOWN or pMsg.message == WM_SYSKEYDOWN or pMsg.message == WM_LBUTTONDOWN or pMsg.message == WM_RBUTTONDOWN or pMsg.message == WM_MBUTTONDOWN or pMsg.message == WM_NCLBUTTONDOWN or pMsg.message == WM_NCRBUTTONDOWN or pMsg.message == WM_NCMBUTTONDOWN:
            Hide()
            return True

    return CWnd.PreTranslateMessage(pMsg)

def OnTimer(self, nIDEvent) -> None:
    KillTimer(0)
    Hide()

def PostNcDestroy(self) -> None:
    CWnd.PostNcDestroy()
    del self
