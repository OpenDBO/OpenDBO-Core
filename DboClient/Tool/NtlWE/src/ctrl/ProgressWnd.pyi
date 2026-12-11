# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/ProgressWnd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/ProgressWnd.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ProgressWnd.h : header file
#
# Written by Chris Maunder (cmaunder@mail.com)
# Copyright 1998.
#
# CProgressWnd is a drop-in popup progress window for use in
# programs that a time consuming. Check out the accompanying HTML
# doc file for details.
#
# This code may be used in compiled form in any way you desire. This
# file may be redistributed by any means PROVIDING it is not sold for
# profit without the authors written consent, and providing that this
# notice and the authors name is included. If the source code in
# this file is used in any commercial application then an email to
# me would be nice.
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


# #ifndef _INCLUDE_PROGRESSWND_H  (preprocessor? i barely know her)
_INCLUDE_PROGRESSWND_H = True

#///////////////////////////////////////////////////////////////////////////
# CProgressWnd window

class CProgressWnd(CWnd):
    # Construction/Destruction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pParent, pszTitle, bSmooth=False): ...
    def __del__(self): ...

    def Create(self, pParent, pszTitle, bSmooth=False) -> "BOOL": ...
    def GoModal(self, pszTitle=_T("Progress"), bSmooth=False) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def CommonConstruct(self) -> None: ...

    # Operations
    # public:  (we are all consenting adults here)
    def SetRange(self, nLower, nUpper, nStep=1) -> None: ...
    # Set range and step size
    def OffsetPos(self, nPos) -> "int": ...  # Same as CProgressCtrl
    def StepIt(self) -> "int": ...  #    "
    def SetStep(self, nStep) -> "int": ...  #    "
    def SetPos(self, nPos) -> "int": ...  #    "

    def SetText(self, fmt, *args) -> None: ...  # Set text in text area
    def GetText(self, _pText) -> "VOID": ...  # Get text in text area

    def Clear(self) -> None: ...  # Clear text, reset bar
    def Hide(self) -> None: ...  # Hide window
    def Show(self) -> None: ...  # Show window

    def Cancelled(self) -> "BOOL":  # Was "Cancel" hit?
        return m_bCancelled

    def SetWindowSize(self, nNumTextLines, nWindowWidth=390) -> None: ...

    def PeekAndPump(self, bCancelOnESCkey=False) -> None: ...  # Message pumping for modal operation

    # Implementation
    # protected:  (we are all consenting adults here)
    def GetPreviousSettings(self) -> None: ...
    def SaveCurrentSettings(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_bCancelled: "BOOL" = None
    self.m_bModal: "BOOL" = None
    self.m_bPersistantPosition: "BOOL" = None
    int m_nPrevPos, m_nPrevPercent
    self.m_nStep: "int" = None
    int m_nMaxValue, m_nMinValue
    self.m_nNumTextLines: "int" = None

    self.m_Text: "CStatic" = None
    self.m_wndProgress: "CProgressCtrl" = None
    self.m_CancelButton: "CButton" = None
    CString m_strTitle,
    m_strCancelLabel
    self.m_font: "CFont" = None

    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CProgressWnd)
    # public:  (we are all consenting adults here)
    def DestroyWindow(self) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CProgressWnd)
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    #}}AFX_MSG
    def OnCancel(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this


    # #endif
    #///////////////////////////////////////////////////////////////////////////
