# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionGraphicTab.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/OptionGraphicTab.cpp` (1045 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
# core
from NtlDebug import *  # noqa: F403 (it is fine)
from CEventHandler import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# FrameWork
from NtlApplication import *  # noqa: F403 (it is fine)

# Simulation
from NtlStorageMTContainer import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

# Option
from OptionWindowGui import *  # noqa: F403 (it is fine)
from OptionBase import *  # noqa: F403 (it is fine)
from OptionGraphicTab import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pOptionWindow) -> "RwBool":
    NTL_FUNCTION( "COptionGraphic::Create")
    COptionBase.Create(pOptionWindow)

    # Component
    m_pThis = (gui.CDialog*)GetComponent("dlgGraphic")
    m_pScrollDialog = (gui.CDialog*)GetComponent("dlgGraphicList")

    m_pThisScrollBar = (gui.CScrollBar*)GetComponent("scbGraphicScroll")
    rtThis = m_pThis.GetScreenRect()
    rtScroll = m_pScrollDialog.GetScreenRect()
    nScrollRange = rtScroll.bottom - rtThis.bottom
    m_pThisScrollBar.SetRange(0, nScrollRange )

    m_pStbResolutionTitle = (gui.CStaticBox*)GetComponent("stbResoulutionTitle")  #/< 占쌔삼옙 占쏙옙占쏙옙
    m_pStbResolutionTitle.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_RESOLUTION_TITLE" ) )
    m_pStbResolution = (gui.CStaticBox*)GetComponent("stbResoulution")  #/< 占쌔삼옙
    m_pStbResolution.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_RESOLUTION" ) )
    m_pStbResolution.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_RESOLUTION" ) )
    m_pCbbResolution = (gui.CComboBox*)GetComponent("cbbGraphicResolution")  #/< 占쌔삼옙 占쏙옙占쏙옙 占쌨븝옙占쌘쏙옙
    m_pCbbResolution.GetButton().SetClippingMode( True )
    m_pCbbResolution.GetStaticBox().SetClippingMode( True )
    m_pCbbResolution.GetListBox().SetClippingMode( True )
    # Force the packed .frm value so the list always scrolls.
    m_pCbbResolution.SetMaxVisibleItems(5)
    m_slotListToggled = m_pCbbResolution.SigListToggled().Connect( self, COptionGraphic.OnListToggled )

    m_pStbGamma = (gui.CStaticBox*)GetComponent("stbGammaTitle")  #/< ���
    m_pStbGamma.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_GAMMA" ) )
    m_pStbGamma.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_GAMMA" ) )
    m_pScbGamma = (gui.CScrollBar*)GetComponent("scbGraphicGamma")  #/< ��� ���� ��ũ�ѹ�
    m_pScbGamma.GetIncreaseButton().SetClippingMode( True )
    m_pScbGamma.GetDecreaseButton().SetClippingMode( True )
    m_pScbGamma.SetRange( 0, 100 )

    m_slotGammaSliderMoved = m_pScbGamma.SigSliderMoved().Connect( self, COptionGraphic.OnGammaChanged )
    m_slotGammaValueChanged = m_pScbGamma.SigValueChanged().Connect( self, COptionGraphic.OnGammaChanged )


    m_pStbFps = (gui.CStaticBox*)GetComponent("stbFpsTitle")
    m_pStbFps.SetText(L"FPS Limit")
    m_pStbFps.SetToolTip(L"FPS Limit")
    m_pScbFps = (gui.CScrollBar*)GetComponent("scbFps")
    m_pScbFps.GetIncreaseButton().SetClippingMode(True)
    m_pScbFps.GetDecreaseButton().SetClippingMode(True)
    m_pScbFps.SetRange(30, 240)

    # FPS limiter checkbox: checked = limiter on (slider enabled),
    # unchecked = unlocked (slider disabled and dimmed).
    m_pChkFpsLimit = (gui.CButton*)GetComponent("chkUnlimitedFps")
    m_pChkFpsLimit.SetToolTip(L"Enable FPS Limit")
    m_slotFpsLimitToggled = m_pChkFpsLimit.SigToggled().Connect(self, COptionGraphic.OnFpsLimitToggled)

    m_slotFpsSliderMoved = m_pScbFps.SigSliderMoved().Connect(self, COptionGraphic.OnFpsSliderMoved)
    m_slotFpsValueChanged = m_pScbFps.SigValueChanged().Connect(self, COptionGraphic.OnFpsSliderMoved)

    # Load FPS value and set limiter checkbox state
    if True:  # scoped block (python does not have those, so here is an if)
        iFps = GetNtlStorageManager().GetIntData(dSTORAGE_GRAPHIC_FPS)
        bLimit = (iFps != 0)
        m_pChkFpsLimit.SetDown(bLimit)
        if bLimit:
            SetFpsSliderEnabled(True)
            m_pScbFps.SetValue(iFps)
            SetFpsToolTip(iFps)
        else:
            SetFpsSliderEnabled(False)

    m_pStbSSAATitle = (gui.CStaticBox*)GetComponent("stbSSAATitle")
    m_pStbSSAATitle.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_SSAA" ) )
    m_pCbbSSAA = (gui.CComboBox*)GetComponent("cbbSSAA")
    m_pCbbSSAA.GetButton().SetClippingMode( True )
    m_pCbbSSAA.GetStaticBox().SetClippingMode( True )
    m_pCbbSSAA.GetListBox().SetClippingMode( True )
    m_pCbbSSAA.AddItem( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_SSAA_OFF" ), 1 )
    m_pCbbSSAA.AddItem( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_SSAA_2X" ), 2 )
    m_pCbbSSAA.AddItem( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_SSAA_FXAA" ), 3 )
    m_pCbbSSAA.AddItem( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_SSAA_MSAA2X" ), 4 )
    m_pCbbSSAA.AddItem( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_SSAA_MSAA4X" ), 5 )
    m_pCbbSSAA.AddItem( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_SSAA_MSAA8X" ), 6 )
    # Force 5 visible items so the 6th shows a scrollbar regardless of what
    # the packed .frm declares.
    m_pCbbSSAA.SetMaxVisibleItems(5)
    SetSSAAValue( GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_SSAA ) )
    m_slotSSAAChanged = m_pCbbSSAA.SigSelected().Connect( self, COptionGraphic.OnSSAAChanged )

    m_pBtnWindowMode = (gui.CButton*)GetComponent("btnWindowMode")  #/< ������ ��� ���
    m_pBtnWindowMode.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_WINDOWMODE" ) )
    m_pBtnWindowMode.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_WINDOWMODE" ) )
    m_pBtnWindowMode.SetTextStyle( COMP_TEXT_LEFT )
    m_pBtnWindowMode.SetTextCoord( 17, 0 )

    m_pStbEffectTitle = (gui.CStaticBox*)GetComponent("stbEffectTitle")  #/< 효占쏙옙 타占쏙옙틀
    m_pStbEffectTitle.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_TITLE" ) )
    m_pStbGraphicQuality = (gui.CStaticBox*)GetComponent("stbGrahpicQualityText")  #/< 占쏙옙체 占쌓뤄옙占쏙옙 품占쏙옙
    m_pStbGraphicQuality.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_QUALITY_TOTAL" ) )
    m_pStbGraphicQuality.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_GRAPHIC_QUALITY" ) )
    m_pStbGraphicQualityLow = (gui.CStaticBox*)GetComponent("stbGrahpicQualityLow")  #/< 占쏙옙占쏙옙
    m_pStbGraphicQualityLow.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_QUALITY_LOW" ) )
    m_pStbGraphicQualityMiddle = (gui.CStaticBox*)GetComponent("stbGrahpicQualityMiddle")  #/< 占쏙옙占쏙옙
    m_pStbGraphicQualityMiddle.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_QUALITY_MIDDLE" ) )
    m_pStbGraphicQualityHigh = (gui.CStaticBox*)GetComponent("stbGrahpicQualityHigh")  #/< 占쏙옙占쏙옙
    m_pStbGraphicQualityHigh.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_QUALITY_HIGH" ) )
    m_pStbGraphicQualityUser = (gui.CStaticBox*)GetComponent("stbGrahpicQualityUser")  #/< ����� ����
    m_pStbGraphicQualityUser.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_QUALITY_USER" ) )
    m_pScbGraphicQuality = (gui.CScrollBar*)GetComponent("scbGraphicQuality")  #/< 占쌓뤄옙占쏙옙 품占쏙옙 占쏙옙占쏙옙 占쏙옙크占싼뱄옙
    m_pScbGraphicQuality.GetIncreaseButton().SetClippingMode( True )
    m_pScbGraphicQuality.GetDecreaseButton().SetClippingMode( True )
    m_pScbGraphicQuality.SetRange( 0, 3 )

    m_slotQualitySliderMoved = m_pScbGraphicQuality.SigSliderMoved().Connect( self, COptionGraphic.SetPreset )
    m_slotQualityValueChanged = m_pScbGraphicQuality.SigValueChanged().Connect( self, COptionGraphic.SetPreset )

    m_pStbTerrainDist = (gui.CStaticBox*)GetComponent("stbTerrainDist")  #/< 占쏙옙占쏙옙 占시야거몌옙
    m_pStbTerrainDist.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_QUALITY_TERRAIN_RANGE" ) )
    m_pStbTerrainDist.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_TERRAIN_DISTANCE" ) )
    m_pScbTerrainDist = (gui.CScrollBar*)GetComponent("scbTerrainDist")  #/< 占쏙옙占쏙옙 占시야거몌옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    m_pScbTerrainDist.GetIncreaseButton().SetClippingMode( True )
    m_pScbTerrainDist.GetDecreaseButton().SetClippingMode( True )
    m_pScbTerrainDist.SetRange( 0, 4 )
    m_slotTerrainSliderMoved = m_pScbTerrainDist.SigSliderMoved().Connect( self, COptionGraphic.OnOtherDataChanged )
    m_slotTerrainValueChanged = m_pScbTerrainDist.SigValueChanged().Connect( self, COptionGraphic.OnOtherDataChanged )

    m_pStbObjectDist = (gui.CStaticBox*)GetComponent("stbObjectDist")  #/< �繰 �þ߰Ÿ�
    m_pStbObjectDist.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_QUALITY_OBJECT_RANGE" ) )
    m_pStbObjectDist.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_OBJECT_DISTANCE" ) )
    m_pScbObjectDist = (gui.CScrollBar*)GetComponent("scbObjectDist")  #/< �繰 �þ߰Ÿ� ���� ��ũ�� ��
    m_pScbObjectDist.GetIncreaseButton().SetClippingMode( True )
    m_pScbObjectDist.GetDecreaseButton().SetClippingMode( True )
    m_pScbObjectDist.SetRange( 0, 4 )
    m_slotObjectSliderMoved = m_pScbObjectDist.SigSliderMoved().Connect( self, COptionGraphic.OnOtherDataChanged )
    m_slotObjectValueChanged = m_pScbObjectDist.SigValueChanged().Connect( self, COptionGraphic.OnOtherDataChanged )

    m_pBtnTerrainShadow = (gui.CButton*)GetComponent("btnTerrainShadow")  #/< 占쏙옙占쏙옙 占쌓몌옙占쏙옙
    m_pBtnTerrainShadow.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_TERRAIN_SHADOW" ) )
    m_pBtnTerrainShadow.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_TERRAIN_SHADOW" ) )
    m_pBtnTerrainShadow.SetTextStyle( COMP_TEXT_LEFT )
    m_pBtnTerrainShadow.SetTextCoord( 17, 0 )
    m_slotTerrainShadowToggled = m_pBtnTerrainShadow.SigToggled().Connect( self, COptionGraphic.OnOtherDataToggled )

    m_pBtnWaterEffect = (gui.CButton*)GetComponent("btnWaterEffect")  #/< 占쏙옙 효占쏙옙
    m_pBtnWaterEffect.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_WATER_EFFECT" ) )
    m_pBtnWaterEffect.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_WATER_EFFECT" ) )
    m_pBtnWaterEffect.SetTextStyle( COMP_TEXT_LEFT )
    m_pBtnWaterEffect.SetTextCoord( 17, 0 )
    m_slotWaterEffectToggled = m_pBtnWaterEffect.SigToggled().Connect( self, COptionGraphic.OnOtherDataToggled )

    #m_pStbCharacterDist = (gui::CStaticBox*)GetComponent("stbCharacterDist");	///< 캐占쏙옙占쏙옙 占시야거몌옙
    #
    #// Disable 처占쏙옙占쏙옙 占쏙옙占싹울옙 회占쏙옙占쏙옙占쏙옙 占싼댐옙.
    #m_pStbCharacterDist->SetTextColor( RGB( 128, 128, 128 ) );
    #m_pStbCharacterDist->SetText( GetDisplayStringManager()->GetString( DST_OPTION_GRAPHIC_CHARACTER_RANGE ) );
    #m_pStbCharacterDist->SetToolTip( GetDisplayStringManager()->GetString( DST_OPTION_TOOLTIP_CHARACTER_DISTANCE ) );
    #m_pScbCharacterDist = (gui::CScrollBar*)GetComponent("scbCharacterDist");	///< 캐占쏙옙占쏙옙 占시야거몌옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    #m_pScbCharacterDist->GetIncreaseButton()->SetClippingMode( TRUE );
    #m_pScbCharacterDist->GetDecreaseButton()->SetClippingMode( TRUE );
    #m_pScbCharacterDist->SetRange( 0, 3 );
    #
    #// 캐占쏙옙占쏙옙 占시야거몌옙占쏙옙 Disable 占쏙옙占싼놂옙占승댐옙.
    #m_pScbCharacterDist->Enable( false );
    #m_pScbCharacterDist->GetDecreaseButton()->ClickEnable( FALSE );
    #m_pScbCharacterDist->GetIncreaseButton()->ClickEnable( FALSE );

    #m_slotCharacterDistSliderMoved = m_pScbCharacterDist->SigSliderMoved().Connect( this, &COptionGraphic::OnOtherDataChanged );
    #m_slotCharacterDistValueChanged = m_pScbCharacterDist->SigValueChanged().Connect( this, &COptionGraphic::OnOtherDataChanged );

    m_pBtnCharacterShadow = (gui.CButton*)GetComponent("btnCharacterShadow")
    m_pBtnCharacterShadow.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_CHARACTER_SHADOW" ) )
    m_pBtnCharacterShadow.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_SHADOW" ) )
    m_pBtnCharacterShadow.SetTextStyle( COMP_TEXT_LEFT )
    m_pBtnCharacterShadow.SetTextCoord( 17, 0 )
    m_slotCharacterShadowToggled = m_pBtnCharacterShadow.SigToggled().Connect( self, COptionGraphic.OnOtherDataToggled )

    m_pStbMagicEffect = (gui.CStaticBox*)GetComponent("stbMagicEffect")  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙효占쏙옙
    m_pStbMagicEffect.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_MAGIC_EFFECT" ) )
    m_pStbMagicEffect.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_MAGIC_DETAIL" ) )
    m_pScbMagicEffect = (gui.CScrollBar*)GetComponent("scbMagicEffect")  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙효占쏙옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    m_pScbMagicEffect.GetIncreaseButton().SetClippingMode( True )
    m_pScbMagicEffect.GetDecreaseButton().SetClippingMode( True )
    m_pScbMagicEffect.SetRange( 0, 3 )
    m_slotMagicEffectSliderMoved = m_pScbMagicEffect.SigSliderMoved().Connect( self, COptionGraphic.OnOtherDataChanged )
    m_slotMagicEffectValueChanged = m_pScbMagicEffect.SigValueChanged().Connect( self, COptionGraphic.OnOtherDataChanged )

    m_pStbWeatherEffect = (gui.CStaticBox*)GetComponent("stbWeatherEffect")  #/< 占쏙옙占쏙옙 효占쏙옙
    m_pStbWeatherEffect.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_WEATHER_EFFECT" ) )
    m_pStbWeatherEffect.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_WEATHER_EFFECT" ) )
    m_pScbWeatherEffect = (gui.CScrollBar*)GetComponent("scbWeatherEffect")  #/< 占쏙옙占쏙옙 효占쏙옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    m_pScbWeatherEffect.GetIncreaseButton().SetClippingMode( True )
    m_pScbWeatherEffect.GetDecreaseButton().SetClippingMode( True )
    m_pScbWeatherEffect.SetRange( 0, 1 )
    m_slotWeatherEffectSliderMoved = m_pScbWeatherEffect.SigSliderMoved().Connect( self, COptionGraphic.OnOtherDataChanged )
    m_slotWeatherEffectValueChanged = m_pScbWeatherEffect.SigValueChanged().Connect( self, COptionGraphic.OnOtherDataChanged )

    m_pStbTextureQuality = (gui.CStaticBox*)GetComponent("stbTextureQuality")  #/< 占쌔쏙옙占쏙옙 占쌔삼옙
    # m_pStbTextureQuality->SetTextColor( RGB( 128, 128, 128 ) );
    m_pStbTextureQuality.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_TEXTURE_QUALITY" ) )
    m_pStbTextureQuality.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_TEXTURE_LEVEL" ) )
    m_pScbTextureQuality = (gui.CScrollBar*)GetComponent("scbTextureQuality")  #/< 占쌔쏙옙占쏙옙 占쌔삼옙 占쏙옙占쏙옙 占쏙옙크占쏙옙 占쏙옙
    m_pScbTextureQuality.SetRange( 0, 2 )

    #m_pScbTextureQuality->Enable( false );
    m_pScbTextureQuality.GetIncreaseButton().SetClippingMode( True )
    m_pScbTextureQuality.GetDecreaseButton().SetClippingMode( True )
    m_slotTextureQualitySliderMoved = m_pScbTextureQuality.SigSliderMoved().Connect( self, COptionGraphic.OnOtherDataChanged )
    m_slotTextureQualityValueChanged = m_pScbTextureQuality.SigValueChanged().Connect( self, COptionGraphic.OnOtherDataChanged )

    m_pStbCharacterEffectTitle = (gui.CStaticBox*)GetComponent("stbCharacterEffectTitle")  #/< 캐占쏙옙占쏙옙 효占쏙옙 타占쏙옙틀
    m_pStbCharacterEffectTitle.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_CHARACTER_EFFECT" ) )
    m_pBtnCartoonEdge = (gui.CButton*)GetComponent("btnCartoonEdge")  #/< 카占쏙옙占쏙옙 占쌤곤옙占쏙옙
    m_pBtnCartoonEdge.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_CARTOON_EDGE" ) )
    m_pBtnCartoonEdge.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_CARTOON_EDGE" ) )
    m_pBtnCartoonEdge.SetTextStyle( COMP_TEXT_LEFT )
    m_pBtnCartoonEdge.SetTextCoord( 17, 0 )

    #m_pBtnUpgradeEffect = (gui::CButton*)GetComponent("btnUpgradeEffect");		///< 占쏙옙占쌓뤄옙占싱듸옙 효占쏙옙
    #m_pBtnUpgradeEffect->SetText( GetDisplayStringManager()->GetString( DST_OPTION_GRAPHIC_UPGRADE_EFFECT ) );
    #m_pBtnUpgradeEffect->SetToolTip( GetDisplayStringManager()->GetString( DST_OPTION_TOOLTIP_UPGRADE_EFFECT ) );
    #m_pBtnUpgradeEffect->SetTextStyle( COMP_TEXT_LEFT );
    #m_pBtnUpgradeEffect->SetTextCoord( 17, 0 );
    #m_pBtnUpgradeEffect->ClickEnable( FALSE );

    m_slotCartoonEdgeToggled = m_pBtnCartoonEdge.SigToggled().Connect( self, COptionGraphic.OnOtherDataToggled )
    # m_slotUpgradeEffectToggled = m_pBtnUpgradeEffect->SigToggled().Connect( this, &COptionGraphic::OnOtherDataToggled );

    m_pStbEtcTitle = (gui.CStaticBox*)GetComponent("stbEtcTitle")
    m_pStbEtcTitle.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_ETC_TITLE" ) )
    m_pBtnHdrEffect = (gui.CButton*)GetComponent("btnHdrEffect")  #/< HDR 효占쏙옙
    m_pBtnHdrEffect.SetText( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_HDR_EFFECT" ) )
    m_pBtnHdrEffect.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_GRAPHIC_HDR_EFFECT" ) )
    m_pBtnHdrEffect.SetTextStyle( COMP_TEXT_LEFT )
    m_pBtnHdrEffect.SetTextCoord( 17, 0 )
    m_slotHdrEffectToggled = m_pBtnHdrEffect.SigToggled().Connect( self, COptionGraphic.OnOtherDataToggled )

    # VSync and anisotropic filtering (not part of the quality presets)
    m_pBtnVSync = gui.CButton(GetComponent("btnVSync"))
    if m_pBtnVSync:
        m_pBtnVSync.SetText(L"VSync")
        m_pBtnVSync.SetToolTip(L"Wait for the monitor refresh: removes tearing, caps the frame rate at the refresh rate")
        m_pBtnVSync.SetTextStyle(COMP_TEXT_LEFT)
        m_pBtnVSync.SetTextCoord(17, 0)

    # anisotropic filtering: a combo box like the anti-aliasing one, the item data is the stored level
    m_pStbAnisotropy = gui.CStaticBox(GetComponent("stbAnisotropy"))
    m_pCbbAnisotropy = gui.CComboBox(GetComponent("cbbAnisotropy"))
    if m_pStbAnisotropy and m_pCbbAnisotropy:
        m_pStbAnisotropy.SetText(L"Anisotropic Filter")
        m_pCbbAnisotropy.GetButton().SetClippingMode(True)
        m_pCbbAnisotropy.GetStaticBox().SetClippingMode(True)
        m_pCbbAnisotropy.GetListBox().SetClippingMode(True)
        m_pCbbAnisotropy.AddItem(L"Off", 1)
        m_pCbbAnisotropy.AddItem(L"2x", 2)
        m_pCbbAnisotropy.AddItem(L"4x", 4)
        m_pCbbAnisotropy.AddItem(L"8x", 8)
        m_pCbbAnisotropy.AddItem(L"16x", 16)
        m_pCbbAnisotropy.SetMaxVisibleItems(5)
        m_pCbbAnisotropy.SetToolTip(L"Anisotropic filtering: keeps ground and wall textures sharp at an angle")
        m_slotAnisotropyListToggled = m_pCbbAnisotropy.SigListToggled().Connect(self, COptionGraphic.OnListToggled)
    else:
        m_pStbAnisotropy = None
        m_pCbbAnisotropy = None

    LoadVSyncAndAnisotropy(False)

    m_slotScrollBarChanged = m_pThisScrollBar.SigValueChanged().Connect(self, COptionGraphic.OnScrollBarChanged)
    m_slotScrollBarSliderMoved = m_pThisScrollBar.SigSliderMoved().Connect(self, COptionGraphic.OnScrollBarChanged)
    m_slotAbsoluteMouseWheel = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, COptionGraphic.OnAbsoluteMouseWheel )

    # Link Device Restore
    m_hRestore = CNtlDeviceRestoreHandler.GetInstance().LinkDeviceRestore(self, COptionGraphic.RestoreHandler)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("COptionGraphic::Destroy")

    CNtlDeviceRestoreHandler.GetInstance().UnLinkDeviceRestore( m_hRestore )

    NTL_RETURNVOID()

def Show(self) -> None:
    # COptionBase�� ScrollBar�� ������� �ʴ´�.
    m_pScrollBar.Show(False)

    m_pThis.Show( True )

    COptionBase.Show()

def Hide(self) -> None:
    # 占쏙옙占쏙옙
    m_pScrollBar.Show(True)

    m_pThis.Show( False )

    COptionBase.Hide()

def OnInit(self) -> None:
    # Open the NtlStorage
    SetComponentResolution()

    m_iGamma = GetGammaValue()
    m_pScbGamma.SetValue( m_iGamma )

    # FullScreen�� �ƴ� ��� ������� ���ϰ� �Ѵ�.
    if not CNtlApplication.GetInstance().IsFullScreen():
        m_pStbGamma.SetTextColor( RGB(128, 128, 128), True )
        m_pScbGamma.Enable( False )
        m_pBtnWindowMode.SetDown( True )
    else:
        m_pStbGamma.SetTextColor( RGB(255, 255, 255), True )
        m_pScbGamma.Enable( True )
        m_pBtnWindowMode.SetDown( False )

    nGraphicLevel = GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_PRESET )
    SetPreset( nGraphicLevel )

    if nGraphicLevel == eQUALITY_USER:
        m_pScbTerrainDist.SetValue( GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_TERRAIN_RANGE ), False )
        m_pScbObjectDist.SetValue( GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_OBJECT_RANGE ), False )
        m_pBtnTerrainShadow.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_GRAPHIC_TERRAIN_SHADOW ) )
        m_pBtnWaterEffect.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_GRAPHIC_WATER_EFFECT ) )
        #m_pScbCharacterDist->SetValue( GetNtlStorageManager()->GetIntData( dSTORAGE_GRAPHIC_CHARACTER_RANGE ), FALSE );
        m_pBtnCharacterShadow.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_GRAPHIC_CHARACTER_SHADOW ) )
        m_pScbMagicEffect.SetValue( GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_MAGIC_EFFECT ), False )
        m_pBtnHdrEffect.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_GRAPHIC_SHADER_HDR ) )
        m_pBtnCartoonEdge.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_GRAPHIC_CHARACTER_EDGE ) )
        # m_pBtnUpgradeEffect->SetDown( GetNtlStorageManager()->GetBoolData( dSTORAGE_GRAPHIC_CHARACTER_EFFECT ) );
        m_pScbWeatherEffect.SetValue( GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_WEATHER_EFFECT ), False )
        m_pScbTextureQuality.SetValue( GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_TEXTURE_LEVEL ), False )

    # m_pScbFps->SetValue(GetNtlStorageMTContainer()->GetDefaultInt(dSTORAGE_GRAPHIC_FPS));
    # SetFpsToolTip(m_pScbFps->GetValue());
    # CNtlApplication::m_uiFrameRate = m_pScbFps->GetValue();

    # FPS limiter checkbox: 0 = unlocked, >0 = FPS limit
    if True:  # scoped block (python does not have those, so here is an if)
        iFps = GetNtlStorageManager().GetIntData(dSTORAGE_GRAPHIC_FPS)
        bLimit = (iFps != 0)
        m_pChkFpsLimit.SetDown(bLimit)
        if bLimit:
            SetFpsSliderEnabled(True)
            m_pScbFps.SetValue(iFps)
            SetFpsToolTip(iFps)
        else:
            SetFpsSliderEnabled(False)

    # ��� �ӽ� ������ �����Ѵ�.
    # m_pScbTextureQuality->SetValue( 3 );
    #m_pScbCharacterDist->SetValue( 3 );
    # m_pBtnUpgradeEffect->SetDown( true );

    SetSSAAValue(GetNtlStorageManager().GetIntData(dSTORAGE_GRAPHIC_SSAA))

    LoadVSyncAndAnisotropy(False)

