# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLDBOSettingDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLDBOSettingDlg.cpp` (601 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLDBOSettingDlg.cpp
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/


from stdafx import *  # noqa: F403 (it is fine)
from DLDBOSettingDlg import *  # noqa: F403 (it is fine)
from DLMessageDef import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)
from DLSystemEnv import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif


#////////////////////////////////////////////////////////////////////////
#
# Layout of the option dialog (350 x 500)
#
#////////////////////////////////////////////////////////////////////////


class Anonymous:  # namespace (namespaces are just classes if you squint)
    @dataclass  # was a struct
    class sSLIDER_LAYOUT:
        self.nButtonY: "int" = None
        self.nSliderY: "int" = None
        self.nRangeMax: "int" = None

    const sSLIDER_LAYOUT s_asSliderLayout[CDLDBOSettingDlg.eSLIDER_COUNT] =

    const unsigned int s_auiVolumeKey[4] =
        DL_STORAGE_SOUND_MAIN_VOLUME,
        DL_STORAGE_SOUND_BACK_VOLUME,
        DL_STORAGE_SOUND_EFFECT_VOLUME,
        DL_STORAGE_SOUND_ENV_VOLUME,

    # Graphic keys written by the low / normal / high presets
    class ePRESET_VALUE_TYPE(IntEnum):
        ePRESET_VALUE_INT = auto()
        ePRESET_VALUE_BOOL = auto()

    PRESET_KEY_COUNT = 10
    PRESET_COUNT = 3

    const unsigned int s_auiPresetKey[PRESET_KEY_COUNT] =
        DL_STORAGE_GRAPHIC_TERRAIN_RANGE,
        DL_STORAGE_GRAPHIC_OBJECT_RANGE,
        DL_STORAGE_GRAPHIC_TERRAIN_SHADOW,
        DL_STORAGE_GRAPHIC_WATER_EFFECT,
        DL_STORAGE_GRAPHIC_CHARACTER_SHADOW,
        DL_STORAGE_GRAPHIC_MAGIC_EFFECT,
        DL_STORAGE_GRAPHIC_SHADER_HDR,
        DL_STORAGE_GRAPHIC_CHARACTER_EDGE,
        DL_STORAGE_GRAPHIC_WEATHER_EFFECT,
        DL_STORAGE_GRAPHIC_TEXTURE_LEVEL,

    const int s_anPresetKeyType[PRESET_KEY_COUNT] =
        ePRESET_VALUE_INT, ePRESET_VALUE_INT, ePRESET_VALUE_BOOL, ePRESET_VALUE_BOOL, ePRESET_VALUE_BOOL,
        ePRESET_VALUE_INT, ePRESET_VALUE_BOOL, ePRESET_VALUE_BOOL, ePRESET_VALUE_INT, ePRESET_VALUE_INT,

    const int s_anPresetValue[PRESET_COUNT][PRESET_KEY_COUNT] =

    # Texts drawn by OnPaint
    @dataclass  # was a struct
    class sLABEL:
        self.uiMsgID: "int" = None
        self.bBold: "bool" = None
        self.clrText: "COLORREF" = None
        self.rc: "RECT" = None
        self.uiFormat: "UINT" = None

    LABEL_WHITE = RGB( 255, 255, 255 )
    LABEL_YELLOW = RGB( 255, 255, 0 )
    LABEL_ORANGE = RGB( 211, 144, 3 )

    const sLABEL s_asLabel[] =


#////////////////////////////////////////////////////////////////////////
#
# CDLDBOSettingDlg
#
#////////////////////////////////////////////////////////////////////////


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CBitmapDlg( IDD_DBO_SETTING_DLG, pParent )
    m_pFontBold = None
    m_pFont = None

def __del__(self):
    if m_pFontBold:
        del m_pFontBold
        m_pFontBold = None

    if m_pFont:
        del m_pFont
        m_pFont = None

