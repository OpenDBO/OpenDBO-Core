# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/BitmapDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/BitmapDlg.cpp` (497 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  # BitmapDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
##include "Launcher.h"
from BitmapDlg import *  # noqa: F403 (it is fine)
from Dib import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif


#///////////////////////////////////////////////////////////////////////////
#  these variables should have been defined in some standard header but is not
WS_EX_LAYERED = 0x00080000
LWA_COLORKEY = 1 // Use color as the transparency color.
LWA_ALPHA = 2 // Use bAlpha to determine the opacity of the layer


#  ===========================================================================
#  Function pointer for lyering API in User32.dll
#  ===========================================================================
# typedef BOOL (WINAPI *lpfnSetLayeredWindowAttributes)
(HWND hWnd, COLORREF cr, BYTE bAlpha, DWORD dwFlags)

g_pSetLayeredWindowAttributes: "lpfnSetLayeredWindowAttributes" = None

#///////////////////////////////////////////////////////////////////////////
# CBitmapDlg dialog


def __init__(self, pParent=None*/):
    #{{AFX_DATA_INIT(CBitmapDlg)
    # NOTE: the ClassWizard will add member initialization here
    #}}AFX_DATA_INIT

    Init()

def __init__(self, uResourceID, pParent=None*/):
    super().__init__()  # was a C++ initializer list: CDialog(uResourceID, pParent)
    Init()

def __init__(self, pszResourceID, pParent=None*/):
    super().__init__()  # was a C++ initializer list: CDialog(pszResourceID, pParent)
    Init()

def __del__(self):
    FreeResources()

    for i in range(0, m_svPlane.size()):
        if m_svPlane[i].hBitmap:
            .DeleteObject (m_svPlane[i].hBitmap)
        m_svPlane[i].hBitmap = None

    m_svPlane.clear()


def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    #{{AFX_DATA_MAP(CBitmapDlg)
    # NOTE: the ClassWizard will add DDX and DDV calls here
    #}}AFX_DATA_MAP


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CBitmapDlg)
    def ON_WM_LBUTTONDOWN():
        def ON_WM_SIZE():
            def ON_WM_ERASEBKGND():
                def ON_WM_PAINT():
                    #}}AFX_MSG_MAP
                    def END_MESSAGE_MAP():

                        #///////////////////////////////////////////////////////////////////////////
                        #


                        def SetTransparent(self, bAlpha) -> "BOOL":
                            if g_pSetLayeredWindowAttributes == None:
                                return False

                            if bAlpha < 255:
                                #  set layered style for the dialog
                                SetWindowLong(m_hWnd, GWL_EXSTYLE, GetWindowLong(m_hWnd, GWL_EXSTYLE) | WS_EX_LAYERED)

                                #  call it with 255 as alpha - opacity
                                g_pSetLayeredWindowAttributes(m_hWnd, 0, bAlpha, LWA_ALPHA)
                            else:
                                SetWindowLong(m_hWnd, GWL_EXSTYLE, GetWindowLong(m_hWnd, GWL_EXSTYLE) & ~WS_EX_LAYERED)

                                # Ask the window and its children to repaint
                                .RedrawWindow(m_hWnd, None, None, RDW_ERASE | RDW_INVALIDATE | RDW_FRAME | RDW_ALLCHILDREN)

                            return True


def SetTransparentColor(self, col, bTrans) -> "BOOL":
    m_colTrans = col

    #
    # if (g_pSetLayeredWindowAttributes == NULL)
    # return FALSE;
    #
    # if (bTrans)
    # {
    # //  set layered style for the dialog
    # SetWindowLong(m_hWnd, GWL_EXSTYLE, GetWindowLong(m_hWnd, GWL_EXSTYLE) | WS_EX_LAYERED);
    # //  call it with 0 alpha for the given color
    # //       g_pSetLayeredWindowAttributes(m_hWnd, col, 0, LWA_COLORKEY);
    # }
    # else
    # {
    # SetWindowLong(m_hWnd, GWL_EXSTYLE, GetWindowLong(m_hWnd, GWL_EXSTYLE) & ~WS_EX_LAYERED);
    #
    # // Ask the window and its children to repaint
    # ::RedrawWindow(m_hWnd, NULL, NULL, RDW_ERASE | RDW_INVALIDATE | RDW_FRAME | RDW_ALLCHILDREN);
    # }

    MakeWindowRgn()

    return True


def GetChildWndPositon(self, pChild) -> "CRect":
    CRect rtThis,rtChild,rtNew

    GetWindowRect(rtThis)
    pChild.GetWindowRect(rtChild)

    rtNew.left = rtChild.left-rtThis.left-1
    rtNew.top = rtChild.top-rtThis.top-1
    rtNew.right = rtChild.left+rtChild.Width()+2
    rtNew.bottom = rtChild.top+rtChild.Height()+2

    return rtNew