def OnReset(self) -> None:
    # Default
    SetComponentResolution(True)

    if CNtlApplication.GetInstance().IsFullScreen():
        m_iGamma = (GetNtlStorageMTContainer().GetDefaultFloat( dSTORAGE_GRAPHIC_GAMMA ) * 25.0)
        m_pScbGamma.SetValue(m_iGamma)

    m_pBtnWindowMode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_GRAPHIC_WINDOW_MODE ) )

    SetPreset( GetNtlStorageMTContainer().GetDefaultInt( dSTORAGE_GRAPHIC_PRESET ) )

    m_pScbFps.SetValue(GetNtlStorageManager().GetIntData(dSTORAGE_GRAPHIC_FPS))
    SetFpsToolTip(m_pScbFps.GetValue())

    # FPS limiter reset
    if True:  # scoped block (python does not have those, so here is an if)
        iFps = GetNtlStorageManager().GetIntData(dSTORAGE_GRAPHIC_FPS)
        bLimit = (iFps != 0)
        m_pChkFpsLimit.SetDown(bLimit)
        if bLimit:
            SetFpsSliderEnabled(True)
            m_pScbFps.SetValue(iFps)
            SetFpsToolTip(iFps)
        else:
            SetFpsSliderEnabled(False)

    SetSSAAValue(GetNtlStorageMTContainer().GetDefaultInt(dSTORAGE_GRAPHIC_SSAA))

    LoadVSyncAndAnisotropy(True)