def DoDataExchange(self, pDX) -> None:
    CBitmapDlg.DoDataExchange( pDX )

    DDX_Control( pDX, IDC_SETTING_CLOSE_X, m_ctrCloseX )
    DDX_Control( pDX, IDC_SETTING_RESOLUTION, m_ctrResolution )

    DDX_Control( pDX, IDC_SETTING_GAMMA_LEFT, m_asSlider[eSLIDER_GAMMA].ctrLeft )
    DDX_Control( pDX, IDC_SETTING_GAMMA, m_asSlider[eSLIDER_GAMMA].ctrSlider )
    DDX_Control( pDX, IDC_SETTING_GAMMA_RIGHT, m_asSlider[eSLIDER_GAMMA].ctrRight )

    DDX_Control( pDX, IDC_SETTING_QUALITY_LEFT, m_asSlider[eSLIDER_QUALITY].ctrLeft )
    DDX_Control( pDX, IDC_SETTING_QUALITY, m_asSlider[eSLIDER_QUALITY].ctrSlider )
    DDX_Control( pDX, IDC_SETTING_QUALITY_RIGHT, m_asSlider[eSLIDER_QUALITY].ctrRight )

    DDX_Control( pDX, IDC_SETTING_WINDOW_MODE, m_ctrWindowMode )

    DDX_Control( pDX, IDC_SETTING_MAIN_LEFT, m_asSlider[eSLIDER_MAIN_VOLUME].ctrLeft )
    DDX_Control( pDX, IDC_SETTING_MAIN_VOLUME, m_asSlider[eSLIDER_MAIN_VOLUME].ctrSlider )
    DDX_Control( pDX, IDC_SETTING_MAIN_RIGHT, m_asSlider[eSLIDER_MAIN_VOLUME].ctrRight )

    DDX_Control( pDX, IDC_SETTING_BGM_LEFT, m_asSlider[eSLIDER_BGM_VOLUME].ctrLeft )
    DDX_Control( pDX, IDC_SETTING_BGM_VOLUME, m_asSlider[eSLIDER_BGM_VOLUME].ctrSlider )
    DDX_Control( pDX, IDC_SETTING_BGM_RIGHT, m_asSlider[eSLIDER_BGM_VOLUME].ctrRight )

    DDX_Control( pDX, IDC_SETTING_EFFECT_LEFT, m_asSlider[eSLIDER_EFFECT_VOLUME].ctrLeft )
    DDX_Control( pDX, IDC_SETTING_EFFECT_VOLUME, m_asSlider[eSLIDER_EFFECT_VOLUME].ctrSlider )
    DDX_Control( pDX, IDC_SETTING_EFFECT_RIGHT, m_asSlider[eSLIDER_EFFECT_VOLUME].ctrRight )

    DDX_Control( pDX, IDC_SETTING_ENV_LEFT, m_asSlider[eSLIDER_ENV_VOLUME].ctrLeft )
    DDX_Control( pDX, IDC_SETTING_ENV_VOLUME, m_asSlider[eSLIDER_ENV_VOLUME].ctrSlider )
    DDX_Control( pDX, IDC_SETTING_ENV_RIGHT, m_asSlider[eSLIDER_ENV_VOLUME].ctrRight )

    DDX_Control( pDX, IDC_SETTING_APPLY, m_ctrApply )
    DDX_Control( pDX, IDC_SETTING_DEFAULT, m_ctrDefault )
    DDX_Control( pDX, IDC_SETTING_CLOSE, m_ctrClose )

