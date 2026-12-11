# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/scbarcf.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/scbarcf.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#///////////////////////////////////////////////////////////////////////
#
# CSizingControlBarCF          Version 2.42
#
# Created: Dec 21, 1998        Last Modified: Feb 10, 2000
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

# #if !defined(__SCBARCF_H__)  (preprocessor? i barely know her)
__SCBARCF_H__ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000
# scbarcf.h : header file
#
#///////////////////////////////////////////////////////////////////////
# CSizingControlBarCF

# #ifndef baseCSizingControlBarCF
baseCSizingControlBarCF = CSizingControlBarG
# #endif

class CSizingControlBarCF(baseCSizingControlBarCF):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Construction
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Overridables
    def OnUpdateCmdUI(self, pTarget, bDisableIfNoHndler) -> None: ...

    # Implementation
    # protected:  (we are all consenting adults here)
    # implementation helpers
    def NcPaintGripper(self, pDC, rcClient) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_bActive: "BOOL" = None  # a child has focus
    self.m_sFontFace: "CString" = None

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CSizingControlBarCF)
    #}}AFX_MSG
    def OnSetText(self, wParam, lParam) -> "afx_msg LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////

    # #endif // !defined(__SCBARCF_H__)
