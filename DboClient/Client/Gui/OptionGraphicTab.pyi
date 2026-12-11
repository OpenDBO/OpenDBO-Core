# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionGraphicTab.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/OptionGraphicTab.h` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: OptionGraphicTab.h
# Author		: Hae sung, Cho
# Copyright		: (占쏙옙)NTL
# Date			: 2009. 3. 24
# Abstract		:
#
# Desc			: Tab of graphics

# #ifndef _OPTION_GRAPHIC_TAB_H_  (preprocessor? i barely know her)
_OPTION_GRAPHIC_TAB_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

#// Video Mode 占쏙옙占쏙옙트
@dataclass  # was a struct
class _SVideoModeInfo:
    self.iWidth: "RwInt32" = None
    self.iHeight: "RwInt32" = None
    self.iColorDepth: "RwInt32" = None

ListVideoMode = list

#
# \ingroup client
class COptionGraphic(COptionBase):
    # public:  (we are all consenting adults here)
    class eQuality(IntEnum):
        eQUALITY_LOW = 0
        eQUALITY_MIDDLE = auto()
        eQUALITY_HIGH = auto()
        eQUALITY_USER = auto()

        eQUALITY_NUMS = auto()
        eQUALITY_INVALID = 0XFF

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pOptionWindow) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Show(self) -> None: ...
    def Hide(self) -> None: ...

    def OnInit(self) -> None: ...
    def OnReset(self) -> None: ...
    def OnOk(self) -> None: ...
    def OnCancel(self) -> None: ...
    def OnHandleEvents(self, pMsg) -> None: ...

    def OnScrollBarChanged(self, nParam) -> None: ...
    def OnAbsoluteMouseWheel(self, nFlag, sDelta, pos) -> None: ...
    def OnListToggled(self, bToggled, pComponent) -> None: ...

    # Resolution & Gamma
    # public:  (we are all consenting adults here)
    def SetComponentResolution(self, bDefault=False) -> None: ...

    def GetVideoMode(self, bDefault=False) -> "RwInt32": ...
    def SetVideoMode(self, iIndex) -> None: ...
    def GetVideoModeText(self) -> "str": ...
    def SetVideoModeText(self, strText) -> None: ...

    def GetGammaValue(self) -> "RwInt32": ...
    def SetGammaValue(self, iValue) -> None: ...
    def OnGammaChanged(self, iParam) -> None: ...

    def SetFpsValue(self, iValue) -> None: ...
    def OnFpsSliderMoved(self, iValue) -> None: ...
    def SetFpsToolTip(self, iValue) -> None: ...
    def SetFpsSliderEnabled(self, bEnable) -> None: ...
    def OnFpsLimitToggled(self, pComponent, bDown) -> None: ...

    # vsync and anisotropic filtering; the controls are optional so an older gui pack still works
    def LoadVSyncAndAnisotropy(self, bDefault) -> None: ...

    def SetSSAAValue(self, iValue) -> None: ...
    def OnSSAAChanged(self, iValue) -> None: ...
    def SetSSAAToolTip(self, iValue) -> None: ...

    def SelectVideoMode(self, iWidth, iHeight, iColorDepth) -> None: ...
    def SelectVideoModeWin(self, iWidth, iHeight) -> None: ...
    def GetSelectVideoMode(self, sVideoModeInfo) -> None: ...
    def GetVideoModeList(self, bFullMode) -> "ListVideoMode": ...

    # Preset
    # public:  (we are all consenting adults here)
    def SetPreset(self, nLevel) -> None: ...

    def OnOtherDataChanged(self, nParam) -> None: ...
    def OnOtherDataToggled(self, pComponent, bToggle) -> None: ...

    # Handler
    # public:  (we are all consenting adults here)
    def RestoreHandler(self) -> "int": ...

    # protected:  (we are all consenting adults here)
    self.m_nCurrentQuality: "int" = None
    self.m_hRestore: "DEVICE_RESTORE_HANDLE" = None

    # protected:  (we are all consenting adults here)
    self.m_pThis: "gui.CDialog" = None  #/< 占쏙옙占쏙옙 Dialog
    self.m_pScrollDialog: "gui.CDialog" = None  #/< 占쏙옙크占쏙옙 占실댐옙 Dialog

    self.m_slotAbsoluteMouseWheel: "gui.CSlot" = None

    self.m_pStbResolutionTitle: "gui.CStaticBox" = None  #/< 占쌔삼옙 占쏙옙占쏙옙
    self.m_pStbResolution: "gui.CStaticBox" = None  #/< 占쌔삼옙
    self.m_pCbbResolution: "gui.CComboBox" = None  #/< 占쌔삼옙 占쏙옙占쏙옙 占쌨븝옙占쌘쏙옙
    self.m_slotListToggled: "gui.CSlot" = None

    self.m_pStbGamma: "gui.CStaticBox" = None  #/< 밝기
    self.m_pScbGamma: "gui.CScrollBar" = None  #/< 밝기 설정 스크롤바
    self.m_slotGammaSliderMoved: "gui.CSlot" = None
    self.m_slotGammaValueChanged: "gui.CSlot" = None

    self.m_pStbFps: "gui.CStaticBox" = None
    self.m_pScbFps: "gui.CScrollBar" = None  #/< FPS 占쏙옙占쏙옙 占쏙옙크占싼뱄옙
    self.m_slotFpsSliderMoved: "gui.CSlot" = None
    self.m_slotFpsValueChanged: "gui.CSlot" = None

    self.m_pChkFpsLimit: "gui.CButton" = None  #/< FPS limiter on/off checkbox
    self.m_slotFpsLimitToggled: "gui.CSlot" = None

    self.m_pBtnVSync = None  #/< vsync on/off checkbox (nullptr when the gui pack has no control)
    self.m_pStbAnisotropy = None  #/< anisotropic filtering label
    self.m_pCbbAnisotropy = None  #/< off, 2x, 4x, 8x, 16x; the item data is the stored level
    self.m_slotAnisotropyListToggled: "gui.CSlot" = None

    self.m_pStbSSAATitle: "gui.CStaticBox" = None
    self.m_pCbbSSAA: "gui.CComboBox" = None
    self.m_slotSSAAChanged: "gui.CSlot" = None
    self.m_slotSSAASelected: "gui.CSlot" = None

    self.m_pBtnWindowMode: "gui.CButton" = None  #/< 윈도우 모드 설정 토글바

    self.m_pStbEffectTitle: "gui.CStaticBox" = None  #/< 효占쏙옙 타占쏙옙틀
    self.m_pStbGraphicQuality: "gui.CStaticBox" = None  #/< 占쏙옙체 占쌓뤄옙占쏙옙 품占쏙옙
    self.m_pStbGraphicQualityLow: "gui.CStaticBox" = None  #/< 占쏙옙占쏙옙
    self.m_pStbGraphicQualityMiddle: "gui.CStaticBox" = None  #/< 占쏙옙占쏙옙
    self.m_pStbGraphicQualityHigh: "gui.CStaticBox" = None  #/< 占쏙옙占쏙옙
    self.m_pStbGraphicQualityUser: "gui.CStaticBox" = None  #/< 사용자 설정
    self.m_pScbGraphicQuality: "gui.CScrollBar" = None  #/< 占쌓뤄옙占쏙옙 품占쏙옙 占쏙옙占쏙옙 占쏙옙크占싼뱄옙
    self.m_slotQualitySliderMoved: "gui.CSlot" = None
    self.m_slotQualityValueChanged: "gui.CSlot" = None

    self.m_pStbTerrainDist: "gui.CStaticBox" = None  #/< 占쏙옙占쏙옙 占시야거몌옙
    self.m_pScbTerrainDist: "gui.CScrollBar" = None  #/< 占쏙옙占쏙옙 占시야거몌옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    self.m_slotTerrainSliderMoved: "gui.CSlot" = None
    self.m_slotTerrainValueChanged: "gui.CSlot" = None

    self.m_pStbObjectDist: "gui.CStaticBox" = None  #/< �繰 �þ߰Ÿ�
    self.m_pScbObjectDist: "gui.CScrollBar" = None  #/< �繰 �þ߰Ÿ� ���� ��ũ�� ��
    self.m_slotObjectSliderMoved: "gui.CSlot" = None
    self.m_slotObjectValueChanged: "gui.CSlot" = None

    self.m_pBtnTerrainShadow: "gui.CButton" = None  #/< 占쏙옙占쏙옙 占쌓몌옙占쏙옙
    self.m_slotTerrainShadowToggled: "gui.CSlot" = None

    self.m_pBtnWaterEffect: "gui.CButton" = None  #/< 占쏙옙 효占쏙옙
    self.m_slotWaterEffectToggled: "gui.CSlot" = None

    # gui::CStaticBox*	m_pStbCharacterDist;	///< 캐占쏙옙占쏙옙 占시야거몌옙
    # gui::CScrollBar*	m_pScbCharacterDist;	///< 캐占쏙옙占쏙옙 占시야거몌옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    # gui::CSlot			m_slotCharacterDistSliderMoved;
    # gui::CSlot			m_slotCharacterDistValueChanged;

    self.m_pBtnCharacterShadow: "gui.CButton" = None  #/< 캐占쏙옙占쏙옙 占쌓몌옙占쏙옙
    self.m_slotCharacterShadowToggled: "gui.CSlot" = None

    self.m_pStbMagicEffect: "gui.CStaticBox" = None  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙효占쏙옙
    self.m_pScbMagicEffect: "gui.CScrollBar" = None  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙효占쏙옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    self.m_slotMagicEffectSliderMoved: "gui.CSlot" = None
    self.m_slotMagicEffectValueChanged: "gui.CSlot" = None

    self.m_pStbWeatherEffect: "gui.CStaticBox" = None  #/< 占쏙옙占쏙옙 효占쏙옙
    self.m_pScbWeatherEffect: "gui.CScrollBar" = None  #/< 占쏙옙占쏙옙 효占쏙옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    self.m_slotWeatherEffectSliderMoved: "gui.CSlot" = None
    self.m_slotWeatherEffectValueChanged: "gui.CSlot" = None

    self.m_pStbTextureQuality: "gui.CStaticBox" = None  #/< 占쌔쏙옙占쏙옙 占쌔삼옙
    self.m_pScbTextureQuality: "gui.CScrollBar" = None  #/< 占쌔쏙옙占쏙옙 占쌔삼옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    self.m_slotTextureQualitySliderMoved: "gui.CSlot" = None
    self.m_slotTextureQualityValueChanged: "gui.CSlot" = None

    self.m_pStbCharacterEffectTitle: "gui.CStaticBox" = None  #/< 캐占쏙옙占쏙옙 효占쏙옙 타占쏙옙틀
    self.m_pBtnCartoonEdge: "gui.CButton" = None  #/< 카占쏙옙占쏙옙 占쌤곤옙占쏙옙
    # gui::CButton*		m_pBtnUpgradeEffect;		///< 占쏙옙占쌓뤄옙占싱듸옙 효占쏙옙
    self.m_slotCartoonEdgeToggled: "gui.CSlot" = None
    # gui::CSlot			m_slotUpgradeEffectToggled;

    self.m_pStbEtcTitle: "gui.CStaticBox" = None
    self.m_pBtnHdrEffect: "gui.CButton" = None  #/< HDR 효占쏙옙
    self.m_slotHdrEffectToggled: "gui.CSlot" = None

    self.m_pThisScrollBar: "gui.CScrollBar" = None  #/< 占쏙옙크占쏙옙 占쏙옙
    self.m_slotScrollBarChanged: "gui.CSlot" = None
    self.m_slotScrollBarSliderMoved: "gui.CSlot" = None

    self.m_iGamma: "RwInt32" = None
    self.m_listFullVideo: "ListVideoMode" = None
    self.m_listWinVideo: "ListVideoMode" = None
    self.m_sSelectMode: "SVideoModeInfo" = None


# #endif
