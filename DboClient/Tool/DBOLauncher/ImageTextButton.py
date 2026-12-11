# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/ImageTextButton.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncher/ImageTextButton.cpp` (292 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ImageTextButton.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ImageTextButton import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_nXpos(-1),
m_nYpos(-1),
m_uiPos(DT_SINGLELINE | DT_CENTER | DT_VCENTER),
m_bLoaded(False),
m_clrCptnUpDwn(RGB(255,255,255)),
m_clrCptnDisabled(RGB(255,255,255))
    m_bHover = False
    m_bTracking = False

def __del__(self):
    m_ImageList.DeleteImageList()
    m_Font.DeleteObject()


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CImageTextButton)
    # NOTE - the ClassWizard will add and remove mapping macros here.
    def ON_WM_SETFOCUS():
        def ON_WM_ENABLE():
            def ON_WM_MOUSEMOVE():
                def ON_MESSAGE(arg0, arg1):

                    #}}AFX_MSG_MAP
                    def END_MESSAGE_MAP():

                        #///////////////////////////////////////////////////////////////////////////
                        # CImageTextButton message handlers

                        def DrawItem(self, lpDrawItemStruct) -> None:
                            if lpDrawItemStruct.CtlType != ODT_BUTTON:
                                return
                            #To keep the text color
                            clrText: "COLORREF" = None

                            nImgCount = 0
                            #Keeps the index of the image(based on 0) to be drawn
                            nPosImg = 0

                            pDC = CDC.FromHandle( lpDrawItemStruct.hDC )
                            if not m_bLoaded:
                                m_rectBtn = lpDrawItemStruct.rcItem
                            else:
                                #Gets the number of image in the image list
                                nImgCount = m_ImageList.GetImageCount()
                                .SetWindowPos(lpDrawItemStruct.hwndItem,None,m_rectBtn.left,m_rectBtn.top,m_bitmap.bmWidth,m_bitmap.bmHeight,SWP_NOMOVE)


                            pDC.DrawFrameControl( m_rectBtn ,DFC_BUTTON , DFCS_BUTTONPUSH|DFCS_PUSHED)
                            #if( m_bLoaded )
                            if True:  # scoped block (python does not have those, so here is an if)
                                if ODS_DISABLED & lpDrawItemStruct.itemState:
                                    if m_bLoaded:
                                        nPosImg = 3
                                    clrText = m_clrCptnDisabled
                                elif ODS_SELECTED & lpDrawItemStruct.itemState:
                                    if m_bLoaded:
                                        if 2 <= nImgCount:
                                            nPosImg = 1
                                        else:
                                            nPosImg =0
                                    clrText = m_clrCptnUpDwn
                                else:

                                    if m_bLoaded:
                                        if m_bHover:
                                            nPosImg = 2
                                        else:
                                            nPosImg =0
                                    clrText = m_clrCptnUpDwn

                                if m_bLoaded:
                                    #Draw the image in to the DC
                                    m_ImageList.DrawIndirect( pDC , nPosImg , CPoint( m_rectBtn.left,m_rectBtn.top ), CSize( m_bitmap.bmWidth , m_bitmap.bmHeight ), CPoint( 0 , 0 ) , ILD_NORMAL )
                            if not m_strText.IsEmpty():
                                pDC.SetBkMode(TRANSPARENT)
                                pDC.SetTextColor( clrText)

                                hOldFont = None
                                #Sets the font
                                if m_Font.GetSafeHandle() != None:
                                    hOldFont =pDC.SelectObject(m_Font.GetSafeHandle())
                                if m_nYpos!=-1 and m_nXpos!=-1:
                                    pDC.TextOut(m_nXpos,m_nYpos,m_strText)
                                else:
                                    pDC.DrawText( m_strText, m_rectBtn , m_uiPos)
                                #Reset the old font
                                if hOldFont != None:
                                    pDC.SelectObject(hOldFont)
