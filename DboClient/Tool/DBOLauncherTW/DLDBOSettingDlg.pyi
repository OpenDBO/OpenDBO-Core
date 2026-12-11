# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLDBOSettingDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLDBOSettingDlg.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLDBOSettingDlg.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : Game option dialog opened by the skin's option button.
* Edits resolution, brightness, graphic preset, window mode
* and the four volumes in ".\user\SystemEnv.txt".
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


from resource import *  # noqa: F403 (it is fine)
from BitmapDlg import *  # noqa: F403 (it is fine)
from ImageTextButton import *  # noqa: F403 (it is fine)
from BitmapSlider import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLDBOSettingDlg
#
#////////////////////////////////////////////////////////////////////////


class CDLDBOSettingDlg(CBitmapDlg):
    # public:  (we are all consenting adults here)
    mapdef_ResolutionList = dict

    # Slider with its own decrease / increase buttons
    @dataclass  # was a struct
    class sSLIDER_GROUP:
        self.ctrLeft: "CImageTextButton" = None
        self.ctrSlider: "CBitmapSlider" = None
        self.ctrRight: "CImageTextButton" = None

    class eSLIDER(IntEnum):
        eSLIDER_GAMMA = auto()
        eSLIDER_QUALITY = auto()
        eSLIDER_MAIN_VOLUME = auto()
        eSLIDER_BGM_VOLUME = auto()
        eSLIDER_EFFECT_VOLUME = auto()
        eSLIDER_ENV_VOLUME = auto()

        eSLIDER_COUNT = auto()

    # protected:  (we are all consenting adults here)
    self.m_defResolutionList: "mapdef_ResolutionList" = None

    self.m_pFontBold: "CFont" = None
    self.m_pFont: "CFont" = None

    self.m_ctrCloseX: "CImageTextButton" = None
    self.m_ctrResolution: "CComboBox" = None
    self.m_ctrWindowMode: "CButton" = None

    self.m_asSlider = [None] * eSLIDER_COUNT  # was sSLIDER_GROUP[eSLIDER_COUNT]

    self.m_ctrApply: "CImageTextButton" = None
    self.m_ctrDefault: "CImageTextButton" = None
    self.m_ctrClose: "CImageTextButton" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...
    def OnInitDialog(self) -> "BOOL": ...

    def CreateDlgFont(self, bBold, strFaceName, nHeight) -> "CFont": ...

    def RefreshResolutionList(self) -> None: ...
    def EnumResolution(self, defList, bWindowMode) -> None: ...
    def FindResolution(self, nWidth, nHeight, nDepth) -> "DEVMODE": ...

    def LoadOption(self) -> None: ...
    def SaveOption(self) -> "bool": ...
    def SaveOptionFile(self) -> None: ...

    def StepSlider(self, nSlider, nStep) -> None: ...

    def OnGammaLeft(self) -> "afx_msg void":
        StepSlider( eSLIDER_GAMMA, -1 )
    def OnGammaRight(self) -> "afx_msg void":
        StepSlider( eSLIDER_GAMMA, 1 )
    def OnQualityLeft(self) -> "afx_msg void":
        StepSlider( eSLIDER_QUALITY, -1 )
    def OnQualityRight(self) -> "afx_msg void":
        StepSlider( eSLIDER_QUALITY, 1 )
    def OnMainVolumeLeft(self) -> "afx_msg void":
        StepSlider( eSLIDER_MAIN_VOLUME, -1 )
    def OnMainVolumeRight(self) -> "afx_msg void":
        StepSlider( eSLIDER_MAIN_VOLUME, 1 )
    def OnBgmVolumeLeft(self) -> "afx_msg void":
        StepSlider( eSLIDER_BGM_VOLUME, -1 )
    def OnBgmVolumeRight(self) -> "afx_msg void":
        StepSlider( eSLIDER_BGM_VOLUME, 1 )
    def OnEffectVolumeLeft(self) -> "afx_msg void":
        StepSlider( eSLIDER_EFFECT_VOLUME, -1 )
    def OnEffectVolumeRight(self) -> "afx_msg void":
        StepSlider( eSLIDER_EFFECT_VOLUME, 1 )
    def OnEnvVolumeLeft(self) -> "afx_msg void":
        StepSlider( eSLIDER_ENV_VOLUME, -1 )
    def OnEnvVolumeRight(self) -> "afx_msg void":
        StepSlider( eSLIDER_ENV_VOLUME, 1 )

    def OnBnClickedClose(self) -> "afx_msg void": ...
    def OnBnClickedApply(self) -> "afx_msg void": ...
    def OnBnClickedDefault(self) -> "afx_msg void": ...
    def OnBnClickedWindowMode(self) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
