# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/TextProgressCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/TextProgressCtrl.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_TEXTPROGRESSCTRL_H__4C78DBBE_EFB6_11D1_AB14_203E25000000__INCLUDED_)  (preprocessor? i barely know her)
AFX_TEXTPROGRESSCTRL_H__4C78DBBE_EFB6_11D1_AB14_203E25000000__INCLUDED_ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000

# TextProgressCtrl.h : header file
#
# Written by Chris Maunder (cmaunder@mail.com)
# Copyright 1998.
#
# TextProgressCtrl is a drop-in replacement for the standard
# CProgressCtrl that displays text in a progress control.
#
# This code may be used in compiled form in any way you desire. This
# file may be redistributed by any means PROVIDING it is not sold for
# profit without the authors written consent, and providing that this
# notice and the authors name is included. If the source code in
# this file is used in any commercial application then an email to
# the me would be nice.
#
# This file is provided "as is" with no expressed or implied warranty.
# The author accepts no liability if it causes any damage to your
# computer, causes your pet cat to fall ill, increases baldness or
# makes you car start emitting strange noises when you start it up.
#
# Expect bugs.
#
# Please use and enjoy. Please let me know of any bugs/mods/improvements
# that you have found/implemented and I will fix/incorporate them into this
# file.


#///////////////////////////////////////////////////////////////////////////
# To set the text colour:
#     call SetTextColour(COLORREF crTextClr)
#     or   SendMessage (m_hwnd, PBM_SETTXTCOLOR, 0, (LPARAM)crTextClr)
PBM_SETTEXTCOLOR = WM_USER + 100

# To show or hide text:
#     call SetShowText(BOOL bShow)
#     or   SendMessage(m_hWnd, PBM_SETSHOWTEXT, (WPARAM)bShow, 0)
PBM_SETSHOWTEXT = WM_USER + 101

#///////////////////////////////////////////////////////////////////////////
# CTextProgressCtrl window

class CTextProgressCtrl(CProgressCtrl):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)
    #    int  SetPos(int nPos);
    #    int  StepIt();
    #    void SetRange(int nLower, int nUpper);
    #    void GetRange(int& nLower, int& nUpper) const;
    #    int  OffsetPos(int nPos);
    #    int  SetStep(int nStep);

    def SetShowText(self, bShow) -> None: ...

    def SetBarColour(self, crBarClr=CLR_DEFAULT) -> "COLORREF": ...
    def GetBarColour(self) -> "COLORREF": ...
    def SetBgColour(self, crBgClr=CLR_DEFAULT) -> "COLORREF": ...
    def GetBgColour(self) -> "COLORREF": ...
    def SetTextColour(self, crTextClr=CLR_DEFAULT) -> "COLORREF": ...
    def GetTextColour(self) -> "COLORREF": ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CTextProgressCtrl)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    self.m_crTextClr: "COLORREF" = None
    int m_nPos,
    m_nStepSize,
    m_nMax,
    m_nMin
    self.m_strText: "CString" = None
    self.m_bShowText: "BOOL" = None
    self.m_nBarWidth: "int" = None
    COLORREF m_crBarClr,
    m_crBgClr

    #{{AFX_MSG(CTextProgressCtrl)
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    #}}AFX_MSG
    #afx_msg LRESULT OnSetText(UINT, LPCTSTR szText);
    def OnSetText(self, arg1, szText) -> "afx_msg LRESULT": ...
    def OnGetText(self, cchTextMax, szText) -> "afx_msg LRESULT": ...
    def OnGetPos(self, arg1, arg2) -> "afx_msg LRESULT": ...
    def OnSetPos(self, newPos, arg2) -> "afx_msg LRESULT": ...
    def OnStepIt(self, arg1, arg2) -> "afx_msg LRESULT": ...
    def OnSetRange(self, arg1, range) -> "afx_msg LRESULT": ...
    def OnSetRange32(self, lower, higher) -> "afx_msg LRESULT": ...
    def OnGetRange(self, Type, PBRange) -> "afx_msg LRESULT": ...
    def OnOffsetPos(self, Incr, arg2) -> "afx_msg LRESULT": ...
    def OnSetStep(self, size, arg2) -> "afx_msg LRESULT": ...
    def OnSetBarColor(self, arg1, Colour) -> "afx_msg LRESULT": ...
    def OnSetBkColor(self, arg1, Colour) -> "afx_msg LRESULT": ...
    def OnSetTextColor(self, arg1, Colour) -> "afx_msg LRESULT": ...
    def OnSetShowText(self, bShow, arg2) -> "afx_msg LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Developer Studio will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_TEXTPROGRESSCTRL_H__4C78DBBE_EFB6_11D1_AB14_203E25000000__INCLUDED_)
