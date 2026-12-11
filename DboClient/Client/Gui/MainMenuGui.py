# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MainMenuGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/MainMenuGui.cpp` (548 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MainMenuGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from DboTLDefine import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLCCBD import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# Dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)



def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pMainMenuGui( NULL ), m_pMainMenuButtonGui( NULL )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CMainMenuGroup::Create")

    m_pMainMenuGui = NTL_NEW CMainMenuGui( "MainMenu" )
    if not m_pMainMenuGui.Create():
        m_pMainMenuGui.Destroy()
        NTL_DELETE( m_pMainMenuGui )
        NTL_RETURN( False )
    CNtlPLGuiManager.GetInstance().AddGui( m_pMainMenuGui )
    GetDialogManager().RegistDialog( DIALOG_MAINMENU, m_pMainMenuGui, CMainMenuGui.SwitchDialog )

    m_pMainMenuButtonGui = NTL_NEW CMainMenuButtonGui( "MainMenuButton" )
    if not m_pMainMenuButtonGui.Create():
        m_pMainMenuButtonGui.Destroy()
        NTL_DELETE( m_pMainMenuButtonGui )
        NTL_RETURN( False )
    CNtlPLGuiManager.GetInstance().AddGui( m_pMainMenuButtonGui )
    GetDialogManager().RegistDialog( DIALOG_MAINMENUBUTTON, m_pMainMenuButtonGui, CMainMenuButtonGui.SwitchDialog )

    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CMainMenuGroup.OnCaptureMouseDown )

    NTL_RETURN( True )


def Destroy(self, arg1) -> "VOID":
    if m_pMainMenuGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMainMenuGui )
        m_pMainMenuGui.Destroy()
        NTL_DELETE( m_pMainMenuGui )

    if m_pMainMenuButtonGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMainMenuButtonGui )
        m_pMainMenuButtonGui.Destroy()
        NTL_DELETE( m_pMainMenuButtonGui )

def OnCaptureMouseDown(self, key) -> "VOID":
    if not m_pMainMenuGui.IsShow():
        return

    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        return

    if m_pMainMenuGui.GetDialog().PosInRect( key.m_fX, key.m_fY ) == gui.CComponent.INRECT or m_pMainMenuButtonGui.GetDialog().PosInRect( key.m_fX, key.m_fY) == gui.CComponent.INRECT:
        return

    GetDialogManager().CloseDialog( DIALOG_MAINMENU )