def Init(self) -> None:
    m_hBitmap = None
    m_bEasyMove = True
    m_loStyle = LO_DEFAULT
    m_bTransparent = True
    #  get the function from the user32.dll
    #  HMODULE hUser32 = GetModuleHandle(_T("USER32.DLL"));
    #g_pSetLayeredWindowAttributes = (lpfnSetLayeredWindowAttributes)
    #                  GetProcAddress(hUser32, "SetLayeredWindowAttributes");


def FreeResources(self) -> None:
    if m_hBitmap:
        .DeleteObject (m_hBitmap)
    m_hBitmap = None

def SetBitmap(self, nBitmap) -> "DWORD":
    hBitmap = None
    hInstResource = None

    # Find correct resource handle
    hInstResource = AfxFindResourceHandle(MAKEINTRESOURCE(nBitmap), RT_BITMAP)
    # Load bitmap In
    hBitmap = (HBITMAP).LoadImage(hInstResource, MAKEINTRESOURCE(nBitmap), IMAGE_BITMAP, 0, 0, 0)

    return SetBitmap(hBitmap)

def SetBitmap(self, hBitmap) -> "DWORD":
    nRetValue: "int" = None
    csBitmapSize: "BITMAP" = None

    # Free any loaded resource
    FreeResources()

    if hBitmap:
        m_hBitmap = hBitmap

        # Get bitmap size
        nRetValue = .GetObject(hBitmap, len(csBitmapSize), csBitmapSize)
        if nRetValue == 0:
            FreeResources()
            return 0
        m_dwWidth = csBitmapSize.bmWidth
        m_dwHeight = csBitmapSize.bmHeight

    if IsWindow(self.GetSafeHwnd()):
        Invalidate()

    return 1


def SetBitmap(self, lpszFileName) -> "DWORD":
    hBitmap = None
    hBitmap = (HBITMAP).LoadImage(0, lpszFileName, IMAGE_BITMAP, 0, 0, LR_LOADFROMFILE)
    return SetBitmap(hBitmap)


def AddBitmap(self, nBitmap, nX, nY, nWidth, nHeight) -> "int":
    hBitmap = None
    hInstResource = None

    # Find correct resource handle
    hInstResource = AfxFindResourceHandle(MAKEINTRESOURCE(nBitmap), RT_BITMAP)
    # Load bitmap In
    hBitmap = (HBITMAP).LoadImage(hInstResource, MAKEINTRESOURCE(nBitmap), IMAGE_BITMAP, 0, 0, 0)

    plane: "BITMAP_PLANE" = None
    plane.hBitmap = hBitmap
    plane.nX = nX
    plane.nY = nY
    plane.nWidth = nWidth
    plane.nHeight = nHeight
    plane.nCurrPosX = nWidth
    plane.nCurrPosY = nHeight

    m_svPlane.push_back(plane)

    return m_svPlane.size()-1

def SetBltRateX(self, nIdx, nRate, nTotal, bErase=False */) -> None:
    if nIdx >= m_svPlane.size():
        return

    m_svPlane[nIdx].nCurrPosX = m_svPlane[nIdx].nWidth*(nRate/nTotal)

    CRect rect(m_svPlane[nIdx].nX, m_svPlane[nIdx].nY, m_svPlane[nIdx].nX+m_svPlane[nIdx].nWidth, m_svPlane[nIdx].nY+m_svPlane[nIdx].nHeight)

    InvalidateRect(rect, bErase)

def SetBltRateY(self, nIdx, nRate) -> None:
    if nIdx >= m_svPlane.size():
        return

    m_svPlane[nIdx].nCurrPosY = m_svPlane[nIdx].nHeight*nRate/100

    CRect rect(m_svPlane[nIdx].nX, m_svPlane[nIdx].nY, m_svPlane[nIdx].nX+m_svPlane[nIdx].nWidth, m_svPlane[nIdx].nY+m_svPlane[nIdx].nHeight)

    InvalidateRect(rect)

def EnableEasyMove(self, pEnable) -> None:
    m_bEasyMove = pEnable

def SetStyle(self, style) -> None:
    m_loStyle = style
    if m_loStyle == LO_RESIZE and m_hBitmap:
        SetWindowPos(0, 0, 0, m_dwWidth, m_dwHeight, SWP_NOMOVE | SWP_NOREPOSITION )


#///////////////////////////////////////////////////////////////////////////
# CBitmapDlg message handlers

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO: Add extra initialization here

    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE

def OnLButtonDown(self, nFlags, point) -> None:
    # TODO: Add your message handler code here and/or call default

    if point.x >= 0 and point.x < 536 and point.y >= 0 and point.y < 50:
        PostMessage(WM_NCLBUTTONDOWN, HTCAPTION, MAKELPARAM(point.x, point.y))


    CDialog.OnLButtonDown(nFlags, point)

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: Add your message handler code here


