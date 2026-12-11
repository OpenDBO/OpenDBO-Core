# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/scbarg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/scbarg.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#///////////////////////////////////////////////////////////////////////
#
# CSizingControlBarG           Version 2.42
#
# Created: Jan 24, 1998        Last Modified: Feb 10, 2000
#
# See the official site at www.datamekanix.com for documentation and
# the latest news.
#
#///////////////////////////////////////////////////////////////////////
# Copyright (C) 1998-2000 by Cristi Posea. All rights reserved.
#
# This code is free for personal and commercial use, providing this
# notice remains intact in the source files and all eventual changes are
# clearly marked with comments.
#
# You must obtain the author's consent before you can include this code
# in a software library.
#
# No warrantee of any kind, express or implied, is included with this
# software; use at your own risk, responsibility for damages (if any) to
# anyone resulting from the use of this software rests entirely with the
# user.
#
# Send bug reports, bug fixes, enhancements, requests, flames, etc. to
# cristi@datamekanix.com or post them at the message board at the site.
#///////////////////////////////////////////////////////////////////////

# #if !defined(__SCBARG_H__)  (preprocessor? i barely know her)
__SCBARG_H__ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000


#///////////////////////////////////////////////////////////////////////
# CSCBButton (button info) helper class

class CSCBButton:
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Move(self, ptTo) -> None:
        ptOrg = ptTo
    def GetRect(self) -> "CRect":
        return CRect(ptOrg, CSize(11, 11))
    def Paint(self, pDC) -> None: ...

    self.bPushed: "BOOL" = None
    self.bRaised: "BOOL" = None

    # protected:  (we are all consenting adults here)
    self.ptOrg: "CPoint" = None

#///////////////////////////////////////////////////////////////////////
# CSizingControlBar control bar

# #ifndef baseCSizingControlBarG
baseCSizingControlBarG = CSizingControlBar
# #endif

class CSizingControlBarG(baseCSizingControlBarG):
    def DECLARE_DYNAMIC(self, arg1): ...

    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)
    def HasGripper(self) -> "BOOL": ...

    # Operations
    # public:  (we are all consenting adults here)

    # Overridables
    def OnUpdateCmdUI(self, pTarget, bDisableIfNoHndler) -> None: ...

    # Overrides
    # public:  (we are all consenting adults here)
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CSizingControlBarG)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    # implementation helpers
    def NcPaintGripper(self, pDC, rcClient) -> None: ...
    def NcCalcClient(self, pRc, nDockBarID) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_cyGripper: "int" = None

    self.m_biHide: "CSCBButton" = None

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CSizingControlBarG)
    def OnNcHitTest(self, point) -> "afx_msg LRESULT": ...
    def OnNcLButtonUp(self, nHitTest, point) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # #endif // !defined(__SCBARG_H__)