def OnOk(self) -> None:
    # Apply
    SetGammaValue( m_pScbGamma.GetValue() )
    SetVideoMode( m_pCbbResolution.GetSelectedItemIndex() )
    SetFpsValue(m_pChkFpsLimit.IsDown() ? m_pScbFps.GetValue() : 0)

    # AA: store the value of the selected item (1 = off, 2 = SSAA 2x)
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SSAA, m_pCbbSSAA.GetItemData( m_pCbbSSAA.GetSelectedItemIndex() ) )

    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_WINDOW_MODE, m_pBtnWindowMode.IsDown() )

    if m_pBtnVSync:
        GetNtlStorageManager().SetData(dSTORAGE_GRAPHIC_VSYNC, m_pBtnVSync.IsDown() ? True : False)

    if m_pCbbAnisotropy and m_pCbbAnisotropy.GetSelectedItemIndex() >= 0:
        GetNtlStorageManager().SetData(dSTORAGE_GRAPHIC_ANISOTROPY, RwInt32(m_pCbbAnisotropy.GetItemData(m_pCbbAnisotropy.GetSelectedItemIndex())))

    # Preset
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_PRESET, m_pScbGraphicQuality.GetValue() )

    # 占쏙옙占쏙옙 占심쇽옙 占쏙옙占쏙옙
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_TERRAIN_RANGE, m_pScbTerrainDist.GetValue() )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_OBJECT_RANGE, m_pScbObjectDist.GetValue() )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_TERRAIN_SHADOW, m_pBtnTerrainShadow.IsDown() )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_WATER_EFFECT, m_pBtnWaterEffect.IsDown() )
    #GetNtlStorageManager()->SetData( dSTORAGE_GRAPHIC_CHARACTER_RANGE, m_pScbCharacterDist->GetValue() );
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_CHARACTER_SHADOW, m_pBtnCharacterShadow.IsDown() )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_MAGIC_EFFECT, m_pScbMagicEffect.GetValue() )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SHADER_HDR, m_pBtnHdrEffect.IsDown() )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_CHARACTER_EDGE, m_pBtnCartoonEdge.IsDown() )
    # GetNtlStorageManager()->SetData( dSTORAGE_GRAPHIC_CHARACTER_EFFECT, m_pBtnUpgradeEffect->IsDown() );
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_WEATHER_EFFECT, m_pScbWeatherEffect.GetValue() )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_TEXTURE_LEVEL, m_pScbTextureQuality.GetValue() )

    # 占쏙옙占쏙옙
    GetNtlStorageManager().ApplyStorageType( eNTL_STORAGE_GRAPHIC, eNTL_STORAGE_APPLY_ALL )

