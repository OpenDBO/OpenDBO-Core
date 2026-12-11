# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/SXbutton.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/SXbutton.cpp` (397 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SXButton.cpp : implementation file
# Michael Santoro - msantoro@telerama.lm.com
#
#/////////////////////////////////////////////////////////////

from stdafx import *  # noqa: F403 (it is fine)

from SXButton import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CSXButton

def __init__(self):
    m_bColorTab = False

    m_hIcon = 0
    m_hBitmap = 0
    m_hBitmapDisabled = 0

    m_bDefault = False
    m_nOldState = 0
    m_nOldAction = 0

    m_nImageOffsetFromBorder = 4
    m_nTextOffsetFromImage = 8
    m_bUseOffset = True

def __del__(self):
    if m_hIcon != 0:
        DeleteObject( m_hIcon )
    if m_hBitmap != 0:
        DeleteObject( m_hBitmap )
    if m_hBitmapDisabled != 0:
        DeleteObject( m_hBitmapDisabled )


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CSXButton)
    #}}AFX_MSG_MAP
    def END_MESSAGE_MAP():


        def Redraw(self) -> None:
            if m_hWnd != None:
                Invalidate()

#
#	Various Attribute setting functions
#

#	Image functions
def SetIcon(self, nID, nWidth, nHeight) -> "BOOL":
    # GS980730 added AfxFindResourceHandle to make MFC find resources in DLLs too...
    hInstResource = AfxFindResourceHandle(MAKEINTRESOURCE(nID), RT_GROUP_ICON)
    m_hIcon = (HICON).LoadImage(hInstResource, MAKEINTRESOURCE(nID), IMAGE_ICON, nWidth, nHeight, 0)

    if m_hIcon == 0:
        return False

    m_nImageWidth = nWidth
    m_nImageHeight = nHeight

    m_hBitmap = 0

    Redraw()

    return True

def SetBitmap(self, nID, nWidth, nHeight) -> "BOOL":
    return SetBitmapCommon( nID, nWidth, nHeight, 0, False /* no mask */ )

def SetMaskedBitmap(self, nID, nWidth, nHeight, crTransparentMask) -> "BOOL":
    return SetBitmapCommon( nID, nWidth, nHeight, crTransparentMask, True /* mask */ )

def SetBitmapCommon(self, nID, nWidth, nHeight, crTransparentMask, bUseMask) -> "BOOL":
    # GS980730 added AfxFindResourceHandle to make MFC find resources in DLLs too...
    hInstResource = AfxFindResourceHandle(MAKEINTRESOURCE(nID), RT_BITMAP)

    # If it is not a masked bitmap, just go through the
    # motions as if it was, but set then number of color mappings to 0

    mapColor: "COLORMAP" = None
    mapColor.from = crTransparentMask
    mapColor.to = .GetSysColor( COLOR_BTNFACE )
    bmTemp = (HBITMAP).CreateMappedBitmap(hInstResource, nID, IMAGE_BITMAP, mapColor, bUseMask ? 1 : 0 )
    m_hBitmap = (HBITMAP).CopyImage( bmTemp, IMAGE_BITMAP, nWidth, nHeight, LR_COPYDELETEORG )

    # Create disabled bitmap.  We need to make the masked area white so
    # it will appear transparent when the bitmap is rendered as an
    # 'embossed' (disabled) image in DrawItem() below.  Since DrawState
    # converts the image to monochrome, white is transparent, black is
    # graphics data.
    mapColor.to = RGB( 255, 255, 255 )
    bmTemp = (HBITMAP).CreateMappedBitmap(hInstResource, nID, IMAGE_BITMAP, mapColor, bUseMask ? 1 : 0 )
    m_hBitmapDisabled = (HBITMAP).CopyImage( bmTemp, IMAGE_BITMAP, nWidth, nHeight, LR_COPYDELETEORG )

    if m_hBitmap == 0 or m_hBitmapDisabled == 0:
        return False

    m_nImageWidth = nWidth
    m_nImageHeight = nHeight

    m_hIcon = 0

    Redraw()

    return True