#//////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CMainMenuGui::Create")

    if not CNtlPLGui.Create("", "gui\\MainBtn.srf", "gui\\MainMenu.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pbtnStatus = (gui.CButton*)GetComponent("btnStatus")
    m_pBtnInven = (gui.CButton*)GetComponent( "btnInven" )
    m_pbtnSkill = (gui.CButton*)GetComponent("btnSkill")
    m_pbtnQuest = (gui.CButton*)GetComponent( "btnQuest" )
    m_pbtnFriendList = (gui.CButton*)GetComponent("btnFriendList")
    m_pbtnCommunity = (gui.CButton*)GetComponent( "btnCommunity" )
    m_pbtnPartySearch = (gui.CButton*)GetComponent("btnPartySearch")
    m_pbtnRankBoard = (gui.CButton*)GetComponent( "btnRankBoard" )
    m_pbtnMascot = (gui.CButton*)GetComponent("btnMascot")
    m_pbtnHelp = (gui.CButton*)GetComponent("btnHelp")
    m_pbtnSystem = (gui.CButton*)GetComponent("btnSystem")
    m_pbtnChannelChange = (gui.CButton*)GetComponent( "btnChannelChange" )
    m_pbtnLogin = (gui.CButton*)GetComponent( "btnLogin" )
    m_pbtnExit = (gui.CButton*)GetComponent( "btnExit" )

    m_slotClickedHelp = m_pbtnHelp.SigClicked().Connect( self, CMainMenuGui.OnClickedHelp )
    m_slotClickedSystem = m_pbtnSystem.SigClicked().Connect( self, CMainMenuGui.OnClickedSystem )
    m_slotClickedInven = m_pBtnInven.SigClicked().Connect( self, CMainMenuGui.OnClickedInven )
    m_slotClickedQuest = m_pbtnQuest.SigClicked().Connect( self, CMainMenuGui.OnClickedQuest )
    m_slotClickedSkill = m_pbtnSkill.SigClicked().Connect( self, CMainMenuGui.OnClickedSkill )
    m_slotClickedStatus = m_pbtnStatus.SigClicked().Connect( self, CMainMenuGui.OnClickedStatus )
    m_slotClickedCommunity = m_pbtnCommunity.SigClicked().Connect( self, CMainMenuGui.OnClickedCommunity )
    m_slotClickedPartySearch = m_pbtnPartySearch.SigClicked().Connect(self, CMainMenuGui.OnClickedPartySearch)
    m_slotClickedRankBoard = m_pbtnRankBoard.SigClicked().Connect( self, CMainMenuGui.OnClickedRankBoard )
    m_slotClickedMascot = m_pbtnMascot.SigClicked().Connect(self, CMainMenuGui.OnClickedMascot)
    m_slotClickedFriendList = m_pbtnFriendList.SigClicked().Connect( self, CMainMenuGui.OnClickedFriendList )
    m_slotClickedChannelChange = m_pbtnChannelChange.SigClicked().Connect( self, CMainMenuGui.OnClickedChannelChange )
    m_slotClickedLogin = m_pbtnLogin.SigClicked().Connect( self, CMainMenuGui.OnClickedLogin )
    m_slotClickedExit = m_pbtnExit.SigClicked().Connect( self, CMainMenuGui.OnClickedExit )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CMainMenuGui.OnCaptureMouseDown )

    m_pbtnStatus.SetText(( GetDisplayStringManager().GetString( "DST_MAINMENU_STATUS" ) ) )
    m_pBtnInven.SetText(( GetDisplayStringManager().GetString( "DST_MAINMENU_INVEN" ) ) )
    m_pbtnSkill.SetText((GetDisplayStringManager().GetString("DST_MAINMENU_SKILL")))
    m_pbtnQuest.SetText(( GetDisplayStringManager().GetString( "DST_MAINMENU_QUEST" ) ) )
    m_pbtnFriendList.SetText((GetDisplayStringManager().GetString("DST_MAINMENU_FRIENDLIST")))
    m_pbtnCommunity.SetText( ( GetDisplayStringManager().GetString( "DST_MAINMENU_COMMUNITY" ) ) )
    m_pbtnPartySearch.SetText((GetDisplayStringManager().GetString("DST_MAINMENU_PARTYMATCHINGLIST")))
    m_pbtnRankBoard.SetText( ( GetDisplayStringManager().GetString( "DST_MAINMENU_RANKBOARD") ) )
    m_pbtnMascot.SetText((GetDisplayStringManager().GetString("DST_MASCOT")))
    m_pbtnHelp.SetText((GetDisplayStringManager().GetString("DST_MAINMENU_HELP")))
    m_pbtnSystem.SetText((GetDisplayStringManager().GetString("DST_MAINMENU_OPTION")))
    m_pbtnChannelChange.SetText( ( GetDisplayStringManager().GetString( "DST_MAINMENU_CHANNEL_CHANGE" ) ) )
    m_pbtnLogin.SetText( ( GetDisplayStringManager().GetString( "DST_MAINMENU_END_SESSION" ) ) )
    m_pbtnExit.SetText( ( GetDisplayStringManager().GetString( "DST_MAINMENU_END_GAME" ) ) )

    m_pThis.Show( False )
    m_pThis.SetPriority( dDIALOGPRIORITY_MAINMENU )

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CMainMenuGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Logic_SendTutorialCondition(ETL_CONDITION_TYPE_MAINMENU_OPEN)

    Show( bOpen )

    return 1

def OnClickedHelp(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_HELPWND):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_HELP_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_HELPWND )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_HELP_OPEN ):
            return

        GetDialogManager().OpenDialog( DIALOG_HELPWND )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnClickedSystem(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_OPTIONWND):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_OPTION_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_OPTIONWND )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_OPTION_OPEN ):
            return

        GetDialogManager().OpenDialog( DIALOG_OPTIONWND )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnClickedQuest(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_QUESTLIST):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_QUEST_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_QUESTLIST )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_QUEST_OPEN ):
            return

        GetDialogManager().OpenDialog( DIALOG_QUESTLIST )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnClickedSkill(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_SKILL):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_SKILL_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_SKILL )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_SKILL_OPEN ):
            return

        GetDialogManager().OpenDialog( DIALOG_SKILL )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

    #if( GetDialogManager()->IsOpenDialog(DIALOG_SKILL_TRAINER) )
    #{
    #	const WCHAR* pwcText = GetDisplayStringManager()->GetString(DST_SKILL_USING_TRINER_DIALOG);
    #	CDboEventGenerator::SayMessage(CHAT_TYPE_SYSTEM, L"", (int)wcslen(pwcText), pwcText);
    #	return;
    #}