def OnCancel(self) -> None:
    CNtlApplication.GetInstance().SetGammaRamp( GetNtlStorageManager().GetFloatData(dSTORAGE_GRAPHIC_GAMMA) )

    # Restore FPS limiter state
    if True:  # scoped block (python does not have those, so here is an if)
        iFps = GetNtlStorageManager().GetIntData(dSTORAGE_GRAPHIC_FPS)
        bLimit = (iFps != 0)
        m_pChkFpsLimit.SetDown(bLimit)
        if bLimit:
            SetFpsSliderEnabled(True)
            m_pScbFps.SetValue(iFps)
            SetFpsToolTip(iFps)
        else:
            SetFpsSliderEnabled(False)

    SetSSAAValue(GetNtlStorageManager().GetIntData(dSTORAGE_GRAPHIC_SSAA))

    LoadVSyncAndAnisotropy(False)

def OnHandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventToggleFullScreen:
        pbFullScreen = bool( pMsg.pData )

        if not (*pbFullScreen):
            # SetComponentResolution();

            m_pStbGamma.SetTextColor( RGB(128, 128, 128), True )
            m_pScbGamma.Enable( False )
        else:
            # SetComponentResolution();

            m_pStbGamma.SetTextColor( RGB(255, 255, 255), True )
            m_pScbGamma.Enable( True )