def SetColorTab(self, crTab) -> None:
    m_bColorTab = True
    m_crColorTab = crTab

    Redraw()

def SetDefaultButton(self, bState) -> "BOOL":
    pDialog = GetOwner()
    #	ASSERT( pDialog->IsKindOf( RUNTIME_CLASS( CDialog ) ) );

    pDialog.SetDefID( GetDlgCtrlID() )

    bPrevious = m_bDefault
    m_bDefault = bState

    Redraw()

    # Return previous state
    return bPrevious

#	Positioning Functions
def SetImageOffset(self, nPixels) -> "int":
    nPrevious = m_nImageOffsetFromBorder

    m_bUseOffset = True
    m_nImageOffsetFromBorder = nPixels

    Redraw()

    return nPrevious

def SetTextOffset(self, nPixels) -> "int":
    nPrevious = m_nTextOffsetFromImage

    m_bUseOffset = True
    m_nTextOffsetFromImage = nPixels

    Redraw()

    return nPrevious

def SetImagePos(self, p) -> "CPoint":
    pointPrevious = m_pointImage

    m_bUseOffset = False
    m_pointImage = p

    Redraw()

    return pointPrevious
def SetTextPos(self, p) -> "CPoint":
    pointPrevious = m_pointText

    m_bUseOffset = False
    m_pointText = p

    Redraw()

    return pointPrevious

#	Centering a point helper function
def CheckPointForCentering(self, p, nWidth, nHeight) -> None:
    rectControl: "CRect" = None
    GetClientRect( rectControl )

    if p.x == SXBUTTON_CENTER:
        p.x = ( ( rectControl.Width() - nWidth ) >> 1 )
    if p.y == SXBUTTON_CENTER:
        p.y = ( ( rectControl.Height() - nHeight ) >> 1 )


