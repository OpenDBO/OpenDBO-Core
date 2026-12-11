# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteDecalVolumeDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteDecalVolumeDlg.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from colourpicker import *  # noqa: F403 (it is fine)
from NtlPLDecalVolume import *  # noqa: F403 (it is fine)

# PaletteDecalVolumeDlg 대화 상자입니다.

PDV_PROP_COLOR = 0x00000001
PDV_PROP_POS = 0x00000002
PDV_PROP_ROT = 0x00000004
PDV_PROP_SCALE = 0x00000008
PDV_PROP_OFFSET = 0x00000010
PDV_PROP_DIST = 0x00000020
PDV_PROP_MODE = 0x00000040

class CPaletteDecalVolumeDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum594(IntEnum):
        IDD = IDD_ORNAMENT_DECAL_VOLUME

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def UpdatePropertyData(self, pEntity) -> None: ...
    def GetCreateParam(self, pEntity) -> "SPLEntityCreateParam": ...

    def EnableDlg(self, uiFlags) -> None: ...

    def SetColor(self, r, g, b) -> None: ...
    def SetColorData(self, r, g, b) -> None: ...
    def SetAlphaData(self, a) -> None: ...
    def ApplyColor(self) -> None: ...

    def SetPositinData(self, vPos) -> None: ...
    def ApplyPosition(self) -> None: ...

    def SetRotationData(self, vRot) -> None: ...
    def ApplyRotation(self) -> None: ...

    def SetScaleData(self, vScale) -> None: ...
    def ApplyScale(self) -> None: ...

    def SetDecalVolumeFlagsData(self, uiFlags) -> None: ...
    def ApplyDecalVolumeFlags(self) -> None: ...

    def SetAppendOffsetData(self, fAppendOffset) -> None: ...
    def ApplyAppendOffset(self) -> None: ...

    def SetVisibleDistData(self, fVisibleDist) -> None: ...
    def ApplyVisibleDst(self) -> None: ...

    # public:  (we are all consenting adults here)
    def OnLbnSelchangeListboxDecal(self) -> "afx_msg void": ...
    def OnCbnSelchangeComboDecalVolume(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_cpDiffuse: "CColourPicker" = None
    self.m_clrDiffuse: "COLORREF" = None

    self.m_listDecalVolume: "CListBox" = None

    self.m_strColorR: "CString" = None
    self.m_strColorG: "CString" = None
    self.m_strColorB: "CString" = None
    self.m_strColorA: "CString" = None

    self.m_strPositionX: "CString" = None
    self.m_strPositionY: "CString" = None
    self.m_strPositionZ: "CString" = None

    self.m_strRotationX: "CString" = None
    self.m_strRotationY: "CString" = None
    self.m_strRotationZ: "CString" = None

    self.m_strScaleX: "CString" = None
    self.m_strScaleY: "CString" = None
    self.m_strScaleZ: "CString" = None

    self.m_cbDecalVolumeType: "CComboBox" = None

    self.m_strAppendOffset: "CString" = None
    self.m_strVisibleDist: "CString" = None

    # public:  (we are all consenting adults here)
    self.m_pPLDecalVolumeCur: "CNtlPLDecalVolume" = None
    self.m_sDecalCreateParam: "SPLDecalVolumeCreateParam" = None
