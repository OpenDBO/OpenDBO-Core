# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionWindowGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/OptionWindowGui.cpp` (1113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from CEventHandler import *  # noqa: F403 (it is fine)

from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlStorageMTContainer import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)

# Presentation
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from MoviePlayer import *  # noqa: F403 (it is fine)

# Option
from OptionWindowGui import *  # noqa: F403 (it is fine)
from OptionBase import *  # noqa: F403 (it is fine)
from OptionControlTab import *  # noqa: F403 (it is fine)
from OptionChattingTab import *  # noqa: F403 (it is fine)
from OptionGraphicTab import *  # noqa: F403 (it is fine)
from OptionFilter import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////
# Class : COptionWindowGui
#//////////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    m_pTitle(None), m_pTabButton(None), m_pCloseButton(None), m_pResetButton(None), m_pOkButton(None), m_pCancelButton(None),
m_pScrollBar(None)
    memset(m_apOptionTab, None, len(void*) * OPTION_NUM)
    memset(m_apVirtualComponent, None, len(void*) * dOPTION_VIRTUAL_NUM)
    memset(m_apOptionButton, None, len(void*) * OPTION_NUM)

    m_eLastType = SYSTEM
    m_eLastTab = SYSTEM_GRAPHIC

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("COptionWindowGui::Create")

    # Component Setting
    if not CNtlPLGui.Create("", "gui\\OptionWnd.srf", "gui\\OptionWnd.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pTabButton = (gui.CTabButton*)GetComponent("tabOption")
    m_pCloseButton = (gui.CButton*)GetComponent("btnClose")

    m_pResetButton = (gui.CButton*)GetComponent("btnReset")
    m_pOkButton = (gui.CButton*)GetComponent("btnOk")
    m_pCancelButton = (gui.CButton*)GetComponent("btnCancel")

    m_pScrollBar = (gui.CScrollBar*)GetComponent("scbScroll")

    m_pHideComponent = GetComponent("dlgOptionHide")

    m_apVirtualComponent[0] = GetComponent("dlgOption1")
    m_apVirtualComponent[1] = GetComponent("dlgOption2")
    m_apVirtualComponent[2] = GetComponent("dlgOption3")
    m_apVirtualComponent[3] = GetComponent("dlgOption4")
    m_apVirtualComponent[4] = GetComponent("dlgOption5")
    m_apVirtualComponent[5] = GetComponent("dlgOption6")
    m_apVirtualComponent[6] = GetComponent("dlgOption7")
    m_apVirtualComponent[7] = GetComponent("dlgOption8")
    m_apVirtualComponent[8] = GetComponent("dlgOption9")

    # Add the "Filter" button for "Extra" in button 1
    m_apOptionButton[SYSTEM_GRAPHIC] = m_apOptionButton[GAME_CONTROL] = m_apOptionButton[EXTRA_FILTER] = (gui.CButton*)GetComponent("btnOption1")
    m_apOptionButton[SYSTEM_SOUND] = m_apOptionButton[GAME_INFO] = (gui.CButton*)GetComponent("btnOption2")
    m_apOptionButton[GAME_ETC] = (gui.CButton*)GetComponent("btnOption3")
    m_apOptionButton[GAME_CHATTING] = (gui.CButton*)GetComponent("btnOption4")

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    # Component Signal Connect
    m_slotTabChanged = m_pTabButton.SigSelectChanged().Connect(self, COptionWindowGui.OnTabChanged)
    m_slotCloseButtonClicked = m_pCloseButton.SigClicked().Connect(self, COptionWindowGui.OnCloseButtonClicked)

    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, COptionWindowGui.OnCaptureMouseDown)

    m_slotResetButtonClicked = m_pResetButton.SigClicked().Connect(self, COptionWindowGui.OnResetButtonClicked)
    m_slotOKButtonClicked = m_pOkButton.SigClicked().Connect(self, COptionWindowGui.OnOkButtonClicked)
    m_slotCancelButtonClicked = m_pCancelButton.SigClicked().Connect(self, COptionWindowGui.OnCancelButtonClicked)

    m_slotScrollBarChanged = m_pScrollBar.SigValueChanged().Connect(self, COptionWindowGui.OnScrollBarChanged)
    m_slotScrollBarSliderMoved = m_pScrollBar.SigSliderMoved().Connect(self, COptionWindowGui.OnScrollBarChanged)

    m_slotOptionButtonClicked[0] = m_apOptionButton[0].SigToggled().Connect(self, COptionWindowGui.OnOptionButtonToggled1)
    m_slotOptionButtonClicked[1] = m_apOptionButton[1].SigToggled().Connect(self, COptionWindowGui.OnOptionButtonToggled2)
    m_slotOptionButtonClicked[2] = m_apOptionButton[4].SigToggled().Connect(self, COptionWindowGui.OnOptionButtonToggled3)
    m_slotOptionButtonClicked[3] = m_apOptionButton[5].SigToggled().Connect(self, COptionWindowGui.OnOptionButtonToggled4)

    # Component Value Setting
    m_pTitle.SetText(GetDisplayStringManager().GetString("DST_OPTION_TITLE"))
    m_pTitle.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    m_pResetButton.SetText(GetDisplayStringManager().GetString("DST_OPTION_RESET"))
    m_pOkButton.SetText(GetDisplayStringManager().GetString("DST_OPTION_OK"))
    m_pCancelButton.SetText(GetDisplayStringManager().GetString("DST_OPTION_CANCEL"))
    m_pCancelButton.SetClickSound("System\\SYSTEM_CANCEL_LT.wav")

    m_pTabButton.AddTab(str())
    m_pTabButton.AddTab(str())
    m_pTabButton.AddTab(str())
    m_pTabButton.ChangeTabText(0, str(GetDisplayStringManager().GetString("DST_OPTION_TAB_SYSTEM")))
    m_pTabButton.ChangeTabText(1, str(GetDisplayStringManager().GetString("DST_OPTION_TAB_GAME")))
    m_pTabButton.ChangeTabText(2, str(GetDisplayStringManager().GetString("DST_OPTION_TAB_EXTRA")))

    # OptionTab Setting
    m_apOptionTab[SYSTEM_GRAPHIC] = NTL_NEW COptionGraphic
    m_apOptionTab[SYSTEM_SOUND] = NTL_NEW COptionSound
    m_apOptionTab[GAME_CONTROL] = NTL_NEW COptionControl
    m_apOptionTab[GAME_INFO] = NTL_NEW COptionInfo
    m_apOptionTab[GAME_ETC] = NTL_NEW COptionETC
    m_apOptionTab[GAME_CHATTING] = NTL_NEW COptionChatting
    m_apOptionTab[EXTRA_FILTER] = NTL_NEW COptionFilter

    for i in range(0, OPTION_NUM):
        m_apOptionTab[i].Create(self)
        m_apOptionTab[i].Show(False)

    LinkMsg( g_EventActionMapClientNotify, 0 )
    LinkMsg( g_EventToggleFullScreen, 0 )

    InitDialog()
    Show(False)
    NTL_RETURN(True)

