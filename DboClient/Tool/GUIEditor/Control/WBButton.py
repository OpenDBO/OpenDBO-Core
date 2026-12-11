# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/WBButton.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/WBButton.cpp` (333 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# WBButton.cpp :
#

from stdafx import *  # noqa: F403 (it is fine)
from WBButton import *  # noqa: F403 (it is fine)
from AutoFont import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CWBButton

def __init__(self):
    m_TopHeight = 8
    m_BottomHeight = 8
    m_LeftWidth = 8
    m_RightWidth = 17
    m_State = notInited
    m_pFnt = CAutoFont("MS Sans Serif")
    m_BkColor = RGB(255,0,255)

    m_RcId = 0  # Resource ID
    m_NumofPics = 0

    m_Checked = False

def __del__(self):
    NormalBitmap.DeleteObject()
    SelectBitmap.DeleteObject()
    FocusBitmap.DeleteObject()
    DisableBitmap.DeleteObject()
    SAFE_DELETE(m_pFnt)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CWBButton)
    def ON_WM_ERASEBKGND():
        #}}AFX_MSG_MAP
        def END_MESSAGE_MAP():


            def setButtonCheck(self, Check) -> None:
                if m_Checked != Check:
                    m_Checked = Check
                    Invalidate(False)


def DrawItem(self, lpDrawItemStruct) -> None:
    xdc: "CDC" = None
    xdc.Attach( lpDrawItemStruct.hDC )
    rc: "CRect" = None
    GetClientRect(rc)
    CWBMemDC dc(xdc,rc)

    state = lpDrawItemStruct.itemState
    IsDisable = False

    if m_Checked:
        DrawBitmap( dc, select )
    elif state & ODS_FOCUS:
        DrawBitmap( dc, focus )
        if state & ODS_SELECTED:
            DrawBitmap( dc, select )
            rc.left += 5
    elif state & ODS_DISABLED:
        IsDisable = True
        DrawBitmap( dc, disable )
    else:

        DrawBitmap( dc, normal )

    imode = dc.SetBkMode(TRANSPARENT)
    pOldFnt = dc.SelectObject(m_pFnt)
    oldColor: "COLORREF" = None

    if IsDisable:
        oldColor = dc.SetTextColor( GetSysColor(COLOR_GRAYTEXT) )
        txt: "CString" = None
        GetWindowText(txt)
        dc.DrawText(txt,rc,DT_CENTER | DT_VCENTER | DT_SINGLELINE)
    else:
        txt: "CString" = None
        GetWindowText(txt)

        oldColor = dc.SetTextColor( GetSysColor(COLOR_GRAYTEXT) )

        dc.DrawText(txt,rc+1,DT_CENTER | DT_VCENTER | DT_SINGLELINE)

        oldColor = dc.SetTextColor( m_pFnt.GetFontColor() )

        dc.DrawText(txt,rc,DT_CENTER | DT_VCENTER | DT_SINGLELINE)

    dc.SetTextColor( oldColor )
    dc.SelectObject(pOldFnt)
    dc.SetBkMode(imode )



bool CWBButton.LoadBitmaps
( UINT id, int count , int TopHeight, int BottomHeight, int LeftWidth, int RightWidth )
    m_TopHeight = TopHeight
    m_BottomHeight = BottomHeight
    m_LeftWidth = LeftWidth
    m_RightWidth = RightWidth

    m_RcId = id  # Resource ID
    m_NumofPics = count


    bmp: "CBitmap" = None
    if not bmp.LoadBitmap(id):
        return False

    if not InitBitmap( bmp, NormalBitmap, 0, count ):
        return False
    if not InitBitmap( bmp, SelectBitmap, 1, count ):
        return False
    if not InitBitmap( bmp, DisableBitmap,2, count ):
        return False
    if not InitBitmap( bmp, FocusBitmap, 3, count ):
        return False

    bmp.DeleteObject()

    return True