def OnInitDialog(self) -> "BOOL":
    CBitmapDlg.OnInitDialog()

    # Fonts of the labels
    strFaceName = DLGetMessage_ToUI( eDL_MSG_UI_FONT_NAME )

    m_pFontBold = CreateDlgFont( True, strFaceName, 13 )
    m_pFont = CreateDlgFont( False, strFaceName, 13 )

    # Background image 설정
    MoveWindow( 0, 0, 350, 500 )

    EnableEasyMove()
    SetBitmap( IDB_SETTING_BACK )
    SetStyle( LO_RESIZE )
    SetTransparentColor( RGB( 0, 255, 0 ) )

    # Parent window 중앙으로 이동
    rcParent: "CRect" = None
    pParent = GetParent()
    if pParent:
        pParent.GetWindowRect( rcParent )
    else:
        rcParent.SetRect( 0, 0, GetSystemMetrics( SM_CXSCREEN ), GetSystemMetrics( SM_CYSCREEN ) )

    MoveWindow( rcParent.left + rcParent.Width() / 2 - 175, rcParent.top + rcParent.Height() / 2 - 250, 350, 500 )

    # Close 버튼
    m_ctrCloseX.SetButtonImg( IDB_DEV_CLOSE_UP, IDB_DEV_CLOSE_DOWN, IDB_DEV_CLOSE_FOC )
    m_ctrCloseX.MoveWindow( 331, 5, 14, 14 )

    # 해상도
    m_ctrResolution.MoveWindow( 157, 84, 153, 21 )

    # Sliders
    for i in range(0, eSLIDER_COUNT):
        sGroup = m_asSlider[i]
        sLayout = s_asSliderLayout[i]

        sGroup.ctrLeft.SetButtonImg( IDB_SETTING_LEFT_UP, IDB_SETTING_LEFT_UP, IDB_SETTING_LEFT_FOC )
        sGroup.ctrLeft.MoveWindow( 157, sLayout.nButtonY, 12, 12 )

        sGroup.ctrSlider.InitSlider( IDB_SLIDER_THUMB, IDB_SLIDER_CHANNEL )
        sGroup.ctrSlider.SetRange( 0, sLayout.nRangeMax, False )
        sGroup.ctrSlider.MoveWindow( 170, sLayout.nSliderY, 127, 20 )

        sGroup.ctrRight.SetButtonImg( IDB_SETTING_RIGHT_UP, IDB_SETTING_RIGHT_UP, IDB_SETTING_RIGHT_FOC )
        sGroup.ctrRight.MoveWindow( 299, sLayout.nButtonY, 12, 12 )

        # 창 모드 check box sits between the graphic and the sound sliders
        if eSLIDER_QUALITY == i:
            m_ctrWindowMode.MoveWindow( 93, 193, 12, 12 )

    # 적용 / 기본값 / 닫기
    apButton = [ m_ctrApply, m_ctrDefault, m_ctrClose ]
    anButtonX = [ 29, 138, 247 ]
    auiButtonMsg = [ eDL_MSG_OPTION_APPLY, eDL_MSG_OPTION_DEFAULT, eDL_MSG_OPTION_CLOSE ]

    for i in range(0, 3):
        apButton[i].SetButtonImg( IDB_SETTING_BTN_UP, IDB_SETTING_BTN_DOWN, IDB_SETTING_BTN_FOC )
        apButton[i].MoveWindow( anButtonX[i], 464, 72, 25 )
        apButton[i].SetTextColor( RGB( 255, 255, 255 ), RGB( 100, 100, 100 ) )
        apButton[i].SetButtonText( DLGetMessage_ToUI( auiButtonMsg[i] ) )

    RefreshResolutionList()

    CDLSystemEnv.GetInstance().Load()

    LoadOption()

    return True

def CreateDlgFont(self, bBold, strFaceName, nHeight) -> "CFont":
    sLogFont: "LOGFONT" = None
    memset( sLogFont, 0, len( sLogFont ) )

    _tcsncpy_s( sLogFont.lfFaceName, LF_FACESIZE, strFaceName, _TRUNCATE )
    sLogFont.lfHeight = nHeight
    sLogFont.lfWeight = bBold ? FW_BOLD : FW_NORMAL
    sLogFont.lfCharSet = DEFAULT_CHARSET

    pFont = CFont
    if not pFont.CreateFontIndirect( sLogFont ):
        del pFont
        return None

    return pFont

def RefreshResolutionList(self) -> None:
    m_ctrResolution.ResetContent()
    m_defResolutionList.clear()

    bWindowMode = ( BST_CHECKED == m_ctrWindowMode.GetCheck() )

    EnumResolution( m_defResolutionList, bWindowMode )

    for t in :iterator it = m_defResolutionList.begin(); it != m_defResolutionList.end(); it += 1:
        nIndex = m_ctrResolution.AddString( it.first )
        m_ctrResolution.SetItemDataPtr( nIndex, it.second )