def InitDialog(self) -> None:
    for i in range(0, OPTION_NUM):
        m_apOptionTab[i].OnInit()

    m_pTabButton.SelectTab(SYSTEM)
    m_apOptionButton[GAME_ETC].Show(False)
    m_apOptionButton[GAME_CHATTING].Show(False)
    SwitchOptionTab(SYSTEM_GRAPHIC)
    ButtonTextSystem()


def Destroy(self) -> None:
    NTL_FUNCTION("COptionWindowGui::Destroy")

    UnLinkMsg( g_EventActionMapClientNotify )
    UnLinkMsg( g_EventToggleFullScreen )

    for i in range(0, OPTION_NUM):
        m_apOptionTab[i].Destroy()
        NTL_DELETE(m_apOptionTab[i])

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()
    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    if bOpen:
        InitDialog()
    else:
        for i in range(0, OPTION_NUM):
            m_apOptionTab[i].OnCancel()

        GetDialogManager().CloseDialog( DIALOG_OPTIONWND )

    return True

def SwitchOptionTab(self, eID) -> "RwInt32":
    if eID >= OPTION_NUM or eID < 0:
        return False

    if eID != m_ePresentOption:
        if m_ePresentOption > OPTION_NONE:
            m_apOptionButton[m_ePresentOption].Enable(True)
            if m_apOptionButton[m_ePresentOption].IsDown():
                m_apOptionButton[m_ePresentOption].SetDown(False)
            m_apOptionTab[m_ePresentOption].Show(False)
            m_apOptionTab[m_ePresentOption].OnCancel()
        m_apOptionButton[eID].Enable(False)
        m_apOptionTab[eID].Show(True)
        m_apOptionTab[eID].OnInit()
        m_eLastTab = m_ePresentOption = eID
    return True

def SelectOptionTab(self, eID) -> None:
    if eID != m_ePresentOption:
        if m_ePresentOption != OPTION_NONE:
            if m_ePresentOption <= SYSTEM_SOUND and eID >= GAME_CONTROL:
                m_pTabButton.SelectTab( GAME , True )
                SwitchOptionTab( eID )
            elif m_ePresentOption >= GAME_CONTROL and eID <= SYSTEM_SOUND:
                m_pTabButton.SelectTab( SYSTEM, True )
                SwitchOptionTab( eID )
            elif m_ePresentOption < EXTRA_FILTER and eID >= EXTRA_FILTER:  # Added the selection to the Extra tab (testing)
                m_pTabButton.SelectTab(EXTRA, True)
                SwitchOptionTab(eID)
            else:
                SwitchOptionTab( eID )

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("COptionWindowGui::HandleEnvets")

    if msg.Id == g_EventActionMapClientNotify:
        m_apOptionTab[GAME_CONTROL].OnHandleEvents(msg)
    elif msg.Id == g_EventToggleFullScreen:
        m_apOptionTab[SYSTEM_GRAPHIC].OnHandleEvents(msg)

    NTL_RETURNVOID()

def OnTabChanged(self, nIndex, nOldIndex) -> None:
    match nIndex:
        case SYSTEM:
            ButtonTextSystem()
            SwitchOptionTab(SYSTEM_GRAPHIC)
            m_apOptionButton[SYSTEM_GRAPHIC].Show( True )
            m_apOptionButton[SYSTEM_SOUND].Show( True )
            m_apOptionButton[GAME_ETC].Show(False)
            m_apOptionButton[GAME_CHATTING].Show(False)
        break
        case GAME:
            ButtonTextGame()
            SwitchOptionTab(GAME_CONTROL)
            m_apOptionButton[GAME_CONTROL].Show(True)
            m_apOptionButton[GAME_INFO].Show(True)
            m_apOptionButton[GAME_ETC].Show(True)
            m_apOptionButton[GAME_CHATTING].Show(True)
        break
        case EXTRA:  # New "Extra" option with a "Filter" tab
            ButtonTextExtra()
            SwitchOptionTab(EXTRA_FILTER)
            m_apOptionButton[EXTRA_FILTER].Show(True)

            m_apOptionButton[SYSTEM_SOUND].Show(False)

            m_apOptionButton[GAME_INFO].Show(False)
            m_apOptionButton[GAME_ETC].Show(False)
            m_apOptionButton[GAME_CHATTING].Show(False)

    #m_eLastType = static_cast<eOPTION_TYPE>(nIndex);

