# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillCustomizeGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SkillCustomizeGui.cpp` (704 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SkillCustomizeGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# table
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobHTBSkill import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobActionSkill import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

# dbo
from DboLogic import *  # noqa: F403 (it is fine)
from DboEventHandler import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from SkillCustomizeItem import *  # noqa: F403 (it is fine)
from SkillCustomizeParser import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    for i in range(0, NUM_OF_CLASS):
        m_pSkillGroup[i] = None

    m_byType = FIRST_CLASS

    m_pScrollBar = None
    m_pTabBtn = None
    m_pBtnClose = None
    m_pTitle = None

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CSkillWindowGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\SkillCustomize.srf", "gui\\SkillCustomize.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pTitle = gui.CStaticBox( GetComponent( "stbTitle" ) )
    m_pScrollBar = gui.CScrollBar( GetComponent( "scbScroll" ) )
    m_pTabBtn = gui.CTabButton( GetComponent( "tabSkill" ) )
    m_pBtnClose = gui.CButton( GetComponent( "btnClose" ) )
    m_pSP = gui.CStaticBox( GetComponent( "stbSP" ) )
    m_pSkillDlg = gui.CDialog( GetComponent( "dlgSkill" ) )

    m_pBtnHelp = (gui.CButton*)GetComponent( "btnHelp" )

    m_slotTabChanged = m_pTabBtn.SigSelectChanged().Connect( self, CSkillCustomizeGui.OnTabChanged )
    m_slotCloseButtonClicked = m_pBtnClose.SigClicked().Connect( self, CSkillCustomizeGui.OnCloseButtonClicked )
    m_slotScrollChanged = m_pScrollBar.SigValueChanged().Connect( self, CSkillCustomizeGui.OnScrollChanged )
    m_slotScrollSliderMoved = m_pScrollBar.SigSliderMoved().Connect( self, CSkillCustomizeGui.OnScrollChanged )
    m_slotHelpButtonClicked = m_pBtnHelp.SigClicked().Connect( self, CSkillCustomizeGui.OnHelpButtonClicked )

    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CSkillCustomizeGui.OnCaptureWheelMove )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CSkillCustomizeGui.OnCaptureMouseDown )

    # Tab Setting
    m_pTitle.SetText( GetDisplayStringManager().GetString( "DST_SKILL_WINDOW_TITLE" ) )

    # 탭 세팅은 나중에....
    m_pTabBtn.AddTab( str( L"Skill1" ) )  # GetDisplayStringManager()->GetString( DST_SKILL_TAB_BATTLE_SKILL ) ) );
    m_pTabBtn.AddTab( str( L"Skill2_1" ) )  # GetDisplayStringManager()->GetString( DST_SKILL_TAB_SUB_SKILL ) ) );
    m_pTabBtn.AddTab( str( L"Skill2_2" ) )  # GetDisplayStringManager()->GetString( DST_SKILL_TAB_ACTION_SKILL ) ) );
    m_pTabBtn.AddTab( str( GetDisplayStringManager().GetString( "DST_SKILL_TAB_ACTION_SKILL" ) ) )

    # Parser
    pTableContainer = API_GetTableContainer()
    CSkillCustomizeParser.SetCommonData( pTableContainer.GetSkillTable(), pTableContainer.GetHTBSetTable(), pTableContainer.GetActionTable(), pTableContainer.GetTextAllTable(), GetNtlGuiManager().GetSurfaceManager() )

    # Item Group 생성
    for i in range(0, NUM_OF_CLASS):
        m_pSkillGroup[i] = NTL_NEW CSkillCustomizeItemGroup( m_pSkillDlg, m_pScrollBar )

    # Initial Setting
    m_pThis.Show( False )

    # serialize
    EnableSerialize( True )

    # Event연결
    LinkMsg( g_EventSobInfoUpdate )
    LinkMsg( g_EventSobCooling )
    LinkMsg( g_EventPickedUpHide )
    LinkMsg( g_EventSobConvertClass, 0, 0x7000 )
    LinkMsg( g_EventTLNotifyLockUnlock )
    LinkMsg( g_EventChangeWorldConceptState )
    LinkMsg( g_EventGameServerChangeOut )
    LinkMsg( g_EventChangeClassAuthorityChangedNfy )
    LinkMsg(g_EventSkillSelectMode)

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    for i in range(0, NUM_OF_CLASS):
        NTL_DELETE( m_pSkillGroup[i] )

    UnLinkMsg( g_EventSobInfoUpdate )
    UnLinkMsg( g_EventSobCooling )
    UnLinkMsg( g_EventPickedUpHide )
    UnLinkMsg( g_EventSobConvertClass )
    UnLinkMsg( g_EventTLNotifyLockUnlock )
    UnLinkMsg( g_EventChangeWorldConceptState )
    UnLinkMsg( g_EventGameServerChangeOut )
    UnLinkMsg( g_EventChangeClassAuthorityChangedNfy )
    UnLinkMsg(g_EventSkillSelectMode)

    GetNtlGuiManager().RemoveUpdateFunc( self )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    NTL_ASSERT( m_byType >= FIRST_CLASS and m_byType < NUM_OF_CLASS, "CSkillCustomizeGui::Update : Invalid GroupType" )
    m_pSkillGroup[m_byType].Update( fElapsed )

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        # Examine the current position and print out
        pAvatarAttr = CNtlSobAvatarAttr( GetNtlSLGlobal().GetSobAvatar().GetSobAttr() )
        flagClass = pAvatarAttr.GetPcTbl().dwClass_Bit_Flag

        if m_pSkillGroup[SECOND_CLASS_1].GetClassFlag() & flagClass:
            m_pTabBtn.SelectTab( SECOND_CLASS_1, True )
        elif m_pSkillGroup[SECOND_CLASS_2].GetClassFlag() & flagClass:
            m_pTabBtn.SelectTab( SECOND_CLASS_2, True )
        else:
            m_pTabBtn.SelectTab( FIRST_CLASS, True )

        RaiseTop()
        Logic_SendTutorialCondition( ETL_CONDITION_TYPE_SKILL_OPEN )

        # Update connection
        GetNtlGuiManager().AddUpdateFunc( self )
    else:
        GetDialogManager().CloseDialog( DIALOG_SKILLABILITYSET )

        if GetInfoWndManager().GetRequestGui() == DIALOG_SKILL:
            GetInfoWndManager().ShowInfoWindow( False )

        Logic_SendTutorialCondition( ETL_CONDITION_TYPE_SKILL_CLOSE )
        GetNtlGuiManager().RemoveUpdateFunc( self )

    return 1

