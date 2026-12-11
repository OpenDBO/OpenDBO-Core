# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePerformanceOcclusion.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePerformanceOcclusion.h` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlOccluderManager import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Quad import *  # noqa: F403 (it is fine)

from afxwin import *  # noqa: F403 (it is fine)

# CPalettePerformanceOcclusion 대화 상자입니다.

POC_PROP_PLANE = 0x00000001
POC_PROP_POS = 0x00000002
POC_PROP_ROT = 0x00000004
POC_PROP_SCALE = 0x00000008
POC_PROP_TAP = 0x00000010
POC_PROP_ROT_Y = 0x00000020

class CPalettePerformanceOcclusion(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum6433(IntEnum):
        IDD = IDD_PERFORMANCE_OCCLUSION

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    # public:  (we are all consenting adults here)
    def CreateOccluderQuad(self) -> "CNtlPLEntity": ...

    def GetCreateParam(self) -> "SPLEntityCreateParam": ...

    def UpdatePropertyData(self, pEntity) -> None: ...
    def EnableProperty(self, flag) -> None: ...

    def SetPositionData(self, x, y, z) -> None: ...
    def SetRotationData(self, x, y, z) -> None: ...
    def SetScaleData(self, x, y, z) -> None: ...
    def SetPlaneTypeData(self, eType) -> None: ...
    def SetTriggerNameData(self, pName) -> None: ...

    def ApplyScale(self) -> None: ...
    def ApplyRotate(self) -> None: ...
    def ApplyPlaneType(self) -> None: ...
    def ApplyTriggerName(self) -> None: ...


    # protected:  (we are all consenting adults here)
    #CNtlPLOccluder_Base*	m_pOccluderCurrent;
    self.m_eOccluderType: "EPLOccluderType" = None
    self.m_CreateParam: "SPLEntityCreateParam" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedOccluderNew(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_strPosX: "CString" = None
    self.m_strPosY: "CString" = None
    self.m_strPosZ: "CString" = None
    self.m_strRotX: "CString" = None
    self.m_strRotY: "CString" = None
    self.m_strRotZ: "CString" = None
    self.m_strScaleX: "CString" = None
    self.m_strScaleY: "CString" = None
    self.m_strScaleZ: "CString" = None
    self.m_strTapS: "CString" = None
    self.m_strTapR: "CString" = None
    self.m_strTapT: "CString" = None
    self.m_strTriggerName: "CString" = None
    self.m_cbOccluderPlaneType: "CComboBox" = None
    self.m_cbFuntionFlag: "CComboBox" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangePlaneType(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    #afx_msg void OnBnClickedPvs();
    #afx_msg void OnBnClickedPortal();

    def OnCbnSelchangeComboFunc(self) -> "afx_msg void": ...