def ButtonTextSystem(self) -> None:
    m_apOptionButton[SYSTEM_GRAPHIC].SetText(GetDisplayStringManager().GetString("DST_OPTION_TAB_SYSTEM_GRAPHIC"))
    m_apOptionButton[SYSTEM_GRAPHIC].SetToolTip(GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_TAB_GRAPHIC"))
    # m_apOptionButton[SYSTEM_EFFECT]->SetText(GetDisplayStringManager()->GetString(DST_OPTION_TAB_SYSTEM_EFFECT));
    # m_apOptionButton[SYSTEM_EFFECT]->SetToolTip(GetDisplayStringManager()->GetString(DST_OPTION_TOOLTIP_TAB_EFFECT));
    m_apOptionButton[SYSTEM_SOUND].SetText(GetDisplayStringManager().GetString("DST_OPTION_TAB_SYSTEM_SOUND"))
    m_apOptionButton[SYSTEM_SOUND].SetToolTip(GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_TAB_SOUND"))

def ButtonTextGame(self) -> None:
    m_apOptionButton[GAME_CONTROL].SetText(GetDisplayStringManager().GetString("DST_OPTION_TAB_GAME_CONTROL"))
    m_apOptionButton[GAME_CONTROL].SetToolTip(GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_TAB_CONTROL"))
    m_apOptionButton[GAME_INFO].SetText(GetDisplayStringManager().GetString("DST_OPTION_TAB_GAME_INFO"))
    m_apOptionButton[GAME_INFO].SetToolTip(GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_TAB_INFO"))
    m_apOptionButton[GAME_ETC].SetText(GetDisplayStringManager().GetString("DST_OPTION_TAB_GAME_ETC"))
    m_apOptionButton[GAME_ETC].SetToolTip(GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_TAB_ETC"))
    m_apOptionButton[GAME_CHATTING].SetText(GetDisplayStringManager().GetString("DST_OPTION_TAB_GAME_CHATTING"))
    m_apOptionButton[GAME_CHATTING].SetToolTip(GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_TAB_CHATTING"))
def ButtonTextExtra(self) -> None:
    m_apOptionButton[EXTRA_FILTER].SetText(GetDisplayStringManager().GetString("DST_OPTION_TAB_EXTRA_FILTER"))
    m_apOptionButton[EXTRA_FILTER].SetToolTip(GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_TAB_EXTRA_FILTER"))


def SetComponentPos(self, iPos, pComponent) -> None:
    DBO_ASSERT(pComponent, "COptionWindowGui::SetComponentPos Param(pComponent) is NULL")
    if iPos >= 0:
        pComponent.SetParent(m_apVirtualComponent[iPos], True)
    else:
        pComponent.SetParent(m_pHideComponent, True)

def OnOptionButtonToggled1(self, pComponent, bToggled) -> "VOID":
    SwitchOptionTab((COptionWindowGui.eOPTION_CATEGORY)(m_pTabButton.GetSelectedButtonIndex() * 2))

def OnOptionButtonToggled2(self, pComponent, bToggled) -> "VOID":
    SwitchOptionTab((COptionWindowGui.eOPTION_CATEGORY)(m_pTabButton.GetSelectedButtonIndex() * 2 + 1))

def OnOptionButtonToggled3(self, pComponent, bToggled) -> "VOID":
    SwitchOptionTab((COptionWindowGui.eOPTION_CATEGORY)(m_pTabButton.GetSelectedButtonIndex() * 2 + 2))

def OnOptionButtonToggled4(self, pComponent, bToggled) -> "VOID":
    SwitchOptionTab((COptionWindowGui.eOPTION_CATEGORY)(m_pTabButton.GetSelectedButtonIndex() * 2 + 3))

def OptionReset(self) -> None:
    #for (int i = 0; i < OPTION_NUM; ++i)
    #{
    #	m_apOptionTab[i]->OnReset();
    #}

    if m_ePresentOption == OPTION_NONE:
        return

    m_apOptionTab[m_ePresentOption].OnReset()

def OptionOk(self) -> None:
    # for (int i = 0; i < OPTION_NUM; ++i)
    # {
    # m_apOptionTab[i]->OnOk();
    # }

    if m_ePresentOption == OPTION_NONE:
        return

    m_apOptionTab[m_ePresentOption].OnOk()

    Logic_SaveGameOption()
    Logic_SaveSystemOption()
    Logic_SaveExtraOption()  # New EXTRA tab for filter

def OptionCancel(self) -> None:
    GetDialogManager().CloseDialog(DIALOG_OPTIONWND)

def OnResetButtonClicked(self, pComponent) -> None:
    OptionReset()

def OnOkButtonClicked(self, pComponent) -> None:
    OptionOk()

def OnCancelButtonClicked(self, pComponent) -> None:
    OptionCancel()

def OnScrollBarChanged(self, iParam) -> None:
    m_apOptionTab[m_ePresentOption].Update()

def OnCloseButtonClicked(self, pComponent) -> None:
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_OPTION_WND_CLOSE_BTN ):
        return

    for i in range(0, OPTION_NUM):
        m_apOptionTab[i].OnCancel()

    GetDialogManager().CloseDialog(DIALOG_OPTIONWND)

def OnCaptureMouseDown(self, key) -> None:
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_OPTIONWND, key.m_fX, key.m_fY)



#//////////////////////////////////////////////////////////////////////////////
# Class : COptionSound
#//////////////////////////////////////////////////////////////////////////////
def __init__(self, NULL):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pOptionWindow) -> "RwBool":
    NTL_FUNCTION("COptionSound::Create")
    COptionBase.Create(pOptionWindow)

    m_iNumVisible = dOPTION_VIRTUAL_NUM_CONTROL

    # Component
    m_pSoundMain = (gui.CScrollBar*)GetComponent("scbSoundMain")
    SetComponentGroup(0, GetDisplayStringManager().GetString("DST_OPTION_SOUND_MAIN"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_MAINVOLUME"), GetComponent("stbMiddle1"), m_pSoundMain, None)

    m_pSoundBGM = (gui.CScrollBar*)GetComponent("scbSoundBGM")
    SetComponentGroup(1, GetDisplayStringManager().GetString("DST_OPTION_SOUND_BGM"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_BGMVOLUME"), GetComponent("stbMiddle2"), m_pSoundBGM, None)

    m_pSoundSE = (gui.CScrollBar*)GetComponent("scbSoundSE")
    SetComponentGroup(2, GetDisplayStringManager().GetString("DST_OPTION_SOUND_SE"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_EFFECTVOLUME"), GetComponent("stbMiddle3"), m_pSoundSE, None)

    m_pSoundENV = (gui.CScrollBar*)GetComponent("scbSoundENV")
    SetComponentGroup(3, GetDisplayStringManager().GetString("DST_OPTION_SOUND_ENV"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_ENVVOLUME"), GetComponent("stbMiddle4"), m_pSoundENV, None )

    m_slotMainSliderMoved = m_pSoundMain.SigSliderMoved().Connect(self, COptionSound.OnMainVolumeChanged)
    m_slotMainValueChanged = m_pSoundMain.SigValueChanged().Connect(self, COptionSound.OnMainVolumeChanged)

    m_slotBGMSliderMoved = m_pSoundBGM.SigSliderMoved().Connect(self, COptionSound.OnBGMVolumeChanged)
    m_slotBGMValueChanged = m_pSoundBGM.SigValueChanged().Connect(self, COptionSound.OnBGMVolumeChanged)

    m_slotSESliderMoved = m_pSoundSE.SigSliderMoved().Connect(self, COptionSound.OnSEVolumeChanged)
    m_slotSEValueChanged = m_pSoundSE.SigValueChanged().Connect(self, COptionSound.OnSEVolumeChanged)

    m_slotENVSliderMoved = m_pSoundENV.SigSliderMoved().Connect(self, COptionSound.OnENVVolumeChanged)
    m_slotENVValueChanged = m_pSoundENV.SigValueChanged().Connect(self, COptionSound.OnENVVolumeChanged)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("COptionSound::Destroy")
    NTL_RETURNVOID()

def OnInit(self) -> None:
    SetComponentVolume()

def OnReset(self) -> None:
    SetComponentVolume(True)

def OnOk(self) -> None:
    SetMainVolume(m_pSoundMain.GetValue())
    SetBGMVolume(m_pSoundBGM.GetValue())
    SetSEVolume(m_pSoundSE.GetValue())
    SetENVVolume(m_pSoundENV.GetValue())

def OnCancel(self) -> None:
    SetMainVolume(m_iVolumeMain)
    SetBGMVolume(m_iVolumeBGM)
    SetSEVolume(m_iVolumeSE)
    SetENVVolume(m_iVolumeENV)

def SetComponentVolume(self, bDefault=FASLE */) -> None:
    fMin = 0.0, fMax = 1.0

    fMin *= 100.0
    fMax *= 100.0

    m_pSoundMain.SetRange(fMin, fMax)
    m_pSoundBGM.SetRange(fMin, fMax)
    m_pSoundSE.SetRange(fMin, fMax)
    m_pSoundENV.SetRange(fMin, fMax)

    if bDefault:
        m_iVolumeMain = (GetNtlStorageMTContainer().GetDefaultFloat( dSTORAGE_SOUND_MAIN_VOLUME ) * 100.0)
        m_iVolumeBGM = (GetNtlStorageMTContainer().GetDefaultFloat( dSTORAGE_SOUND_BACK_VOLUME ) * 200.0)
        m_iVolumeSE = (GetNtlStorageMTContainer().GetDefaultFloat( dSTORAGE_SOUND_EFFECT_VOLUME ) * 100.0)
        m_iVolumeENV = (GetNtlStorageMTContainer().GetDefaultFloat( dSTORAGE_SOUND_ENV_VOLUME ) * 100.0)
    else:
        m_iVolumeMain = GetMainVolume()
        m_iVolumeBGM = GetBGMVolume()
        m_iVolumeSE = GetSEVolume()
        m_iVolumeENV = GetENVVolume()

    m_pSoundMain.SetValue(m_iVolumeMain)
    m_pSoundBGM.SetValue(m_iVolumeBGM)
    m_pSoundSE.SetValue(m_iVolumeSE)
    m_pSoundENV.SetValue(m_iVolumeENV)

def OnMainVolumeChanged(self, iParam) -> None:
    GetSoundManager().SetMasterVolume(iParam * 0.01)
    GetMoviePlayer().SetVolume(iParam * 0.01)

def OnBGMVolumeChanged(self, iParam) -> None:
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_BGM, iParam * 0.005)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_FLASH_MUSIC, iParam * 0.005)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_WEATHER_MUSIC, iParam * 0.005)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AMBIENT_MUSIC, iParam * 0.005)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_JINGLE_MUSIC, iParam * 0.005)

def OnSEVolumeChanged(self, iParam) -> None:
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AVATAR_VOICE_SOUND, iParam * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AVATAR_EFFECT_SOUND, iParam * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_VOICE_SOUND, iParam * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_EFFECT_SOUND, iParam * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_UI_SOUND, iParam * 0.01)

def OnENVVolumeChanged(self, iParam) -> None:
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_OBJECT_MUSIC, iParam * 0.01)

def SetMainVolume(self, iVolume) -> None:
    #OnMainVolumeChanged(iVolume);
    m_iVolumeMain = iVolume
    GetSoundManager().SetMasterVolume(m_iVolumeMain * 0.01)
    GetNtlStorageManager().SetData( dSTORAGE_SOUND_MAIN_VOLUME, m_iVolumeMain * 0.01 )
    GetMoviePlayer().SetVolume(m_iVolumeMain * 0.01)

def GetMainVolume(self) -> "RwInt32":
    return (GetNtlStorageManager().GetFloatData( dSTORAGE_SOUND_MAIN_VOLUME ) * 100.0)

def SetBGMVolume(self, iVolume) -> None:
    #OnBGMVolumeChanged(iVolume);
    m_iVolumeBGM = iVolume
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_BGM, m_iVolumeBGM * 0.005)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_FLASH_MUSIC, m_iVolumeBGM * 0.005)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_WEATHER_MUSIC, m_iVolumeBGM * 0.005)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AMBIENT_MUSIC, m_iVolumeBGM * 0.005)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_JINGLE_MUSIC, m_iVolumeBGM * 0.005)
    GetNtlStorageManager().SetData( dSTORAGE_SOUND_BACK_VOLUME, m_iVolumeBGM * 0.005 )