def OnEraseBkgnd(self, pDC) -> "BOOL":
    if not m_hBitmap:
        return False

    rect: "CRect" = None
    GetClientRect(rect)

    dc: "CDC" = None
    dc.CreateCompatibleDC(pDC)

    pbmpOldBmp = (HBITMAP).SelectObject(dc.m_hDC, m_hBitmap)

    pDC.BitBlt(0, 0, rect.Width(), rect.Height(), dc, 0, 0,SRCCOPY)


    for i in range(0, m_svPlane.size()):
        if pbmpOldBmp:
            .SelectObject(dc.m_hDC, pbmpOldBmp)
        pbmpOldBmp = (HBITMAP).SelectObject(dc.m_hDC, m_svPlane[i].hBitmap)


        pDC.StretchBlt(m_svPlane[i].nX, m_svPlane[i].nY, m_svPlane[i].nCurrPosX,m_svPlane[i].nCurrPosY, dc, 0, 0,m_svPlane[i].nCurrPosX,m_svPlane[i].nCurrPosY, SRCCOPY)

        #			pDC->BitBlt(m_svPlane[i].nX, m_svPlane[i].nY, m_svPlane[i].nWidth,m_svPlane[i].nHeight,
        #						&dc, 0, 0, SRCCOPY);


    .SelectObject(dc.m_hDC, m_hBitmap)

    return False

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting

    # TODO: Add your message handler code here

    # Do not call CDialog::OnPaint() for painting messages


def MakeWindowRgn(self) -> None:
    if not m_bTransparent:
        # Set the window region to the full window
        rc: "CRect" = None
        GetWindowRect (rc)
        rgn: "CRgn" = None
        rgn.CreateRectRgn (0, 0, rc.Width(), rc.Height())
        SetWindowRgn (rgn, True)
    else:
        # Set the region to the window rect minus the client rect
        rcWnd: "CRect" = None
        GetWindowRect (rcWnd)

        rgn: "CRgn" = None
        rgn.CreateRectRgn (rcWnd.left, rcWnd.top, rcWnd.right, rcWnd.bottom)

        rcClient: "CRect" = None
        GetClientRect (rcClient)
        ClientToScreen (rcClient)

        rgnClient: "CRgn" = None
        rgnClient.CreateRectRgn (rcClient.left, rcClient.top, rcClient.right, rcClient.bottom)

        # Subtract rgnClient from rgn
        rgn.CombineRgn (rgn, rgnClient, RGN_XOR)

        # Get a DC for the bitmap
        dcImage: "CDC" = None
        dcImage.CreateCompatibleDC (None)

        pbmpOldBmp = (HBITMAP).SelectObject(dcImage.m_hDC, m_hBitmap)

        rc: "CRect" = None
        GetClientRect (rc)

        width = rc.Width()
        height = rc.Height()

        # Use RLE (run-length) style because it goes faster.
        # Row start is where the first opaque pixel is found.  Once
        # a transparent pixel is found, a line region is created.
        # Then row_start becomes the next opaque pixel.

        dib: "CDib" = None
        dib.LoadLLE( _T( "Luncher.lle" ) )
        if dib.IsLoad():
            int nColumn,nRow,nCount
            while True:  # was: for(int i = 0 ; i < dib.m_nSize ; i+=3)  TODO(snake): figure out what this loop does
                nColumn = dib.m_pData[i]
                nRow = dib.m_pData[i+1]
                nCount = dib.m_pData[i+2]

                rgnAdd: "CRgn" = None
                rgnAdd.CreateRectRgn (rcClient.left+nRow, rcClient.top+nColumn, rcClient.left+nRow+nCount, rcClient.top+nColumn+1)
                rgn.CombineRgn (rgn, rgnAdd, RGN_OR)
        else:
            # Go through all rows
            row_start: "int" = None

            for y in range(0, height):
                # Start looking at the beginning
                row_start = 0

                # Go through all columns
                x = 0
                for x in range(0, width):
                    # If this pixel is transparent
                    if dcImage.GetPixel(x, y) == m_colTrans:
                        # If we haven't found an opaque pixel yet, keep searching
                        if row_start == x:
                            row_start += 1
                        else:
                            # We have found the start (row_start) and end (x) of
                            # an opaque line.  Add it to the region.

                            rgnAdd: "CRgn" = None
                            rgnAdd.CreateRectRgn (rcClient.left+row_start, rcClient.top+y, rcClient.left+x, rcClient.top+y+1)
                            rgn.CombineRgn (rgn, rgnAdd, RGN_OR)
                            row_start = x+1

                # If the last pixel is still opaque, make a region.
                if row_start != x:
                    rgnAdd: "CRgn" = None
                    rgnAdd.CreateRectRgn (rcClient.left+row_start, rcClient.top+y, rcClient.left+x, rcClient.top+y+1)
                    rgn.CombineRgn (rgn, rgnAdd, RGN_OR)

        SetWindowRgn (rgn, True)