def EnumResolution(self, defList, bWindowMode) -> None:
    hDC = .CreateDC( _T( "DISPLAY" ), None, None, None )

    nScreenWidth = .GetDeviceCaps( hDC, HORZRES )
    nScreenHeight = .GetDeviceCaps( hDC, VERTRES )
    nScreenBits = .GetDeviceCaps( hDC, BITSPIXEL )
    nScreenRefresh = .GetDeviceCaps( hDC, VREFRESH )

    .DeleteDC( hDC )

    sDevMode: "DEVMODE" = None
    memset( sDevMode, 0, len( sDevMode ) )
    sDevMode.dmSize = len( sDevMode )

    while True:  # was: for(DWORD dwMode = 0; ::EnumDisplaySettings( NULL, dwMode, &sDevMode ); ++dwMode)  TODO(snake): figure out what this loop does
        nWidth = sDevMode.dmPelsWidth
        nHeight = sDevMode.dmPelsHeight
        nBits = sDevMode.dmBitsPerPel

        if nWidth < 1024 or nHeight < 768:
            continue

        if bWindowMode:
            # The window has to fit on the desktop and use its color depth
            if nWidth > nScreenWidth or nHeight > nScreenHeight or nBits != nScreenBits:
                continue
        else:
            if nBits < 16:
                continue

        if sDevMode.dmDisplayFrequency != nScreenRefresh:
            continue

        strKey: "CString" = None
        strKey.Format( _T( "%d*%d*%dBit" ), nWidth, nHeight, nBits )

        if defList.find( strKey ) == defList.end():
            defList[strKey] = sDevMode

def FindResolution(self, nWidth, nHeight, nDepth) -> "DEVMODE":
    strKey: "CString" = None
    strKey.Format( _T( "%d*%d*%dBit" ), nWidth, nHeight, nDepth )

    it = m_defResolutionList.find( strKey )
    if it != m_defResolutionList.end():
        return &it.second

    # Same size with another color depth
    strPrefix: "CString" = None
    strPrefix.Format( _T( "%d*%d*" ), nWidth, nHeight )

    for it in range(m_defResolutionList.begin(), m_defResolutionList.end()):
        if 0 == it.first.Find( strPrefix ):
            return &it.second

    return None

def LoadOption(self) -> None:
    pEnv = CDLSystemEnv.GetInstance()

    # 해상도
    pDevMode = FindResolution( pEnv.GetInt( DL_STORAGE_GRAPHIC_SELECT_VIDEOWIDTH ), pEnv.GetInt( DL_STORAGE_GRAPHIC_SELECT_VIDEOHEIGHT ), pEnv.GetInt( DL_STORAGE_GRAPHIC_SELECT_VIDEODEPTH ) )
    if pDevMode:
        nCount = m_ctrResolution.GetCount()

        for i in range(0, nCount):
            if m_ctrResolution.GetItemDataPtr( i ) == pDevMode:
                m_ctrResolution.SetCurSel( i )
                break

    # 밝기 / 품질
    m_asSlider[eSLIDER_GAMMA].ctrSlider.SetPos( pEnv.GetInt( DL_STORAGE_GRAPHIC_GAMMA ) )
    m_asSlider[eSLIDER_GAMMA].ctrSlider.Invalidate( True )

    m_asSlider[eSLIDER_QUALITY].ctrSlider.SetPos( pEnv.GetInt( DL_STORAGE_GRAPHIC_PRESET ) )
    m_asSlider[eSLIDER_QUALITY].ctrSlider.Invalidate( True )

    # 창 모드
    m_ctrWindowMode.SetCheck( pEnv.GetBool( DL_STORAGE_GRAPHIC_WINDOW_MODE ) ? BST_CHECKED : BST_UNCHECKED )

    # 볼륨
    for i in range(0, 4):
        ctrSlider = m_asSlider[eSLIDER_MAIN_VOLUME + i].ctrSlider

        ctrSlider.SetPos( ( pEnv.GetFloat( s_auiVolumeKey[i] ) * 100.0 ) )
        ctrSlider.Invalidate( True )