def GetBGMVolume(self) -> "RwInt32":
    return (GetNtlStorageManager().GetFloatData( dSTORAGE_SOUND_BACK_VOLUME ) * 200.0 )

def SetSEVolume(self, iVolume) -> None:
    m_iVolumeSE = iVolume
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AVATAR_VOICE_SOUND, m_iVolumeSE * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AVATAR_EFFECT_SOUND, m_iVolumeSE * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_VOICE_SOUND, m_iVolumeSE * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_EFFECT_SOUND, m_iVolumeSE * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_UI_SOUND, m_iVolumeSE * 0.01)
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_JINGLE_MUSIC, m_iVolumeSE * 0.01)
    GetNtlStorageManager().SetData( dSTORAGE_SOUND_EFFECT_VOLUME, iVolume * 0.01)

def GetSEVolume(self) -> "RwInt32":
    return (GetNtlStorageManager().GetFloatData( dSTORAGE_SOUND_EFFECT_VOLUME ) * 100.0 )

def SetENVVolume(self, iVolume) -> None:
    m_iVolumeENV = iVolume
    GetSoundManager().SetGroupVolume(CHANNEL_GROUP_OBJECT_MUSIC, m_iVolumeENV * 0.01)
    GetNtlStorageManager().SetData( dSTORAGE_SOUND_ENV_VOLUME, iVolume * 0.01)

