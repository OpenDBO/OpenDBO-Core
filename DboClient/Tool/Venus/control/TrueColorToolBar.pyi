# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/TrueColorToolBar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/TrueColorToolBar.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# =========================================================================
# ====                                                                     ====
# ====                          D C U t i l i t y                          ====
# ====                                                                     ====
# =============================================================================
# ====                                                                     ====
# ====    File name           :  TrueColorToolBar.h                        ====
# ====    Project name        :  Tester                                    ====
# ====    Project number      :  ---                                       ====
# ====    Creation date       :  13/1/2003                                 ====
# ====    Author(s)           :  Dany Cantin                               ====
# ====                                                                     ====
# ====                  Copyright ?DCUtility  2003                        ====
# ====                                                                     ====
# =============================================================================
# ===========================================================================


# #ifndef TRUECOLORTOOLBAR_H_  (preprocessor? i barely know her)
TRUECOLORTOOLBAR_H_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000


import afxtempl  # surely this is on PyPI

#///////////////////////////////////////////////////////////////////////////
# CTrueColorToolBar

class CTrueColorToolBar(CToolBar):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # private:  (we are all consenting adults here)
    self.m_bDropDown: "BOOL" = None

    @dataclass  # was a struct
    class stDropDownInfo:
        # public:  (we are all consenting adults here)
        self.uButtonID: "UINT" = None
        self.uMenuID: "UINT" = None
        self.pParent: "CWnd" = None

    CArray <stDropDownInfo, stDropDownInfo&> m_lstDropDownButton

    # Operations
    # public:  (we are all consenting adults here)
    def LoadTrueColorToolBar(self, nBtnWidth, uToolBar, uToolBarHot=0, uToolBarDisabled=0) -> "BOOL": ...

    def AddDropDownButton(self, pParent, uButtonID, uMenuID) -> None: ...

    # private:  (we are all consenting adults here)
    def SetTrueColorToolBar(self, uToolBarType, uToolBar, nBtnWidth) -> "BOOL": ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CTrueColorToolBar)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnTbnDropDown(self, pNMHDR, pResult) -> "afx_msg void": ...

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // TRUECOLORTOOLBAR_H_