def UpdatePopoNotifySkillAlarm(self) -> "VOID":  #/ woosungs_test 20090730
    bNotify = False

    for i in range(0, SECOND_CLASS_2 + 1):
        bNotify = m_pSkillGroup[i].IsExistUpgradebleSkill()
        if bNotify:
            CNtlSLEventGenerator.PopoNotify(GetDisplayStringManager().GetString("DST_SKILL_NOTYFY_UPGRADE_TITLE"), GetDisplayStringManager().GetString("DST_SKILL_NOTYFY_UPGRADE_ALARM"), True, 30.0)
            break

    for i in range(0, SECOND_CLASS_2 + 1):
        bNotify = m_pSkillGroup[i].IsExistTrainableSkill()
        if bNotify:
            CNtlSLEventGenerator.PopoNotify(GetDisplayStringManager().GetString("DST_SKILL_NOTYFY_LEARN_MASTER_SKILL_TITLE"), GetDisplayStringManager().GetString("DST_SKILL_NOTYFY_LEARN_MASTER_SKILL_ALARM"), True, 30.0)
            break

    for i in range(0, SECOND_CLASS_2 + 1):
        bNotify = m_pSkillGroup[i].IsExistSelfTrainableSkill()
        if bNotify:
            CNtlSLEventGenerator.PopoNotify(GetDisplayStringManager().GetString("DST_SKILL_NOTYFY_LEARN_SELF_SKILL_TITLE"), GetDisplayStringManager().GetString("DST_SKILL_NOTYFY_LEARN_SELF_SKILL_ALARM"), True, 30.0)
            break

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate( msg.pData )
        nSlot = pUpdate.uiParam1

        if pUpdate.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_SKILL_SP:
            SetSP()
            CheckUpgradebleSkill()
        elif pUpdate.uiUpdateType & EVENT_AIUT_ATTR_LEVELUP:
            CheckUpgradebleSkill()
            UpdatePopoNotifySkillAlarm()  #/ woosungs_test 20090730
        elif pUpdate.uiUpdateType & ( EVENT_AIUT_SKILL_LEVELUP | EVENT_AIUT_SKILL_LEARN ):
            SetSkillItem( nSlot )
            CheckUpgradebleSkill()
        elif pUpdate.uiUpdateType & EVENT_AIUT_SKILL:
            for i in range(0, NTL_MAX_PC_HAVE_SKILL):
                SetSkillItem( i )
            for i in range(0, NTL_HTB_MAX_PC_HAVE_HTB_SKILL):
                SetHTBItem( i )
            for i in range(0, NTL_MAX_PC_HAVE_ACTION_SKILL):
                SetActionSkillItem( i )

            SetSP()
            CheckUpgradebleSkill()
        elif pUpdate.uiUpdateType & EVENT_AIUT_HTBSKILL_LEARN:
            SetHTBItem( nSlot )
            CheckUpgradebleSkill()
        elif pUpdate.uiUpdateType & EVENT_AIUT_SKILL_UI_INIT:
            GenerateSkillItems()
        elif pUpdate.uiUpdateType & EVENT_AIUT_SKILL_CHECK_UPGRADABLE:
            CheckUpgradebleSkill()
        elif pUpdate.uiUpdateType & EVENT_AIUT_SKILL_RPBONUS:
            SetRPType( nSlot )
        elif pUpdate.uiUpdateType & EVENT_AIUT_SKILL_INIT:
            SetInitSkill()
            UpdatePopoNotifySkillAlarm()  #/ woosungs_test 20090730
        elif pUpdate.uiUpdateType & EVENT_AIUT_SKILL_RESET_ONE:
            SetInitSkillOne(nSlot)
    elif msg.Id == g_EventSobCooling:
        pData = SNtlEventSobCooling( msg.pData )

        CoolingEffectProc( pData.hSerialId, pData.bStartOrEnd )
    elif msg.Id == g_EventPickedUpHide:
        nSlotIdx = msg.pData

        if nSlotIdx != PLACE_SKILL:
            return

        for i in range(0, NUM_OF_CLASS):
            m_pSkillGroup[i].HidePickedUp()
    elif msg.Id == g_EventSobConvertClass:
        pData = SNtlEventSobConvertClass( msg.pData )

        if pData.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            CheckUpgradebleSkill()
    elif msg.Id == g_EventTLNotifyLockUnlock:
        pEvent = SNtlEventTLLockUnlcok( msg.pData )

        if pEvent.byLockType != TLLOCK_MOUSE:
            return

        if pEvent.byIndex != ETL_MOUSE_INPUT_TYPE_SKILL_WND_TAB and pEvent.byIndex != ETL_MOUSE_INPUT_TYPE_ALL:
            return

        for i in range(0, m_pTabBtn.GetButtonCount()):
            m_pTabBtn.EnableTab( i, not pEvent.bLock )
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( msg.pData )

        if pEvent.eWorldConcept == WORLD_PLAY_TUTORIAL:
            if pEvent.uiState == WORLD_STATE_EXIT:
                for i in range(0, m_pTabBtn.GetButtonCount()):
                    m_pTabBtn.EnableTab(i, True)
    elif msg.Id == g_EventGameServerChangeOut:
        ClearSkillItems()
    elif msg.Id == g_EventChangeClassAuthorityChangedNfy:
        CheckUpgradebleSkill()
    elif msg.Id == g_EventSkillSelectMode:
        pData = SNtlEventSkillSelectMode(msg.pData)

        SelectEffectProc(pData.hSerialId, pData.bSelect)