def GetENVVolume(self) -> "RwInt32":
    return (GetNtlStorageManager().GetFloatData( dSTORAGE_SOUND_ENV_VOLUME ) * 100.0 )

def OnHandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this

#//////////////////////////////////////////////////////////////////////////////
# Class : COptionInfo
#//////////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_pScouterOn(None), m_pScouterOff(None), m_pItemDropOn(None), m_pItemDropOff(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pOptionWindow) -> "RwBool":
    NTL_FUNCTION("COptionInfo::Create")
    COptionBase.Create(pOptionWindow)

    #// Component
    #m_pGuildOn	= (gui::CButton*)GetComponent("btnInfoGuildOn");
    #m_pGuildOff	= (gui::CButton*)GetComponent("btnInfoGuildOff");
    #SetComponentGroup(0, GetDisplayStringManager()->GetString(DST_OPTION_INFO_GUILDEMBLEM),
    #	GetDisplayStringManager()->GetString(DST_OPTION_TOOLTIP_GUILD_EMBLEM),
    #	GetComponent("stbMiddle1"), m_pGuildOn, m_pGuildOff, NULL);
    #SetComponentOnOff(&m_onoffGuild, m_pGuildOn, m_pGuildOff);

    #m_pDojoOn	= (gui::CButton*)GetComponent("btnInfoDojoOn");
    #m_pDojoOff	= (gui::CButton*)GetComponent("btnInfoDojoOff");
    #SetComponentGroup(1, GetDisplayStringManager()->GetString(DST_OPTION_INFO_DOJOMARK),
    #	GetDisplayStringManager()->GetString(DST_OPTION_TOOLTIP_DOJO_MARK),
    #	GetComponent("stbMiddle2"), m_pDojoOn, m_pDojoOff, NULL);
    #SetComponentOnOff(&m_onoffDojo, m_pDojoOn, m_pDojoOff);

    m_pScouterOn = (gui.CButton*)GetComponent("btnInfoScouterOn")
    m_pScouterOff= (gui.CButton*)GetComponent("btnInfoScouterOff")
    SetComponentGroup(0, GetDisplayStringManager().GetString("DST_OPTION_INFO_SCOUTERMODEL"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_SCOUTER"), GetComponent("stbMiddle3"), m_pScouterOn, m_pScouterOff, None)
    SetComponentOnOff(m_onoffScouter, m_pScouterOn, m_pScouterOff)

    m_pItemDropOn = (gui.CButton*)GetComponent("btnInfoDropItemOwnershipOn")
    m_pItemDropOff = (gui.CButton*)GetComponent("btnInfoDropItemOwnershipOff")
    SetComponentGroup(1, GetDisplayStringManager().GetString("DST_OPTION_INFO_TOOLTIP_DROPITEM_OWNERSHIP"), GetDisplayStringManager().GetString("DST_OPTION_INFO_TOOLTIP_DROPITEM_OWNERSHIP"), GetComponent("stbMiddle4"), m_pItemDropOn, m_pItemDropOff, None)
    SetComponentOnOff(m_onoffItemDrop, m_pItemDropOn, m_pItemDropOff)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("COptionInfo::Destroy")
    NTL_RETURNVOID()

def OnInit(self) -> None:
    # SetOnOff(&m_onoffGuild, GetGuildEmblemOnOff());
    # SetOnOff(&m_onoffDojo, GetDojoMarkOnOff());
    SetOnOff(m_onoffScouter, GetScouterModelOnOff())
    SetOnOff(m_onoffItemDrop, GetItemDropOnOff())

def OnReset(self) -> None:
    # SetOnOff(&m_onoffGuild, GAMEOPT_DEFAULT_INFO_GUILDEMBLEM);
    # SetOnOff(&m_onoffDojo, GAMEOPT_DEFAULT_INFO_DOJOMARK);
    SetOnOff(m_onoffScouter, GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_GAMEINFO_SCOUTER_VISIBLE ))
    SetOnOff(m_onoffItemDrop, GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_GAMEINFO_ITEM_DROP))

