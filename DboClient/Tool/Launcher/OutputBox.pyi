# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/OutputBox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/OutputBox.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_OUTPUTBOX_H__E6E22F26_54FD_4361_A548_C773EE24EC39__INCLUDED_)  (preprocessor? i barely know her)
AFX_OUTPUTBOX_H__E6E22F26_54FD_4361_A548_C773EE24EC39__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# OutputBox.h : header file
#

#///////////////////////////////////////////////////////////////////////////
# COutputBox window

class COutputBox(CStatic):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def EraseBack(self, pDlg) -> None: ...  # 글씨영역을 지운다.

    # public:  (we are all consenting adults here)
    self.m_bIsLog: "bool" = None


    # protected:  (we are all consenting adults here)
    def CtlColor(self, pDC, nCtlColor) -> "afx_msg HBRUSH": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Visual C++ will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_OUTPUTBOX_H__E6E22F26_54FD_4361_A548_C773EE24EC39__INCLUDED_)