def OnScrollBarChanged(self, nParam) -> None:
    # Offset 占쏙옙 占쏙옙占쏙옙占싱깍옙 占쏙옙占쏙옙占쏙옙 Dialog占쏙옙 크占썩만큼 Offset占쏙옙 占쌔댐옙.
    # CRectangle rtPos = m_pOptionWindow->GetPosition();
    m_pScrollDialog.SetPosition( 0 , -nParam )

def SetComponentResolution(self, bDefault=False*/) -> None:
    bFullScreen = CNtlApplication.GetInstance().IsFullScreen()
    listVideoMode = GetVideoModeList(bFullScreen)

    buf = [None] * 256  # was wchar_t[256]

    # If the application is toggled to full-screen <-> window mode
    # Close the listbox if it is currently popped up.
    pListBox = m_pCbbResolution.GetListBox()
    if pListBox.IsVisible():
        m_pCbbResolution.ToggleList()

    m_pCbbResolution.ClearAllItems()

    if bFullScreen:
        for e in :iterator it = listVideoMode.begin(); it != listVideoMode.end(); it += 1:
            tempvideoModeInfo = *it
            swprintf_s(buf, 256, GetDisplayStringManager().GetString("DST_OPTION_RESOLUTION_FORMAT"), tempvideoModeInfo.iWidth, tempvideoModeInfo.iHeight, tempvideoModeInfo.iColorDepth)

            m_pCbbResolution.AddItem(buf)
    else:
        for e in :iterator it = listVideoMode.begin(); it != listVideoMode.end(); it += 1:
            tempvideoModeInfo = *it
            swprintf_s(buf, 256, GetDisplayStringManager().GetString("DST_OPTION_RESOLUTION_FORMAT_WINMODE"), tempvideoModeInfo.iWidth, tempvideoModeInfo.iHeight)

            m_pCbbResolution.AddItem(buf)

    # #ifdef dOPTION_RESOLUTION_TEXT  (preprocessor? i barely know her)
    m_pCbbResolution.SetText(GetVideoModeText().c_str())
    # #else
    # RwVideoMode vm;
    # RwEngineGetVideoModeInfo(&vm, RwEngineGetCurrentVideoMode());

    m_sSelectMode.iWidth = CNtlApplication.GetInstance().GetUserWidth()
    m_sSelectMode.iHeight = CNtlApplication.GetInstance().GetUserHeight()
    m_sSelectMode.iColorDepth = CNtlApplication.GetInstance().GetBitDepth()

    nIndex = GetVideoMode( bDefault )

    # if( bFullScreen )
    m_pCbbResolution.SelectItem(nIndex)
    # else
    # m_pCbbResolution->SelectItem(-1);
    # #endif

    # m_pCbbResolution->Enable(B2b(bFullScreen));