#
#	Owner Draw function, the grand-daddy
#
def DrawItem(self, lpDIS) -> None:
    pDC = CDC.FromHandle(lpDIS.hDC)

    CRect rectControl( lpDIS.rcItem )

    nOffset = 0  # For position adjustment of a pushed button
    nFrameStyle = 0
    bDRAWFOCUSONLY = False  # Optimize a bit
    nStateFlag: "int" = None  # Normal or Disabled
    hBitmapToDraw: "HBITMAP" = None  # Normal or Disabled bitmap (not used if uses icon)

    nNewState = lpDIS.itemState
    nNewAction = lpDIS.itemAction

    #	Find out what state the control and set some drawing flags
    #	according to the state.
    if nNewState & ODS_SELECTED:
        nFrameStyle = DFCS_PUSHED
        #nOffset += 1;

    if nNewState & ODS_DISABLED:
        nStateFlag = DSS_DISABLED
        hBitmapToDraw = m_hBitmapDisabled
    else:
        nStateFlag = DSS_NORMAL
        hBitmapToDraw = m_hBitmap

    # If only the focus is changing, don't redraw the whole control
    if nNewAction == ODA_FOCUS:
        bDRAWFOCUSONLY = True

    # If this is the defualt button, deflate the control so everything
    # we do below (icon, text, focus ) is adjusted properly
    if m_bDefault:
        rectControl.DeflateRect( 1, 1 )

    if not bDRAWFOCUSONLY:
        #
        # Draw 'default button' rectangle
        #
        if m_bDefault:  # Can't use ODS_DEFAULT w/owner draw!!
            pOldPen = pDC.SelectStockObject(BLACK_PEN)

            pDC.Rectangle( lpDIS.rcItem )  # don't use deflated rectangle
            pDC.SelectObject( pOldPen )

        #
        #	Draw button frame
        #
        pDC.DrawFrameControl(rectControl, DFC_BUTTON, DFCS_BUTTONPUSH | nFrameStyle)

        #
        #	Draw color tab
        #
        if m_bColorTab:
            penTab: "CPen" = None

            COLORTABSIZE = 8
            if penTab.CreatePen( PS_SOLID, 1, m_crColorTab):
                pOldPen = pDC.SelectObject( penTab )

                nXOffset = rectControl.left+1 + nOffset
                nYOffset = rectControl.top+1 + nOffset
                for nStep in range(0, COLORTABSIZE):
                    pDC.MoveTo( nXOffset, nYOffset + nStep )
                    pDC.LineTo( nXOffset + (COLORTABSIZE-nStep)-1, nYOffset + nStep )

                pDC.SelectObject( pOldPen )

        #	Get control text
        strTitle: "CString" = None
        self.GetWindowText(strTitle)

        #
        #	Draw Image
        #
        if HasImage():
            pt: "CPoint" = None

            if m_bUseOffset:
                pt.x = strTitle.IsEmpty() ? SXBUTTON_CENTER : rectControl.left + m_nImageOffsetFromBorder
                pt.y = SXBUTTON_CENTER
            else:
                pt = m_pointImage

            CheckPointForCentering( pt, m_nImageWidth, m_nImageHeight )

            pt.Offset( nOffset, nOffset )

            if m_hIcon:
                pDC.DrawState( pt, CSize(m_nImageWidth, m_nImageHeight), m_hIcon, DST_ICON | nStateFlag, None )
            elif m_hBitmap:
                pDC.DrawState( pt, CSize(m_nImageWidth, m_nImageHeight), hBitmapToDraw, DST_BITMAP | nStateFlag )

        #
        #	Draw Text
        #
        if not strTitle.IsEmpty():
            pt: "CPoint" = None
            sizeText = pDC.GetTextExtent(strTitle)

            if m_bUseOffset:
                rcClient: "CRect" = None
                GetClientRect(rcClient)
                pt.x = not HasImage() ? SXBUTTON_CENTER :
                    pass  # TODO(snake): port the rest of this
                m_nImageWidth + m_nTextOffsetFromImage + m_nImageOffsetFromBorder +
                (max(0,rcClient.Width()-(m_nImageWidth + m_nTextOffsetFromImage + m_nImageOffsetFromBorder)-sizeText.cx)/2)
                #				pt.x = !HasImage() ? SXBUTTON_CENTER : m_nImageWidth + m_nTextOffsetFromImage + m_nImageOffsetFromBorder;
                pt.y = SXBUTTON_CENTER
            else:
                pt = m_pointText

            #	If we are centering the text vertically, it looks best of we
            #	center based on the height of the text, then move it up 1 more pixel
            nOffsetFixY = pt.y == SXBUTTON_CENTER ? -1 : 0

            CheckPointForCentering( pt, sizeText.cx, sizeText.cy )

            pt.Offset( nOffset, nOffset + nOffsetFixY )

            pDC.DrawState( pt, CSize(0,0), strTitle, DST_PREFIXTEXT|nStateFlag, True, 0, None )

    # End !focus only

    #
    #	Draw focus rectange
    #
    #
    # if( !( nNewState & ODS_DISABLED ) )	// Make sure it's not disabled
    # {
    # // Redraw the focus if:
    # //		1. There is a change in focus state
    # // OR	2. The entire control was just redrawn and Focus is set
    # if( ( nNewState & ODS_FOCUS ) ^ ( m_nOldState & ODS_FOCUS ) || ( !bDRAWFOCUSONLY && ( nNewState & ODS_FOCUS ) ) )
    # {
    #
    # #define FOCUSOFFSET 3
    # CRect rect( rectControl );
    #
    # // As control gets smaller, decrease focus size
    # int nDeflate = min( FOCUSOFFSET, min( rect.Width(), rect.Height() ) >> 2 );
    # rect.DeflateRect( nDeflate, nDeflate);
    # pDC->DrawFocusRect(&rect);
    # }
    # }
    m_nOldAction = nNewAction
    m_nOldState = nNewState