def SetButtonImg(self, uiImageIDU, uiImgIDD=0 */, uiImgIDH=0 */, uiImgIDDis=0 */) -> None:
    bitmapImage: "CBitmap" = None
    if m_bLoaded:
        m_ImageList.DeleteImageList()
        m_bLoaded = False
    #Loading Bitmap
    if bitmapImage.LoadBitmap( uiImageIDU ):

        bitmapImage.GetObject( len( m_bitmap ) , m_bitmap )
        m_rectBtn.top =0
        m_rectBtn.left =0
        m_rectBtn.right = m_bitmap.bmWidth
        m_rectBtn.bottom =m_bitmap.bmHeight

        if m_ImageList.Create( m_bitmap.bmWidth , m_bitmap.bmHeight , ILC_COLORDDB, 1 , 2 ):
            m_ImageList.Add( bitmapImage ,bitmapImage)
            if 0 !=uiImgIDD:
                bitmapImage.DeleteObject()
                bitmapImage.LoadBitmap( uiImgIDD )
                m_ImageList.Add( bitmapImage ,bitmapImage)

            if 0 !=uiImgIDH:
                bitmapImage.DeleteObject()
                bitmapImage.LoadBitmap( uiImgIDH )
                m_ImageList.Add( bitmapImage ,bitmapImage)

            if 0 != uiImgIDDis:
                bitmapImage.DeleteObject()
                bitmapImage.LoadBitmap( uiImgIDDis )
                m_ImageList.Add( bitmapImage ,bitmapImage)

            bitmapImage.DeleteObject()
            m_bLoaded = True

def SetButtonText(self, strCaption) -> None:
    m_strText = strCaption

def OnSetFocus(self, pOldWnd) -> None:
    CButton.OnSetFocus(pOldWnd)

    # TODO: Add your message handler code here
    Invalidate(True)
def OnEnable(self, bEnable) -> None:
    CButton.OnEnable(bEnable)

    # TODO: Add your message handler code here
    Invalidate(True)
#Function used for setting the position of the Text in the button according X y position
def SetTextPosition(self, nXPos, nYPos) -> None:
    m_nXpos = nXPos
    m_nYpos = nYPos

#Function used for setting the position of the Text in the button according to the center, left etc
def SetTextPosition(self, uiPos) -> None:
    m_uiPos = uiPos
def SetTextColor(self, clrUpDwn, clrDisabled) -> None:
    m_clrCptnUpDwn = clrUpDwn
    m_clrCptnDisabled = clrDisabled

def SetFont(self, srtFntName_i, nSize_i) -> None:
    lfCtrl = [0]
    lfCtrl.lfOrientation = 0
    lfCtrl.lfEscapement = 0

    lfCtrl.lfHeight = nSize_i

    lfCtrl.lfItalic = False
    lfCtrl.lfUnderline = False
    lfCtrl.lfStrikeOut = False

    lfCtrl.lfCharSet = DEFAULT_CHARSET
    lfCtrl.lfQuality = DEFAULT_QUALITY
    lfCtrl.lfOutPrecision = OUT_DEFAULT_PRECIS
    lfCtrl.lfPitchAndFamily = DEFAULT_PITCH
    _tcscpy(lfCtrl.lfFaceName, srtFntName_i)

    #Normal Font
    lfCtrl.lfWeight = FW_NORMAL
    m_Font.CreateFontIndirect( lfCtrl)

def OnMouseMove(self, nFlags, point) -> None:
    #	TODO: Add your message handler code here and/or call default

    if not m_bTracking:
        tme: "TRACKMOUSEEVENT" = None
        tme.cbSize = len(tme)
        tme.hwndTrack = m_hWnd
        tme.dwFlags = TME_LEAVE
        tme.dwHoverTime = 1
        m_bTracking = _TrackMouseEvent(tme)

    if not (nFlags & MK_LBUTTON):
        if not m_bHover:
            Invalidate(False)

        m_bHover = True


    CButton.OnMouseMove(nFlags, point)


def OnMouseLeave(self, wparam, lparam) -> "LRESULT":
    if m_bHover:
        Invalidate(False)

    m_bHover = False
    m_bTracking = False

    return 0