def GetVideoMode(self, bDefault=False*/) -> "RwInt32":
    bFullScreen = CNtlApplication.GetInstance().IsFullScreen()
    listVideoMode = GetVideoModeList(bFullScreen)

    videoModeInfo: "SVideoModeInfo" = None
    GetSelectVideoMode(videoModeInfo)

    i = 0

    if bFullScreen:
        for e in :iterator it = listVideoMode.begin(); it != listVideoMode.end(); it += 1, i += 1:
            tempvideoModeInfo = *it
            if bDefault:
                if GetNtlStorageMTContainer().GetDefaultInt( dSTORAGE_GRAPHIC_SELECT_VIDEODEPTH ) == tempvideoModeInfo.iColorDepth and GetNtlStorageMTContainer().GetDefaultInt( dSTORAGE_GRAPHIC_SELECT_VIDEOHEIGHT ) == tempvideoModeInfo.iHeight and GetNtlStorageMTContainer().GetDefaultInt( dSTORAGE_GRAPHIC_SELECT_VIDEOWIDTH ) == tempvideoModeInfo.iWidth:
                    return i

            else:
                if videoModeInfo.iColorDepth == tempvideoModeInfo.iColorDepth and videoModeInfo.iHeight == tempvideoModeInfo.iHeight and videoModeInfo.iWidth == tempvideoModeInfo.iWidth:
                    return i
    else:
        for e in :iterator it = listVideoMode.begin(); it != listVideoMode.end(); it += 1, i += 1:
            tempvideoModeInfo = *it
            if bDefault:
                if GetNtlStorageMTContainer().GetDefaultInt( dSTORAGE_GRAPHIC_SELECT_VIDEOHEIGHT ) == tempvideoModeInfo.iHeight and GetNtlStorageMTContainer().GetDefaultInt( dSTORAGE_GRAPHIC_SELECT_VIDEOWIDTH ) == tempvideoModeInfo.iWidth:
                    return i

            else:
                if videoModeInfo.iHeight == tempvideoModeInfo.iHeight and videoModeInfo.iWidth == tempvideoModeInfo.iWidth:
                    return i

    return -1