def OnOk(self) -> None:
    #SetGuildEmblemOnOff(m_onoffGuild.bValue);
    #SetDojoMarkOnOff(m_onoffDojo.bValue);
    SetScouterModelOnOff(m_onoffScouter.bValue)
    SetItemDropOnOff(m_onoffItemDrop.bValue)

def OnCancel(self) -> None:
    pass  # TODO(snake): port the rest of this

def SetGuildEmblemOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_GAMEINFO_GUILD_EMBLEM, B2b(bOnOff) )

def GetGuildEmblemOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_GAMEINFO_GUILD_EMBLEM )

def SetDojoMarkOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_GAMEINFO_DOJO_MARK, B2b(bOnOff) )

def GetDojoMarkOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_GAMEINFO_DOJO_MARK )

def SetScouterModelOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_GAMEINFO_SCOUTER_VISIBLE, B2b(bOnOff) )
    CNtlPLGlobal.m_bRenderScouter = bOnOff

def GetScouterModelOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_GAMEINFO_SCOUTER_VISIBLE )

def SetItemDropOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData(dSTORAGE_GAMEINFO_ITEM_DROP, B2b(bOnOff))
    CNtlPLGlobal.m_bItemDropDisplay = bOnOff

def GetItemDropOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData(dSTORAGE_GAMEINFO_ITEM_DROP)

def OnHandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this



