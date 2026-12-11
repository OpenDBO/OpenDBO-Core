# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/CDevILMFCMemDC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/CDevILMFCMemDC.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# Name: class CDevILMFCMemDC
# Desc: DevIL SDK를 이용하여 MFCMemDC에 띄운다.
#
#
# 2006.01.16 Peessi@hitel.net
#-----------------------------------------------------------------------------

# #ifndef __CDEVIL_MFC_MEMDC__  (preprocessor? i barely know her)
__CDEVIL_MFC_MEMDC__ = True

from CDevIL import *  # noqa: F403 (it is fine)
from KMMFCMemDC import *  # noqa: F403 (it is fine)

class CDevILMFCMemDC(CDevIL):
    self.m_MemDCalpha: "CKMMemDC" = None  # 알파값 저장
    self.m_MemDCimage: "CKMMemDC" = None  # 픽셀값 저장

    self.m_bShowAlpha: "BOOL" = None
    self.m_strFilename: "CString" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, pWnd, strFilename): ...
    def __del__(self): ...

    def Load(self, pWnd, strFilename) -> "BOOL": ...
    def Unload(self) -> None: ...

    def DrawMemDC(self, pDC, sx, sy) -> None: ...
    def DrawMemDC(self, pDC, sx, sy, dx, dy, sw, sh) -> None: ...
    def DrawMemDC(self, pDC, sx, sy, dx, dy, sw, sh, dw, dh) -> None: ...

    # access

    def GetShowAlpha(self) -> "BOOL":
        return m_bShowAlpha
    def SetShowAlpha(self, b) -> None:
        m_bShowAlpha = b
    def GetFilename(self) -> "CString":
        return m_strFilename

    # protected:  (we are all consenting adults here)

    def ConvertToMemDC(self, pWnd) -> None: ...

g_DevILImage: "CDevILMFCMemDC" = None

# #endif//__CDEVIL_MFC_MEMDC__