def SetVideoMode(self, iIndex) -> None:
    bFullScreen = CNtlApplication.GetInstance().IsFullScreen()
    listVideoMode = GetVideoModeList(bFullScreen)
    i = 0

    if bFullScreen:
        for e in :iterator it = listVideoMode.begin(); it != listVideoMode.end(); it += 1, i += 1:
            tempvideoModeInfo = *it
            if iIndex == i:
                SelectVideoMode(tempvideoModeInfo.iWidth, tempvideoModeInfo.iHeight, tempvideoModeInfo.iColorDepth)
    else:
        for e in :iterator it = listVideoMode.begin(); it != listVideoMode.end(); it += 1, i += 1:
            tempvideoModeInfo = *it
            if iIndex == i:
                SelectVideoModeWin(tempvideoModeInfo.iWidth, tempvideoModeInfo.iHeight)

def GetVideoModeText(self) -> "str":
    tempvideoModeInfo: "SVideoModeInfo" = None
    GetSelectVideoMode(tempvideoModeInfo)

    buf = [None] * 256  # was wchar_t[256]
    swprintf_s(buf, 256, GetDisplayStringManager().GetString("DST_OPTION_RESOLUTION_FORMAT"), tempvideoModeInfo.iWidth, tempvideoModeInfo.iHeight, tempvideoModeInfo.iColorDepth)

    return buf

def SetVideoModeText(self, strText) -> None:
    tempvideoModeInfo: "SVideoModeInfo" = None
    ZeroMemory(tempvideoModeInfo, len(tempvideoModeInfo))
    swscanf_s(strText.c_str(), GetDisplayStringManager().GetString("DST_OPTION_RESOLUTION_FORMAT"), tempvideoModeInfo.iWidth, tempvideoModeInfo.iHeight, tempvideoModeInfo.iColorDepth)
    SelectVideoMode(tempvideoModeInfo.iWidth, tempvideoModeInfo.iHeight, tempvideoModeInfo.iColorDepth)

def GetGammaValue(self) -> "RwInt32":
    return (GetNtlStorageManager().GetFloatData( dSTORAGE_GRAPHIC_GAMMA ) * 25.0);

def SetGammaValue(self, iValue) -> None:
    m_iGamma = iValue
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_GAMMA , m_iGamma * 0.04 )

def OnGammaChanged(self, iParam) -> None:
    CNtlApplication.GetInstance().SetGammaRamp( iParam * 0.04 )

def SetFpsValue(self, iValue) -> None:
    GetNtlStorageManager().SetData(dSTORAGE_GRAPHIC_FPS, iValue)

    # 0 = unlocked (the app main loop skips the throttle), >0 = FPS limit
    CNtlApplication.m_uiFrameRate = (iValue > 0) ? iValue : 0

def OnFpsSliderMoved(self, iValue) -> None:
    SetFpsToolTip(iValue)

def SetFpsToolTip(self, iValue) -> None:
    toolTipBuf = [None] * 50  # was char[50]
    sprintf(toolTipBuf, "%d", iValue)
    m_pScbFps.SetToolTip(toolTipBuf)

def SetFpsSliderEnabled(self, bEnable) -> None:
    if bEnable:
        m_pScbFps.Enable(True)
        m_pScbFps.SetAlpha(255)
        m_pStbFps.SetTextColor(RGB(255, 255, 255), True)
    else:
        # Disabled state: dim the slider track/thumb and gray the label.
        m_pScbFps.Enable(False)
        m_pScbFps.SetAlpha(128)
        m_pStbFps.SetTextColor(RGB(128, 128, 128), True)

def OnFpsLimitToggled(self, pComponent, bDown) -> None:
    # bDown = limiter enabled (slider usable), otherwise unlocked.
    SetFpsSliderEnabled(bDown)

def LoadVSyncAndAnisotropy(self, bDefault) -> None:
    if m_pBtnVSync:
        bVSync = bDefault ? GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_GRAPHIC_VSYNC)
        super().__init__()  # was a C++ initializer list: GetNtlStorageManager()->GetBoolData(dSTORAGE_GRAPHIC_VSYNC)
        m_pBtnVSync.SetDown(bVSync ? True : False)

    if m_pCbbAnisotropy:
        iLevel = bDefault ? GetNtlStorageMTContainer().GetDefaultInt(dSTORAGE_GRAPHIC_ANISOTROPY)
        super().__init__()  # was a C++ initializer list: GetNtlStorageManager()->GetIntData(dSTORAGE_GRAPHIC_ANISOTROPY)

        # stored as the level (1, 2, 4, 8, 16), item n holds 2^n; a level in between takes the one below it
        iIndex = 0
        while iIndex < 4 and (1 << (iIndex + 1)) <= iLevel:
            iIndex += 1

        m_pCbbAnisotropy.SelectItem(iIndex)

def SetSSAAValue(self, iValue) -> None:
    if iValue < 1:
        iValue = 1
    if iValue > 6:
        iValue = 6

    # Stored value: 1 = off, 2 = SSAA 2x, 3 = FXAA,
    # 4 = MSAA 2x, 5 = MSAA 4x, 6 = MSAA 8x.
    # Select the matching combo index.
    nIndex = iValue - 1
    m_pCbbSSAA.SelectItem(nIndex)

def OnSSAAChanged(self, iValue) -> None:
    SetSSAAToolTip(iValue)

def SetSSAAToolTip(self, iValue) -> None:
    m_pCbbSSAA.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_SSAA" ) )

def SelectVideoMode(self, iWidth, iHeight, iColorDepth) -> None:
    if m_sSelectMode.iWidth == iWidth and m_sSelectMode.iHeight == iHeight and m_sSelectMode.iColorDepth == iColorDepth:
        return

    m_sSelectMode.iWidth = iWidth
    m_sSelectMode.iHeight = iHeight
    m_sSelectMode.iColorDepth = iColorDepth

    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEOWIDTH, iWidth )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEOHEIGHT, iHeight )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEODEPTH, iColorDepth )

    # CNtlApplication::GetInstance()->ChangeVideoMode( iWidth, iHeight, iColorDepth );