#//////////////////////////////////////////////////////////////////////////////
# Class : COptionETC
#//////////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_pQuestOn(None), m_pQuestOff(None), m_pTradeOn(None), m_pTradeOff(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pOptionWindow) -> "RwBool":
    NTL_FUNCTION("COptionETC::Create")
    COptionBase.Create(pOptionWindow)

    # Component
    # m_pFriendOn	= (gui::CButton*)GetComponent("btnETCFriendOn");
    # m_pFriendOff= (gui::CButton*)GetComponent("btnETCFriendOff");
    # SetComponentGroup(0, GetDisplayStringManager()->GetString(DST_OPTION_ETC_FRIENDCONNECT), GetDisplayStringManager()->GetString(DST_OPTION_TOOLTIP_FRIEND_CONNECT), GetComponent("stbMiddle1"), m_pFriendOn, m_pFriendOff, NULL);
    # SetComponentOnOff(&m_onoffFriend, m_pFriendOn, m_pFriendOff);
    #
    # m_pGuildOn	= (gui::CButton*)GetComponent("btnETCGuildOn");
    # m_pGuildOff	= (gui::CButton*)GetComponent("btnETCGuildOff");
    # SetComponentGroup(1, GetDisplayStringManager()->GetString(DST_OPTION_ETC_GUILDCONNECT), GetDisplayStringManager()->GetString(DST_OPTION_TOOLTIP_MEMBER_CONNECT), GetComponent("stbMiddle2"), m_pGuildOn, m_pGuildOff, NULL);
    # SetComponentOnOff(&m_onoffGuild, m_pGuildOn, m_pGuildOff);
    #
    # m_pQuestOn	= (gui::CButton*)GetComponent("btnETCQuestOn");
    # m_pQuestOff	= (gui::CButton*)GetComponent("btnETCQuestOff");
    # SetComponentGroup(2, GetDisplayStringManager()->GetString(DST_OPTION_ETC_QUESTEFFECT), GetDisplayStringManager()->GetString(DST_OPTION_TOOLTIP_QUEST_TEXT), GetComponent("stbMiddle3"), m_pQuestOn, m_pQuestOff, NULL);
    # SetComponentOnOff(&m_onoffQuest, m_pQuestOn, m_pQuestOff);
    #
    # m_pTradeOn	= (gui::CButton*)GetComponent("btnETCTradeOn");
    # m_pTradeOff	= (gui::CButton*)GetComponent("btnETCTradeOff");
    # SetComponentGroup(3, GetDisplayStringManager()->GetString(DST_OPTION_ETC_USERTRADE), GetDisplayStringManager()->GetString(DST_OPTION_TOOLTIP_TRADE), GetComponent("stbMiddle4"), m_pTradeOn, m_pTradeOff, NULL);
    # SetComponentOnOff(&m_onoffTrade, m_pTradeOn, m_pTradeOff);

    m_pWindowMoveOn = (gui.CButton*)GetComponent("btnETCWindowMoveOn")
    m_pWindowMoveOff = (gui.CButton*)GetComponent("btnETCWindowMoveOff")
    SetComponentGroup(0, GetDisplayStringManager().GetString("DST_OPTION_ETC_WINDOWMOVE"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_WINDOW_MOVEABLE"), GetComponent("stbMiddle1"), m_pWindowMoveOn, m_pWindowMoveOff, None)
    SetComponentOnOff(m_onoffWindowMove, m_pWindowMoveOn, m_pWindowMoveOff)

    m_pWindowMoveDefault = (gui.CButton*)GetComponent("btnETCWindowMoveDefault")
    SetComponentGroup(1, L"", L"", GetComponent("stbMiddle7"), m_pWindowMoveDefault, None )
    m_pWindowMoveDefault.SetText( GetDisplayStringManager().GetString( "DST_OPTION_ETC_WINDOWMOVE_DEFAULT" ) )
    m_pWindowMoveDefault.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_TOOLTIP_WINDOW_DEFAULT" ))

    m_pScbMouseDash = (gui.CScrollBar*)GetComponent("scbMouseDash")
    SetComponentGroup(2, GetDisplayStringManager().GetString("DST_OPTION_ETC_MOUSEDASH"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_MOUSE_DASH"), GetComponent("stbMiddle3"), m_pScbMouseDash, None )
    m_pScbMouseDash.SetRange( 0, 100 )

    m_pScbMouseFOV = (gui.CScrollBar*)GetComponent("scbFOV")
    SetComponentGroup(3, GetDisplayStringManager().GetString("DST_OPTION_ETC_FOV"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_FOV"), GetComponent("stbMiddle4"), m_pScbMouseFOV, None)
    m_pScbMouseFOV.SetRange(0, NTL_CAMERA_FOV_MAX_BONUS)

    m_pScbMouseViewPoint = (gui.CScrollBar*)GetComponent("scbViewPoint")
    SetComponentGroup(4, GetDisplayStringManager().GetString("DST_OPTION_ETC_VIEW_POINT"), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_VIEW_POINT"), GetComponent("stbMiddle5"), m_pScbMouseViewPoint, None)
    m_pScbMouseViewPoint.SetRange(0, 20)

    m_pExQuickSlot1On = (gui.CButton*)GetComponent("btnETCExQuickSlot1On")
    m_pExQuickSlot1Off = (gui.CButton*)GetComponent("btnETCExQuickSlot1Off")
    SetComponentGroup(5, GetDisplayStringManager().GetString( "DST_OPTION_ETC_EX_QUICKSLOT1" ), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_EX_QUICKSLOT1" ), GetComponent("stbMiddle6"), m_pExQuickSlot1On, m_pExQuickSlot1Off, None )
    SetComponentOnOff(m_onoffExQuickslot1, m_pExQuickSlot1On, m_pExQuickSlot1Off )

    m_pExQuickSlot2On = (gui.CButton*)GetComponent("btnETCExQuickSlot2On")
    m_pExQuickSlot2Off = (gui.CButton*)GetComponent("btnETCExQuickSlot2Off")
    SetComponentGroup(6, GetDisplayStringManager().GetString( "DST_OPTION_ETC_EX_QUICKSLOT2" ), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_EX_QUICKSLOT2" ), GetComponent("stbMiddle7"), m_pExQuickSlot2On, m_pExQuickSlot2Off, None )
    SetComponentOnOff(m_onoffExQuickslot2, m_pExQuickSlot2On, m_pExQuickSlot2Off )

    m_pExQuickSlotLockOn = (gui.CButton*)GetComponent("btnETCExQuickSlotLockOn")
    m_pExQuickSlotLockOff = (gui.CButton*)GetComponent("btnETCExQuickSlotLockOff")
    SetComponentGroup(7, GetDisplayStringManager().GetString( "DST_OPTION_ETC_EX_QUICKSLOT_LOCK" ), GetDisplayStringManager().GetString("DST_OPTION_TOOLTIP_QUICKSLOT_LOCK" ), GetComponent("stbMiddle8"), m_pExQuickSlotLockOn, m_pExQuickSlotLockOff, None )
    SetComponentOnOff(m_onoffExQuickslotLock, m_pExQuickSlotLockOn, m_pExQuickSlotLockOff )

    m_slotClickedWindowMoveDefault = m_pWindowMoveDefault.SigClicked().Connect( self, COptionETC.OnClickedBtnWindowMoveDefault )
    m_slotDashSliderMoved = m_pScbMouseDash.SigSliderMoved().Connect( self, COptionETC.OnMouseDashChanged )
    m_slotDashValueChanged = m_pScbMouseDash.SigValueChanged().Connect( self, COptionETC.OnMouseDashChanged )

    m_slotExQuickSlot1OffToggled = m_pExQuickSlot1Off.SigToggled().Connect( self, COptionETC.OnToggledBtnExQuickSlot1 )
    m_slotExQuickSlot2OnToggled = m_pExQuickSlot2On.SigToggled().Connect( self, COptionETC.OnToggledBtnExQuickSlot2 )

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("COptionETC::Destroy")
    NTL_RETURNVOID()

def OnInit(self) -> None:
    SetOnOff(m_onoffWindowMove, GetWindowMoveOnOff() )
    m_pWindowMoveDefault.ClickEnable( GetWindowMoveOnOff() )
    m_pScbMouseDash.SetValue(GetMouseDash())
    m_pScbMouseFOV.SetValue(GetMouseFOV())
    m_pScbMouseViewPoint.SetValue(GetMouseViewPoint())
    SetOnOff(m_onoffExQuickslot1, GetExQuickSlot1OnOff())
    SetOnOff(m_onoffExQuickslot2, GetExQuickSlot2OnOff())
    SetOnOff(m_onoffExQuickslotLock, GetQuickSlotLockOnOff())

def OnReset(self) -> None:
    SetOnOff(m_onoffWindowMove, GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_ETC_MOVEABLEWINDOW ) )
    m_pScbMouseDash.SetValue(GetNtlStorageMTContainer().GetDefaultFloat(dSTORAGE_ETC_MOUSE_DASH))
    m_pScbMouseFOV.SetValue(GetNtlStorageMTContainer().GetDefaultFloat(dSTORAGE_ETC_MOUSE_FOV))
    m_pScbMouseViewPoint.SetValue(GetNtlStorageMTContainer().GetDefaultFloat(dSTORAGE_ETC_MOUSE_VIEW_POINT))
    SetOnOff(m_onoffExQuickslot1, GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_ETC_EX_QUICKSLOT1 ) )
    SetOnOff(m_onoffExQuickslot2, GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_ETC_EX_QUICKSLOT2 ) )
    SetOnOff(m_onoffExQuickslotLock, GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_ETC_QUICKSLOT_LOCK ))

def OnOk(self) -> None:
    SetWindowMoveOnOff(m_onoffWindowMove.bValue)
    SetMouseDash( m_pScbMouseDash.GetValue() )
    SetMouseFOV(m_pScbMouseFOV.GetValue())
    SetMouseViewPoint(m_pScbMouseViewPoint.GetValue())
    SetExQuickSlot1OnOff( m_onoffExQuickslot1.bValue )
    SetExQuickSlot2OnOff( m_onoffExQuickslot2.bValue )
    SetQuickSlotLockOnOff( m_onoffExQuickslotLock.bValue )

    CNtlSLEventGenerator.QuickSlotGuiMode( m_onoffExQuickslot1.bValue, m_onoffExQuickslot2.bValue )
    CNtlSLEventGenerator.QuickSlotLockMode( m_onoffExQuickslotLock.bValue )

def OnCancel(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnMouseDashChanged(self, iParam) -> None:
    pass  # TODO(snake): port the rest of this


def SetFriendConnectOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_ETC_FRIEND_NOTIFY, B2b(bOnOff) )

def GetFriendConnectOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_ETC_FRIEND_NOTIFY )

def SetGuildMemberConnectOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_ETC_GUILD_MEMBER_NOTIFY, B2b(bOnOff) )

def GetGuildMemberConnectOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_ETC_GUILD_MEMBER_NOTIFY )

def SetQuestTextEffectOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_ETC_QUESTTEXT_EFFECT, B2b(bOnOff) )

def GetQuestTextEffectOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_ETC_QUESTTEXT_EFFECT )

def SetUserTradeOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_ETC_USER_TRADE, B2b(bOnOff) )

def GetUserTradeOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_ETC_USER_TRADE )

def SetWindowMoveOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_ETC_MOVEABLEWINDOW, B2b(bOnOff) )
    m_pWindowMoveDefault.ClickEnable( bOnOff )

    if bOnOff:
        CNtlSLEventGenerator.DialogEvent(TRM_DIALOG_DIALOG_MOVABLE)
    else:
        CNtlSLEventGenerator.DialogEvent(TRM_DIALOG_DIALOG_DISMOVABLE)

def GetWindowMoveOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_ETC_MOVEABLEWINDOW )

def OnHandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this

def OnClickedBtnWindowMoveDefault(self, pComponent) -> None:
    CNtlSLEventGenerator.DialogEvent(TRM_DIALOG_DIALOG_MOVABLE_DEFAULT_POSITION)

def OnToggledBtnExQuickSlot1(self, pComponent, bToggled) -> None:
    if bToggled:
        SetOnOff( m_onoffExQuickslot2, False )

def OnToggledBtnExQuickSlot2(self, pComponent, bToggled) -> None:
    if bToggled:
        SetOnOff( m_onoffExQuickslot1, True )

def SetMouseDash(self, iDashInterval) -> None:
    m_iMouseDash = iDashInterval
    API_SetDoubleClickInterval( m_iMouseDash * 0.01 )
    GetNtlStorageManager().SetData( dSTORAGE_ETC_MOUSE_DASH, m_iMouseDash * 0.01 )

def GetMouseDash(self) -> "RwInt32":
    return (100.0 * GetNtlStorageManager().GetFloatData( dSTORAGE_ETC_MOUSE_DASH ) )

def SetMouseFOV(self, fValue) -> None:
    fFov = NTL_CAMERA_DEFAULT_FOV + fValue

    GetNtlGameCameraManager().SetFov(fFov)

    GetNtlStorageManager().SetData(dSTORAGE_ETC_MOUSE_FOV, fValue)

def GetMouseFOV(self) -> "float":
    return GetNtlStorageManager().GetFloatData(dSTORAGE_ETC_MOUSE_FOV)

def SetMouseViewPoint(self, fValue) -> None:
    GetNtlGameCameraManager().SetHeightRatioBonus(fValue)

    GetNtlStorageManager().SetData(dSTORAGE_ETC_MOUSE_VIEW_POINT, fValue)

def GetMouseViewPoint(self) -> "float":
    return GetNtlStorageManager().GetFloatData(dSTORAGE_ETC_MOUSE_VIEW_POINT)

def SetExQuickSlot1OnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_ETC_EX_QUICKSLOT1, B2b(bOnOff) )
    # CNtlSLEventGenerator::QuickSlotGuiMode( eQUICKSLOT_GUI_MODE_EXPAND_1, bOnOff );

def GetExQuickSlot1OnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_ETC_EX_QUICKSLOT1 )

def SetExQuickSlot2OnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_ETC_EX_QUICKSLOT2, B2b(bOnOff) )

def GetExQuickSlot2OnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_ETC_EX_QUICKSLOT2 )

def SetQuickSlotLockOnOff(self, bOnOff) -> None:
    GetNtlStorageManager().SetData( dSTORAGE_ETC_QUICKSLOT_LOCK, B2b(bOnOff) )

def GetQuickSlotLockOnOff(self) -> "RwBool":
    return GetNtlStorageManager().GetBoolData( dSTORAGE_ETC_QUICKSLOT_LOCK )
