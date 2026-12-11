# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/OptionBase.h` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: OptionBase.h
# Author		: Cho Hae sung
# Copyright		: (주)NTL
# Date			: 2007. 10. 15
# Abstract		:
#
# Desc			: Option Base

# #ifndef _OPTIONBASE_H_  (preprocessor? i barely know her)
_OPTIONBASE_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

COptionWindowGui = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup Client
# OptionWindow 각 Tab들의 Base
class COptionBase:
    # protected:  (we are all consenting adults here)
    STRVEC = list
    COMPONENTVEC = list
    COMPONENTDVEC = list

    @dataclass  # was a struct
    class SOnOff:
        self.bValue: "RwBool" = None
        self.pOnComponent: "gui.CButton" = None
        self.pOffComponent: "gui.CButton" = None
        self.slotOnComponent: "gui.CSlot" = None
        self.slotOffComponent: "gui.CSlot" = None

    ONOFFMAP = dict

    self.m_pOptionWindow: "COptionWindowGui" = None
    self.m_vecComponent: "COMPONENTDVEC" = None
    self.m_vecOptionName: "STRVEC" = None
    self.m_vecToolTipName: "STRVEC" = None
    self.m_mapOnOff: "ONOFFMAP" = None
    self.m_iNumOption: "RwInt32" = None

    self.m_pScrollBar: "gui.CScrollBar" = None
    self.m_iNumVisible: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pOptionWindow) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Show(self, bShow) -> None: ...

    def Show(self) -> None: ...
    def Hide(self) -> None: ...
    def Update(self) -> None: ...

    @abstractmethod
    def OnInit(self) -> None: ...  # 컨트롤 생성시 설정값
    @abstractmethod
    def OnReset(self) -> None: ...  # 컨트롤을 기본값으로 변경. 시스템 값은 변경 되지 않는다.
    @abstractmethod
    def OnOk(self) -> None: ...  # 컨트롤로 지정된 값으로 시스템 값 변경
    @abstractmethod
    def OnCancel(self) -> None: ...  # 현재의 시스템값으로  컨트롤 값 다시 설정
    @abstractmethod
    def OnHandleEvents(self, pMsg) -> None: ...

    def GetComponent(self, str) -> "gui.CComponent": ...
    def SetComponentPos(self, iPos, pCompnent) -> None: ...
    def SetScrollBarRange(self, iMin, iMax) -> None:
        m_pScrollBar.SetRange(iMin, iMax)
    def SetScrollBarValue(self, iValue) -> None:
        m_pScrollBar.SetValue(iValue, False)
    def GetScrollBarValue(self) -> "RwInt32":
        return m_pScrollBar.GetValue()

    def SetComponentGroup(self, nIndex, pName, *args) -> None: ...
    def SetComponentGroup(self, nIndex, pName, pToolTip, *args) -> None: ...
    def SetComponentOnOff(self, pOnOff, pOnComponent, pOffComponent, bOn=True) -> None: ...
    def SetOnOff(self, pOnOff, bOn) -> None: ...

    def OnOnOffToggled(self, pComponent, bToggled) -> None: ...
    def OnListToggled(self, bToggled, pComponent) -> None: ...

# #else

#
# \brief 옵션에 콤보박스 항목
@dataclass  # was a struct
class sOptionCombo:
    def __init__(self, pParentGui, rectTitle, rectCombo, nMarginX=0, nMarginY=0, nButtonWidth=22, nButtonHeight=17, nListHeight=71, nVisibleItem=3, nSliderWidth=13, nSliderHeight=39, nFontHeight=90):
        # StaticBox
        pSttTitle = NTL_NEW gui.CStaticBox( rectTitle, pParentGui, GetNtlGuiManager().GetSurfaceManager() )
        pSttTitle.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfStaticBGMiddle" ); pCbbOption = NTL_NEW gui.CComboBox( rectCombo, pParentGui, GetNtlGuiManager().GetSurfaceManager(), nMarginX, nMarginY, nButtonWidth, nButtonHeight, nListHei nVisibleItem ); pCbbOption.SetTextFont( DEFAULT_FONT, nFontHeight, 0 ); pCbbOption.SetListFont( DEFAULT_FONT, nFontHeight, 0 ); pCbbOption.SetTextStyle( COMP_TEXT_CENTER ); pCbbOption.SetListTextStyle( COMP_TEXT_CENTER ); pCbbOption.AddStaticBoxSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", ""srfcbbStatic"" ) ); pCbbOption.AddLIstBoxSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfCbbCompareList3" ) ); pCbbOption.AddListBoxMaskSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfcbbListboxMask" ) ); pCbbOption.AddSurfaceButtonUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfcbbButtonUp" ) ); pCbbOption.AddSurfaceButtonFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfcbbButtonFocus" ) ); pCbbOption.AddSurfaceButtonDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfcbbButtonDown" ) ); pCbbOption.AddSurfaceButtonDisabled( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfcbbButtonUp" ) ); pCbbOption.GetListBox().GetScrollBar().AddSurfaceSlider( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfcbbScrollSlider5" ) ); pCbbOption.GetListBox().GetScrollBar().AddSurfaceLayout( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfScrollLayout" ) ); pCbbOption.GetListBox().GetScrollBar().SetSliderSize( nSliderWidth, nSliderHeight ); } ~sOptionCombo() { NTL_DELETE( pSttTitle ); NTL_DELETE( pCbbOption ); } VOID SetTitle(const WCHAR* pwcText); RwUInt32 GetIdx(); VOID SetIdx(RwUInt32 uiIndex); VOID AddItem(const WCHAR* pwcText); VOID DelItem(RwUInt32 uiIndex); RwUInt32 GetItemCount(); gui.CStaticBox* pSttTitle; gui.CComboBox* pCbbOption; gui.CSlot slotToggleList; gui.CSlot slotClickButton; gui.CSlot slotSelectItem; }; /** * \ingroup client */ class COptionBase { public: COptionBase(); virtual COptionBase(); virtual RwBool Create(COptionWindowGui* pOptionWindow); virtual void Destroy(); virtual void Show(RwBool bShow = True); virtual void Update(); virtual void OnCreate() = 0; virtual void OnInit() = 0; virtual void OnReset() = 0; virtual void OnApply() = 0; virtual void OnCancel() = 0; }; #endif