def SelectVideoModeWin(self, iWidth, iHeight) -> None:
    if m_sSelectMode.iWidth == iWidth and m_sSelectMode.iHeight == iHeight:
        return

    m_sSelectMode.iWidth = iWidth
    m_sSelectMode.iHeight = iHeight

    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEOWIDTH, iWidth )
    GetNtlStorageManager().SetData( dSTORAGE_GRAPHIC_SELECT_VIDEOHEIGHT, iHeight )

def GetSelectVideoMode(self, sVideoModeInfo) -> None:
    sVideoModeInfo = m_sSelectMode

def GetVideoModeList(self, bFullMode) -> "ListVideoMode":
    numVidModes = RwEngineGetNumVideoModes()

    if bFullMode:
        if m_listFullVideo.size() == 0:
            vidModemInfo: "RwVideoMode" = None
            for vidMode in range(0, numVidModes):
                RwEngineGetVideoModeInfo(vidModemInfo, vidMode)

                sInfo: "SVideoModeInfo" = None

                sInfo.iWidth = vidModemInfo.width
                sInfo.iHeight = vidModemInfo.height
                sInfo.iColorDepth = vidModemInfo.depth

                if vidModemInfo.width > 800 and vidModemInfo.height > 600:
                    if vidModemInfo.flags & rwVIDEOMODEEXCLUSIVE:
                        m_listFullVideo.push_back(sInfo)

        return m_listFullVideo
    else:
        if m_listWinVideo.size() == 0:
            vidModemInfo: "RwVideoMode" = None
            for vidMode in range(0, numVidModes):
                RwEngineGetVideoModeInfo(vidModemInfo, vidMode)

                sInfo: "SVideoModeInfo" = None

                sInfo.iWidth = vidModemInfo.width
                sInfo.iHeight = vidModemInfo.height
                sInfo.iColorDepth = vidModemInfo.depth

                bUnique = True
                for each( SVideoModeInfo sWinInfo in m_listWinVideo )
                    if sWinInfo.iWidth == sInfo.iWidth and sWinInfo.iHeight == sInfo.iHeight:
                        bUnique = False

                if bUnique:
                    if vidModemInfo.width > 800 and vidModemInfo.height > 600:
                        if vidModemInfo.flags & rwVIDEOMODEEXCLUSIVE:
                            m_listWinVideo.push_back(sInfo)

        return m_listWinVideo

def SetPreset(self, nLevel) -> None:
    match nLevel:
        case eQUALITY_LOW:
            m_pScbGraphicQuality.SetValue( 0 )

            m_pScbTerrainDist.SetValue( 0, False )
            m_pScbObjectDist.SetValue( 0, False )
            m_pBtnTerrainShadow.SetDown( False )
            m_pBtnWaterEffect.SetDown( False )
            #m_pScbCharacterDist->SetValue( 1, FALSE);
            m_pBtnCharacterShadow.SetDown( False )
            m_pScbMagicEffect.SetValue( 1, False )
            m_pBtnHdrEffect.SetDown( False )
            m_pBtnCartoonEdge.SetDown( False )
            # m_pBtnUpgradeEffect->SetDown( FALSE );
            m_pScbWeatherEffect.SetValue( 0, False )
            m_pScbTextureQuality.SetValue( 0, False )
        break
        case eQUALITY_MIDDLE:
            m_pScbGraphicQuality.SetValue( 1 )

            m_pScbTerrainDist.SetValue( 2, False )
            m_pScbObjectDist.SetValue( 2, False )
            m_pBtnTerrainShadow.SetDown( True )
            m_pBtnWaterEffect.SetDown( False )
            #m_pScbCharacterDist->SetValue( 1, FALSE );
            m_pBtnCharacterShadow.SetDown( True )
            m_pScbMagicEffect.SetValue( 2, False )
            m_pBtnHdrEffect.SetDown( False )
            m_pBtnCartoonEdge.SetDown( True )
            # m_pBtnUpgradeEffect->SetDown( TRUE );
            m_pScbWeatherEffect.SetValue( 0, False )
            m_pScbTextureQuality.SetValue( 1, False )
        break
        case eQUALITY_HIGH:
            m_pScbGraphicQuality.SetValue( 2 )

            m_pScbTerrainDist.SetValue( 3, False )
            m_pScbObjectDist.SetValue( 3, False )
            m_pBtnTerrainShadow.SetDown( True )
            m_pBtnWaterEffect.SetDown( True )
            #m_pScbCharacterDist->SetValue( 3, FALSE );
            m_pBtnCharacterShadow.SetDown( True )
            m_pScbMagicEffect.SetValue( 3, False )
            m_pBtnHdrEffect.SetDown( True )
            m_pBtnCartoonEdge.SetDown( True )
            # m_pBtnUpgradeEffect->SetDown( TRUE );
            m_pScbWeatherEffect.SetValue( 1, False )
            m_pScbTextureQuality.SetValue( 2, False )
        break
        case eQUALITY_USER:
            m_pScbGraphicQuality.SetValue( 3 )
        break
        case _:
            break

def OnOtherDataChanged(self, nParam) -> None:
    SetPreset( eQUALITY_USER )

def OnOtherDataToggled(self, pComponent, bToggle) -> None:
    SetPreset( eQUALITY_USER )

def OnAbsoluteMouseWheel(self, nFlag, sDelta, pos) -> None:
    # If the application is toggled to full-screen <-> window mode
    # Close the listbox if it is currently popped up.
    pListBox = m_pCbbResolution.GetListBox()
    if pListBox.IsVisible():
        m_pCbbResolution.ToggleList()

    if m_pCbbAnisotropy and m_pCbbAnisotropy.GetListBox().IsVisible():
        m_pCbbAnisotropy.ToggleList()

    CAPTURE_MOUSEWHEELMOVE_SCROLLBAR( m_pThis.IsVisible() ,m_pThis, m_pThis, m_pThisScrollBar, sDelta * 12, pos )

def OnListToggled(self, bToggled, pComponent) -> None:
    if bToggled:
        pComponent.Raise()
    else:
        pComponent.Lower()

def RestoreHandler(self) -> "int":
    SetComponentResolution()

    return True