def SaveOption(self) -> "bool":
    pEnv = CDLSystemEnv.GetInstance()

    nSel = m_ctrResolution.GetCurSel()
    pDevMode = ( CB_ERR == nSel ) ? None : m_ctrResolution.GetItemDataPtr( nSel )

    if None == pDevMode or (DEVMODE*)-1 == pDevMode:
        DLSendMessage_ToUser( eDL_MSG_SELECT_RESOLUTION )

        return False

    # 해상도
    pEnv.SetInt( DL_STORAGE_GRAPHIC_SELECT_VIDEOWIDTH, pDevMode.dmPelsWidth )
    pEnv.SetInt( DL_STORAGE_GRAPHIC_SELECT_VIDEOHEIGHT, pDevMode.dmPelsHeight )
    pEnv.SetInt( DL_STORAGE_GRAPHIC_SELECT_VIDEODEPTH, pDevMode.dmBitsPerPel )

    # 밝기 (the retail launcher stores the slider position as is)
    pEnv.SetInt( DL_STORAGE_GRAPHIC_GAMMA, m_asSlider[eSLIDER_GAMMA].ctrSlider.GetPos() )

    # 품질 preset; 사용자 설정(3) keeps the individual graphic keys
    nPreset = m_asSlider[eSLIDER_QUALITY].ctrSlider.GetPos()
    pEnv.SetInt( DL_STORAGE_GRAPHIC_PRESET, nPreset )

    if nPreset >= 0 and nPreset < PRESET_COUNT:
        for i in range(0, PRESET_KEY_COUNT):
            if ePRESET_VALUE_BOOL == s_anPresetKeyType[i]:
                pEnv.SetBool( s_auiPresetKey[i], 0 != s_anPresetValue[nPreset][i] )
            else:
                pEnv.SetInt( s_auiPresetKey[i], s_anPresetValue[nPreset][i] )

    # 창 모드
    pEnv.SetBool( DL_STORAGE_GRAPHIC_WINDOW_MODE, BST_CHECKED == m_ctrWindowMode.GetCheck() )

    # 볼륨
    for i in range(0, 4):
        pEnv.SetFloat( s_auiVolumeKey[i], ( m_asSlider[eSLIDER_MAIN_VOLUME + i].ctrSlider.GetPos() / 100.0 ) )

    return True

def SaveOptionFile(self) -> None:
    # ".\user" 폴더가 없으면 만든다
    sFindData: "WIN32_FIND_DATAA" = None
    hFind = .FindFirstFileA( DL_SYSTEM_ENV_FOLDER, sFindData )

    if INVALID_HANDLE_VALUE == hFind or not ( sFindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ):
        .CreateDirectoryA( DL_SYSTEM_ENV_FOLDER, None )

    if INVALID_HANDLE_VALUE != hFind:
        .FindClose( hFind )

    CDLSystemEnv.GetInstance().Save()

def StepSlider(self, nSlider, nStep) -> None:
    ctrSlider = m_asSlider[nSlider].ctrSlider

    ctrSlider.SetPos( ctrSlider.GetPos() + nStep )
    ctrSlider.Invalidate( True )

def OnBnClickedClose(self) -> None:
    OnCancel()

def OnBnClickedApply(self) -> None:
    if SaveOption():
        SaveOptionFile()

def OnBnClickedDefault(self) -> None:
    CDLSystemEnv.GetInstance().Reset()

    LoadOption()

    SaveOptionFile()

def OnBnClickedWindowMode(self) -> None:
    RefreshResolutionList()

def OnPaint(self) -> None:
    CPaintDC dc( self )

    dc.SetBkMode( TRANSPARENT )

    for i in range(0, _countof( s_asLabel )):
        sLabel = s_asLabel[i]

        pFont = sLabel.bBold ? m_pFontBold : m_pFont
        pOldFont = pFont ? dc.SelectObject( pFont ) : None

        dc.SetTextColor( sLabel.clrText )

        CRect rc( sLabel.rc )
        strText = DLGetMessage_ToUI( sLabel.uiMsgID )

        dc.DrawText( strText, rc, sLabel.uiFormat )

        if pOldFont:
            dc.SelectObject( pOldFont )

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnGammaLeft):
        def ON_BN_CLICKED(arg0, OnGammaRight):
            def ON_BN_CLICKED(arg0, OnQualityLeft):
                def ON_BN_CLICKED(arg0, OnQualityRight):
                    def ON_BN_CLICKED(arg0, OnMainVolumeLeft):
                        def ON_BN_CLICKED(arg0, OnMainVolumeRight):
                            def ON_BN_CLICKED(arg0, OnBgmVolumeLeft):
                                def ON_BN_CLICKED(arg0, OnBgmVolumeRight):
                                    def ON_BN_CLICKED(arg0, OnEffectVolumeLeft):
                                        def ON_BN_CLICKED(arg0, OnEffectVolumeRight):
                                            def ON_BN_CLICKED(arg0, OnEnvVolumeLeft):
                                                def ON_BN_CLICKED(arg0, OnEnvVolumeRight):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedClose):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedApply):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedDefault):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedClose):
                                                                    def ON_WM_PAINT():
                                                                        def ON_BN_CLICKED(arg0, OnBnClickedWindowMode):
                                                                            def END_MESSAGE_MAP():
                                                                                pass  # TODO(snake): port the rest of this