def SetType(self, byType) -> "VOID":
    m_byType = byType

    for i in range(0, NUM_OF_CLASS):
        if i == byType:
            m_pSkillGroup[i].Show( True )
            m_pSkillGroup[i].CalcScrollBar()
        else:
            m_pSkillGroup[i].Show( False )

def GenerateSkillItems(self, arg1) -> "VOID":
    pAvatarAttr = CNtlSobAvatarAttr( GetNtlSLGlobal().GetSobAvatar().GetSobAttr() )
    flagClass = pAvatarAttr.GetPcTbl().dwClass_Bit_Flag

    if flagClass & PC_CLASS_FLAG_HUMAN_FIGHTER:
        m_pSkillGroup[FIRST_CLASS].GenerateSkillItem( "HFI_SKILL.scr", PC_CLASS_FLAG_HUMAN_FIGHTER )
        m_pSkillGroup[SECOND_CLASS_1].GenerateSkillItem( "HSF_SKILL.scr", (0x01 << PC_CLASS_STREET_FIGHTER) )
        m_pSkillGroup[SECOND_CLASS_2].GenerateSkillItem( "HSM_SKILL.scr", (0x01 << PC_CLASS_SWORD_MASTER) )
        m_pTabBtn.ChangeTabText( FIRST_CLASS, str( GetDisplayStringManager().GetString( "DST_HUMAN_FIGHTER" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_1, str( GetDisplayStringManager().GetString( "DST_STREET_FIGHTER" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_2, str( GetDisplayStringManager().GetString( "DST_SWORD_MASTER" ) ) )
    elif flagClass & PC_CLASS_FLAG_HUMAN_MYSTIC:
        m_pSkillGroup[FIRST_CLASS].GenerateSkillItem( "HMY_SKILL.scr", PC_CLASS_FLAG_HUMAN_MYSTIC )
        m_pSkillGroup[SECOND_CLASS_1].GenerateSkillItem( "HCR_SKILL.scr", (0x01 << PC_CLASS_CRANE_ROSHI) )
        m_pSkillGroup[SECOND_CLASS_2].GenerateSkillItem( "HTR_SKILL.scr", (0x01 << PC_CLASS_TURTLE_ROSHI) )
        m_pTabBtn.ChangeTabText( FIRST_CLASS, str( GetDisplayStringManager().GetString( "DST_HUMAN_MYSTIC" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_1, str( GetDisplayStringManager().GetString( "DST_CRANE_ROSHI" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_2, str( GetDisplayStringManager().GetString( "DST_TURTLE_ROSHI" ) ) )
    elif flagClass & PC_CLASS_FLAG_HUMAN_ENGINEER:
        pass  # TODO(snake): port the rest of this

    elif flagClass & PC_CLASS_FLAG_NAMEK_FIGHTER:
        m_pSkillGroup[FIRST_CLASS].GenerateSkillItem( "NFI_SKILL.scr", PC_CLASS_FLAG_NAMEK_FIGHTER )
        m_pSkillGroup[SECOND_CLASS_1].GenerateSkillItem( "NDW_SKILL.scr", (0x01 << PC_CLASS_DARK_WARRIOR) )
        m_pSkillGroup[SECOND_CLASS_2].GenerateSkillItem( "NSK_SKILL.scr", (0x01 << PC_CLASS_SHADOW_KNIGHT) )
        m_pTabBtn.ChangeTabText( FIRST_CLASS, str( GetDisplayStringManager().GetString( "DST_NAMEK_FIGHTER" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_1, str( GetDisplayStringManager().GetString( "DST_DARK_WARRIOR" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_2, str( GetDisplayStringManager().GetString( "DST_SHADOW_KNIGHT" ) ) )
    elif flagClass & PC_CLASS_FLAG_NAMEK_MYSTIC:
        m_pSkillGroup[FIRST_CLASS].GenerateSkillItem( "NMY_SKILL.scr", PC_CLASS_FLAG_NAMEK_MYSTIC )
        m_pSkillGroup[SECOND_CLASS_1].GenerateSkillItem( "NDH_SKILL.scr", (0x01 << PC_CLASS_DENDEN_HEALER) )
        m_pSkillGroup[SECOND_CLASS_2].GenerateSkillItem( "NPS_SKILL.scr", (0x01 << PC_CLASS_POCO_SUMMONER) )
        m_pTabBtn.ChangeTabText( FIRST_CLASS, str( GetDisplayStringManager().GetString( "DST_NAMEK_MYSTIC" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_1, str( GetDisplayStringManager().GetString( "DST_DENDEN_HEALER" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_2, str( GetDisplayStringManager().GetString( "DST_POCO_SUMMONER" ) ) )
    elif flagClass & PC_CLASS_FLAG_MIGHTY_MAJIN:
        m_pSkillGroup[FIRST_CLASS].GenerateSkillItem( "MMI_SKILL.scr", PC_CLASS_FLAG_MIGHTY_MAJIN )
        m_pSkillGroup[SECOND_CLASS_1].GenerateSkillItem( "MUL_SKILL.scr", (0x01 << PC_CLASS_ULTI_MA) )
        m_pSkillGroup[SECOND_CLASS_2].GenerateSkillItem( "MGR_SKILL.scr", (0x01 << PC_CLASS_GRAND_MA) )
        m_pTabBtn.ChangeTabText( FIRST_CLASS, str( GetDisplayStringManager().GetString( "DST_MIGHTY_MAJIN" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_1, str( GetDisplayStringManager().GetString( "DST_ULTI_MA" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_2, str( GetDisplayStringManager().GetString( "DST_GRAND_MA" ) ) )
    elif flagClass & PC_CLASS_FLAG_WONDER_MAJIN:
        m_pSkillGroup[FIRST_CLASS].GenerateSkillItem( "MWO_SKILL.scr", PC_CLASS_FLAG_WONDER_MAJIN )
        m_pSkillGroup[SECOND_CLASS_1].GenerateSkillItem( "MPL_SKILL.scr", (0x01 << PC_CLASS_PLAS_MA) )
        m_pSkillGroup[SECOND_CLASS_2].GenerateSkillItem( "MKR_SKILL.scr", (0x01 << PC_CLASS_KAR_MA) )
        m_pTabBtn.ChangeTabText( FIRST_CLASS, str( GetDisplayStringManager().GetString( "DST_WONDER_MAJIN" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_1, str( GetDisplayStringManager().GetString( "DST_PLAS_MA" ) ) )
        m_pTabBtn.ChangeTabText( SECOND_CLASS_2, str( GetDisplayStringManager().GetString( "DST_KAR_MA" ) ) )

    m_pSkillGroup[SOCIAL_ACTION].GenerateSkillItem( "ACTION_SKILL.scr", 0 )

def ClearSkillItems(self, arg1) -> "VOID":
    for i in range(0, NUM_OF_CLASS):
        m_pSkillGroup[i].ClearSkillItem()

def SetInitSkill(self, arg1) -> "VOID":
    # Initialize the skill (except for ACTION)
    for i in range(0, SECOND_CLASS_2):
        m_pSkillGroup[i].SetInitSkill()

def SetInitSkillOne(self, SkillId) -> "VOID":
    for i in range(0, SECOND_CLASS_2 + 1):
        m_pSkillGroup[i].SetInitSkillOne(SkillId)

def SetSkillItem(self, nSlot) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = pAvatar.GetSkillContainer()
    pSobSkill = pSkillContainer.GetSkill( nSlot )

    if pSobSkill:
        pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
        pSobSkillIcon = CNtlSobSkillIcon( pSobSkill.GetIcon() )
        pSkillTable = pSobSkillAttr.GetSkillTbl()

        for i in range(0, SECOND_CLASS_2 + 1):
            if m_pSkillGroup[i].GetClassFlag() & pSkillTable.dwPC_Class_Bit_Flag:
                m_pSkillGroup[i].SetSkillItem( API_GetTableContainer().GetSkillTable().FindBasicSkillTblidx( pSkillTable.tblidx ), pSobSkillIcon, pSkillTable )

def SetHTBItem(self, nSlot) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = pAvatar.GetSkillContainer()
    pSobHTBSkill = pSkillContainer.GetHTBSkill( nSlot )

    if pSobHTBSkill:
        pSobHTBSkillAttr = CNtlSobHTBSkillAttr( pSobHTBSkill.GetSobAttr() )
        pSobHTBSkillIcon = CNtlSobHTBSkillIcon( pSobHTBSkill.GetIcon() )
        pHTBTable = pSobHTBSkillAttr.GetHTBSkillTbl()

        for i in range(0, SECOND_CLASS_2 + 1):
            if m_pSkillGroup[i].GetClassFlag() & pHTBTable.dwPC_Class_Bit_Flag:
                m_pSkillGroup[i].SetSkillItem( pHTBTable.tblidx, pSobHTBSkillIcon, pHTBTable )

def SetActionSkillItem(self, nSlot) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = pAvatar.GetSkillContainer()
    pSobActionSkill = pSkillContainer.GetActionSkill( nSlot )

    if pSobActionSkill:
        pSobActionSkillAttr = CNtlSobActionSkillAttr( pSobActionSkill.GetSobAttr() )
        pSobActionSkillIcon = CNtlSobActionSkillIcon( pSobActionSkill.GetIcon() )
        pActionTable = pSobActionSkillAttr.GetActionSkillTbl()

        m_pSkillGroup[SOCIAL_ACTION].SetSkillItem( pActionTable.tblidx, pSobActionSkillIcon, pActionTable )

def SetRPType(self, nSlot) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = pAvatar.GetSkillContainer()
    pSobSkill = pSkillContainer.GetSkill( nSlot )

    if pSobSkill:
        pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
        pSkillTable = pSobSkillAttr.GetSkillTbl()

        for i in range(0, SECOND_CLASS_2 + 1):
            if m_pSkillGroup[i].GetClassFlag() & pSkillTable.dwPC_Class_Bit_Flag:
                m_pSkillGroup[i].SetRPType( API_GetTableContainer().GetSkillTable().FindBasicSkillTblidx( pSkillTable.tblidx ), pSobSkillAttr )

def SetSP(self, arg1) -> "VOID":
    m_pSP.Format( GetDisplayStringManager().GetString( "DST_SKILL_SP" ), Logic_GetSp() )

def CheckUpgradebleSkill(self, arg1) -> "VOID":
    for i in range(0, SECOND_CLASS_2 + 1):
        m_pSkillGroup[i].CheckUpgradebleSkill()

def CoolingEffectProc(self, hSerial, bStart) -> "VOID":
    pSob = GetNtlSobManager().GetSobObject( hSerial )
    NTL_ASSERT( pSob, "CSkillCustomizeGui::CoolingEffectProc : Invalid Serial ID" )
    uiBaseTblIndex = INVALID_TBLIDX
    flagClass = 0

    if pSob:
        match pSob.GetClassID():
            case SLCLASS_SKILL:
                pSobSkillAttr = CNtlSobSkillAttr( pSob.GetSobAttr() )
                uiBaseTblIndex = API_GetTableContainer().GetSkillTable().FindBasicSkillTblidx( pSobSkillAttr.GetSkillTbl().tblidx )
                flagClass = pSobSkillAttr.GetSkillTbl().dwPC_Class_Bit_Flag
            break
            case SLCLASS_HTBSKILL:
                pSobHTBAttr = CNtlSobHTBSkillAttr( pSob.GetSobAttr() )
                uiBaseTblIndex = pSobHTBAttr.GetHTBSkillTbl().tblidx
                flagClass = pSobHTBAttr.GetHTBSkillTbl().dwPC_Class_Bit_Flag
            break
            case SLCLASS_ACTIONSKILL:
                pSobAction = CNtlSobActionSkillAttr( pSob.GetSobAttr() )
                uiBaseTblIndex = pSobAction.GetActionSkillTbl().tblidx

                m_pSkillGroup[SOCIAL_ACTION].CoolingEffectProc( uiBaseTblIndex, bStart )
            case _:
                return

        for i in range(0, SECOND_CLASS_2 + 1):
            if m_pSkillGroup[i].GetClassFlag() & flagClass:
                m_pSkillGroup[i].CoolingEffectProc( uiBaseTblIndex, bStart )

def SelectEffectProc(self, hSerial, bStart) -> None:
    pSob = GetNtlSobManager().GetSobObject(hSerial)
    NTL_ASSERT(pSob, "CSkillCustomizeGui::SelectEffectProc : Invalid Serial ID")
    uiBaseTblIndex = INVALID_TBLIDX
    flagClass = 0

    if pSob:
        match pSob.GetClassID():
            case SLCLASS_SKILL:
                pSobSkillAttr = CNtlSobSkillAttr(pSob.GetSobAttr())
                uiBaseTblIndex = API_GetTableContainer().GetSkillTable().FindBasicSkillTblidx(pSobSkillAttr.GetSkillTbl().tblidx)
                flagClass = pSobSkillAttr.GetSkillTbl().dwPC_Class_Bit_Flag
            break
            case SLCLASS_HTBSKILL:
                pSobHTBAttr = CNtlSobHTBSkillAttr(pSob.GetSobAttr())
                uiBaseTblIndex = pSobHTBAttr.GetHTBSkillTbl().tblidx
                flagClass = pSobHTBAttr.GetHTBSkillTbl().dwPC_Class_Bit_Flag
            break
            case SLCLASS_ACTIONSKILL:
                pSobAction = CNtlSobActionSkillAttr(pSob.GetSobAttr())
                uiBaseTblIndex = pSobAction.GetActionSkillTbl().tblidx

                m_pSkillGroup[SOCIAL_ACTION].SelectEffectProc(uiBaseTblIndex, bStart)
            case _:
                return

        for i in range(0, SECOND_CLASS_2 + 1):
            if m_pSkillGroup[i].GetClassFlag() & flagClass:
                m_pSkillGroup[i].SelectEffectProc(uiBaseTblIndex, bStart)

def OnTabChanged(self, nIndex, nOldIndex) -> "VOID":
    SetType( nIndex )

def OnCloseButtonClicked(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_SKILL_WND_CLOSE_BTN ):
        return

    GetDialogManager().CloseDialog( DIALOG_SKILL )

def OnScrollChanged(self, nNewOffset) -> "VOID":
    NTL_ASSERT( m_byType >= FIRST_CLASS and m_byType < NUM_OF_CLASS, "CSkillCustomizeGui::OnScrollChanged : Invalid GroupType" )
    m_pSkillGroup[m_byType].SetOffset( nNewOffset )

def OnHelpButtonClicked(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent( DIALOG_SKILL )

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    CAPTURE_MOUSEWHEELMOVE_SCROLLBAR( IsShow(), m_pSkillDlg.GetParent(), m_pSkillDlg, m_pScrollBar, sDelta * 12, pos )

    #if( !IsShow() )
    #	return;

    #if( m_pSkillDlg->GetParent()->GetParent()->GetChildComponentReverseAt( pos.x - m_pSkillDlg->GetParent()->GetParent()->GetScreenRect().left, pos.y - m_pSkillDlg->GetParent()->GetParent()->GetScreenRect().top ) != m_pSkillDlg->GetParent() )
    #	return;

    #if( m_pSkillDlg->PosInRect( pos.x, pos.y ) != gui::CComponent::INRECT )
    #	return;

    #RwInt32 nValue = m_pScrollBar->GetValue();
    #RwInt32 nMaxValue = m_pScrollBar->GetMaxValue();
    #RwInt32 nDelta = nValue - sDelta / 10;

    #if( nDelta < 0 )
    #	nDelta = 0;
    #else if( nDelta > nMaxValue )
    #	nDelta = nMaxValue;

    #m_pScrollBar->SetValue( nDelta );

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_SKILL, key.m_fX, key.m_fY )