def InitBitmap(self, src, dist, index, count) -> "bool":
    pDC = GetDC()

    memDC: "CDC" = None
    memDC.CreateCompatibleDC(pDC)

    srcDC: "CDC" = None
    srcDC.CreateCompatibleDC(pDC)

    pOldBitmap1: "CBitmap" = None
    pOldBitmap1 = srcDC.SelectObject(src)

    bmpinfo: "BITMAP" = None
    src.GetBitmap(bmpinfo)
    bmpWidth = bmpinfo.bmWidth / count
    bmpHeight = bmpinfo.bmHeight
    orix = bmpWidth * index

    rc: "CRect" = None
    GetClientRect(rc)

    pOldBitmap2: "CBitmap" = None
    dist.DeleteObject()
    dist.CreateCompatibleBitmap(pDC,rc.Width(),rc.Height())
    pOldBitmap2 = memDC.SelectObject(dist)

    # lefttop,leftbottom,righttop,rightbottom
    if not memDC.BitBlt(0,0,m_LeftWidth, m_TopHeight, srcDC,orix,0,SRCCOPY):
        return False


    if not memDC.BitBlt(0,rc.bottom - m_BottomHeight,m_LeftWidth, m_BottomHeight, srcDC,orix,bmpHeight - m_BottomHeight,SRCCOPY):
        return False


    if not memDC.BitBlt(rc.right - m_RightWidth, 0 ,m_RightWidth, m_TopHeight, srcDC,orix + bmpWidth - m_RightWidth,0,SRCCOPY):
        return False


    if not memDC.BitBlt(rc.right - m_RightWidth,rc.bottom - m_BottomHeight,m_RightWidth,m_BottomHeight, srcDC,orix + bmpWidth - m_RightWidth,bmpHeight - m_BottomHeight,SRCCOPY):
        return False

    # entireimage
    memDC.StretchBlt(m_LeftWidth, m_TopHeight, rc.Width() - ( m_LeftWidth + m_RightWidth ) , rc.Height() - ( m_TopHeight + m_BottomHeight) , srcDC, orix + m_LeftWidth, m_TopHeight, bmpWidth - ( m_LeftWidth + m_RightWidth ) , bmpHeight - ( m_TopHeight + m_BottomHeight ) ,SRCCOPY)


    # topbar,bottombar( Stretch )
    memDC.StretchBlt(m_LeftWidth,0, rc.Width() - (m_LeftWidth + m_RightWidth), m_TopHeight, srcDC,orix + m_LeftWidth, 0, bmpWidth - ( m_LeftWidth + m_RightWidth) , m_TopHeight,SRCCOPY)

    memDC.StretchBlt(m_LeftWidth, rc.bottom - m_BottomHeight, rc.Width() - ( m_LeftWidth + m_RightWidth), m_BottomHeight, srcDC,orix + m_LeftWidth,bmpHeight - m_BottomHeight,bmpWidth - ( m_LeftWidth + m_RightWidth) , m_BottomHeight,SRCCOPY )


    # sidebar ( STretch? )
    memDC.StretchBlt(0,m_TopHeight,m_LeftWidth,rc.bottom - m_TopHeight - m_BottomHeight , srcDC, orix,m_TopHeight, m_LeftWidth, bmpHeight - ( m_TopHeight + m_BottomHeight ) ,SRCCOPY)

    memDC.StretchBlt(rc.right - m_RightWidth ,m_TopHeight,m_RightWidth,rc.bottom - m_TopHeight - m_BottomHeight , srcDC, orix + bmpWidth - m_RightWidth,m_TopHeight, m_RightWidth, bmpHeight - m_TopHeight - m_BottomHeight ,SRCCOPY)

    srcDC.SelectObject(pOldBitmap1)
    memDC.SelectObject(pOldBitmap2)

    ReleaseDC(pDC)
    ReleaseDC(srcDC)
    ReleaseDC(memDC)

    m_State = FileLoaded

    return True


def DrawBitmap(self, pDC, mode) -> None:
    if m_State < FileLoaded:
        return

    rc: "CRect" = None
    GetClientRect(rc)

    crOldBack = pDC.SetBkColor(RGB(255,255,255))
    crOldText = pDC.SetTextColor(RGB(0,0,0))
    CDC dcImage, dcTrans

    # Create two memory dcs for the image and the mask
    dcImage.CreateCompatibleDC(pDC)
    dcTrans.CreateCompatibleDC(pDC)

    # Select the image into the appropriate dc
    pOldBitmapImage: "CBitmap" = None
    match mode:
        case normal:
            pOldBitmapImage = dcImage.SelectObject(NormalBitmap)
        break
        case select:
            pOldBitmapImage = dcImage.SelectObject(SelectBitmap)
        break
        case focus:
            pOldBitmapImage = dcImage.SelectObject(FocusBitmap)
        break
        case disable:
            pOldBitmapImage = dcImage.SelectObject(DisableBitmap)
        break
        case _:
            return

    # Create the mask bitmap
    bitmapTrans: "CBitmap" = None
    nWidth = rc.Width()
    nHeight = rc.Height()
    bitmapTrans.CreateBitmap(nWidth, nHeight, 1, 1, None)

    # Select the mask bitmap into the appropriate dc
    pOldBitmapTrans = dcTrans.SelectObject(bitmapTrans)

    # Build mask based on transparent colour
    dcImage.SetBkColor(m_BkColor)
    dcTrans.BitBlt(0, 0, nWidth, nHeight, dcImage, 0, 0, SRCCOPY)

    # Do the work - True Mask method - cool if not actual display
    pDC.BitBlt(0, 0, nWidth, nHeight, dcImage, 0, 0, SRCINVERT)
    pDC.BitBlt(0, 0, nWidth, nHeight, dcTrans, 0, 0, SRCAND)
    pDC.BitBlt(0, 0, nWidth, nHeight, dcImage, 0, 0, SRCINVERT)

    # Restore settings
    dcImage.SelectObject(pOldBitmapImage)
    dcTrans.SelectObject(pOldBitmapTrans)
    pDC.SetBkColor(crOldBack)
    pDC.SetTextColor(crOldText)



def OnEraseBkgnd(self, pDC) -> "BOOL":
    return False

def SetButtonDef(self, TopHeight, BottomHeight, LeftWidth, RightWidth) -> None:
    m_TopHeight = TopHeight
    m_BottomHeight = BottomHeight
    m_LeftWidth = LeftWidth
    m_RightWidth = RightWidth

    if m_RcId != 0 and m_NumofPics != 0:
        LoadBitmaps(m_RcId,m_NumofPics,TopHeight,BottomHeight,LeftWidth,RightWidth)


def SetTextFont(self, fnt) -> None:

    lf: "LOGFONT" = None
    fnt.GetLogFont(lf)
    SAFE_DELETE(m_pFnt)
    m_pFnt = CAutoFont(lf)

def SetFontColor(self, color) -> None:
    m_pFnt.SetFontColor(color)
    UpdateWindow()
