# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPGraphicPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPGraphicPane.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)



# CMPPGraphicPane 폼 뷰입니다.

class CMPPGraphicPane(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum1678(IntEnum):
        IDD = IDD_MPPGRAPHICPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    # public:  (we are all consenting adults here)
    self.m_sdTerrainDist: "CSliderCtrl" = None
    # public:  (we are all consenting adults here)
    def OnNMReleasedcaptureTerrainDist(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_btnTerrainShadow: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_btnWaterSpecular: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_sldCharDist: "CSliderCtrl" = None
    # public:  (we are all consenting adults here)
    self.m_btnCharEdge: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_btnCharGrayColor: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_btnLowSpecEffect: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_sdPraticleRatio: "CSliderCtrl" = None
    # public:  (we are all consenting adults here)
    self.m_btnMeshEffect: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_btnDecalEffect: "CButton" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedTerrainShadow(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedWaterSpecular(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCharEdge(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCharGrayColor(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedEffectLowspec(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnNMReleasedcaptureEffectParticleRatio(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedEffectMesh(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedEffectDecal(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnNMReleasedcaptureCharDist(self, pNMHDR, pResult) -> "afx_msg void": ...