def OnClickedStatus(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_STATUS):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_STATUS_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_STATUS )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_STATUS_OPEN ):
            return

        GetDialogManager().OpenDialog( DIALOG_STATUS )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnClickedCommunity(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_COMMUNITY):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_COMMUNITY_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_COMMUNITY )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_COMMUNITY_OPEN ):
            return

        GetDialogManager().OpenDialog( DIALOG_COMMUNITY )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnClickedPartySearch(self, pComponent) -> "VOID":
    return VOID()

def OnClickedRankBoard(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_RANKBOARD):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_RANKBOARD_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_RANKBOARD )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_RANKBOARD_OPEN ):
            return

        GetDialogManager().OpenDialog( DIALOG_RANKBOARD )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnClickedMascot(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_MASCOT):
        if not Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_MAINMENU_MASCOT_CLOSE):
            return
        GetDialogManager().CloseDialog(DIALOG_MASCOT)
    else:
        if not Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_MAINMENU_MASCOT_OPEN):
            return
        GetDialogManager().OpenDialog(DIALOG_MASCOT)

    if Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE):
        GetDialogManager().CloseDialog(DIALOG_MAINMENU, False)

def OnClickedFriendList(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_FRIEND_LIST):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_FRIEND_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_FRIEND_LIST )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_FRIEND_OPEN ):
            return

        GetDialogManager().OpenDialog( DIALOG_FRIEND_LIST )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnClickedChannelChange(self, pComponent) -> "VOID":
    if GetNtlWorldConcept().IsActivePlayGrade(WORLD_CONCEPT_FIRST_GRADE):
        Logic_WarnningWorldConceptActionMessage(WORLD_CONCEPT_FIRST_GRADE)
        return

    GetDialogManager().SwitchDialog(DIALOG_CHANNGEL_CHANGE)
    GetDialogManager().CloseDialog( DIALOG_MAINMENU )

def OnClickedLogin(self, pComponent) -> "VOID":
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_CCBD):
        Logic_WarnningWorldConceptActionMessage(WORLD_CONCEPT_FIRST_GRADE)
        return

    GetAlarmManager().AlarmMessage( "DST_CHAR_SERVER_EXIT" )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnClickedExit(self, pComponent) -> "VOID":
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_CCBD):
        pCCBD = GetNtlSLGlobal().GetSobAvatar().GetCCBD()

        GetAlarmManager().FormattedAlarmMessage("DST_CCBD_LEAVE_CCBD", False, None, pCCBD.GetStage())
        return

    GetAlarmManager().AlarmMessage( "DST_GAME_EXIT" )

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_MAINMENU, key.m_fX, key.m_fY )

def OnClickedInven(self, pComponent) -> "VOID":
    if GetDialogManager().IsBagOpen():
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CAPSULE_KIT_CLOSE ):
            return

        GetDialogManager().SwitchBag(False)
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CAPSULE_KIT_OPEN ):
            return

        bAllClosedCapsuleClosed = GetDialogManager().IsBagOpen()

        # 가방이 한개라도 열려 있다면 전부 닫는다.
        GetDialogManager().SwitchBag(not bAllClosedCapsuleClosed)

    if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
        GetDialogManager().CloseDialog( DIALOG_MAINMENU, False )
#//////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pbtnMain( NULL )


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName ), m_pbtnMain( NULL )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CMainMenuGui::Create")

    if not CNtlPLGui.Create("", "gui\\MainBtn.srf", "gui\\MainMenuButton.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pbtnMain = (gui.CButton*)GetComponent( "btnMain" )
    m_pbtnMain.SetToolTip( GetDisplayStringManager().GetString( "DST_MAINMENU_TOOLTIP" ) )
    m_slotClickedMain = m_pbtnMain.SigClicked().Connect( self, CMainMenuButtonGui.OnClickedMain )
    m_slotPaint = m_pbtnMain.SigPaint().Connect( self, CMainMenuButtonGui.OnPaint )

    m_pThis.Show( True )
    m_pThis.SetPriority( dDIALOGPRIORITY_MAINMENU )

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CMainMenuButtonGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    return 1

def OnPaint(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnClickedMain(self, pComponent) -> "VOID":
    if not GetDialogManager().IsOpenDialog( DIALOG_MAINMENU ):
        GetDialogManager().GetDialog( DIALOG_MAINMENU ).RaiseTop()

    if GetDialogManager().IsOpenDialog( DIALOG_MAINMENU ):
        if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_CLOSE ):
            GetDialogManager().CloseDialog( DIALOG_MAINMENU )
    else:
        if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_OPEN ):
            GetDialogManager().OpenDialog( DIALOG_MAINMENU )
