# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/ImageTextButton.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/ImageTextButton.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿ #if not defined(AFX_IMAGETEXTBUTTON_H__1830F0FD_C60B_4C36_9583_603844E90E51__INCLUDED_)
AFX_IMAGETEXTBUTTON_H__1830F0FD_C60B_4C36_9583_603844E90E51__INCLUDED_ = True

# #if _MSC_VER > 1000  (preprocessor? i barely know her)
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# ImageTextButton.h : header file
#

#///////////////////////////////////////////////////////////////////////////
# CImageTextButton window

class CImageTextButton(CButton):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    self.m_bTracking: "BOOL" = None
    self.m_bHover: "BOOL" = None

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CImageTextButton)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)


    def SetTextPosition(self, uiPos) -> None: ...
    def SetTextPosition(self, nXPos, nYPos) -> None: ...
    def SetTextColor(self, clrUpDwn, clrDisabled) -> None: ...
    def SetButtonText(self, strCaption) -> None: ...
    def SetButtonImg(self, uiImageIDU, uiImgIDD=0, uiImgIDH=0, uiImgIDDis=0) -> None: ...
    def SetFont(self, srtFntName_i, nSize_i) -> None: ...
    def __del__(self): ...

    def DrawItem(self, lpDrawItemStruct) -> None: ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #Keep the size details of the bitmap loaded
    self.m_bitmap: "BITMAP" = None
    #Keeps image list which keeps the images to be drawn for up/down and disabled states
    #of the button
    self.m_ImageList: "CImageList" = None
    #Keeps the status of the image load
    self.m_bLoaded: "BOOL" = None
    #Keeps the text to be shown in the button
    self.m_strText: "CString" = None
    #Keeps the resized rect of the button
    self.m_rectBtn: "CRect" = None
    #Keeps the up/down text color of the button
    self.m_clrCptnUpDwn: "COLORREF" = None
    #Keeps the disabled text color of the button
    self.m_clrCptnDisabled: "COLORREF" = None
    #Keeps the X position of the Text to be drawn
    self.m_nXpos: "int" = None
    #Keeps the Y position of the Text to be drawn
    self.m_nYpos: "int" = None
    #Keeps the position of the Text like
    self.m_uiPos: "UINT" = None
    self.m_Font: "CFont" = None

    #{{AFX_MSG(CImageTextButton)
    # NOTE - the ClassWizard will add and remove member functions here.
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseLeave(self, wparam, lparam) -> "afx_msg LRESULT": ...
    def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
    def OnEnable(self, bEnable) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this


    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Visual C++ will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_IMAGETEXTBUTTON_H__1830F0FD_C60B_4C36_9583_603844E90E51__INCLUDED_)
