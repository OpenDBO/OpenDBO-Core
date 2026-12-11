# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HintSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/HintSideIconGui.cpp` (1478 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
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

# shared
from NPCTable import *  # noqa: F403 (it is fine)

# Sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)


# table
from HelpTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from GuideHintTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)
from HintSideIconGui import *  # noqa: F403 (it is fine)

from HintCommon import *  # noqa: F403 (it is fine)

# 문자열 알림이 출력되는 시간
dSTRING_HINT_TIME_NEWMAIL = 5.0

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CHelpHintConditionCheck
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief 생성자
CHelpHintConditionCheck .CHelpHintConditionCheck()
super().__init__()  # was a C++ initializer list: m_bRegNewHint(FALSE)
,m_uiHelpHint(0)

#
# \brief 소멸자
CHelpHintConditionCheck .~CHelpHintConditionCheck()

#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION("CHelpHintConditionCheck::Create")

    # 조건 검사를 할 Help Data를 Map에 보관한다. (byConditionCheck를 index로, data는 tblidx=> 호출위한)
    pHelpTable = API_GetTableContainer().GetHelpTable()
    for e in :TABLEIT it = pHelpTable.Begin(); it != pHelpTable.End(); it += 1:
        pHelpTableData = it.second
        if pHelpTableData.byConditionCheck != INVALID_BYTE:
            m_mapHelpHint[pHelpTableData.byConditionCheck].push_back(pHelpTableData.tblidx)

    LinkMsg(g_EventHelpHint, 0)

    LinkMsg(g_EventEndterWorld, 0)
    LinkMsg(g_EventSobInfoUpdate, 0)
    #LinkMsg(g_EventSobCreate, 0);
    LinkMsg(g_EventSobTargetSelect, 0)
    LinkMsg(g_EventSobSkillAdd, 0)
    LinkMsg(g_EventSobHTBSkillAdd, 0)
    LinkMsg(g_EventSobHit, 0)
    LinkMsg(g_EventTMQCleintState, 0)
    LinkMsg(g_EventTSItemGet, 0)
    LinkMsg(g_EventOpenBagGui, 0)
    LinkMsg(g_EventOpenScouterBackgroundGui, 0)
    LinkMsg(g_EventSobEquipItemDurDown, 0)
    LinkMsg(g_EventMobDie, 0)

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CHelpHintConditionCheck::Destroy")

    UnLinkMsg(g_EventHelpHint)

    UnLinkMsg(g_EventEndterWorld)
    UnLinkMsg(g_EventSobInfoUpdate)
    #UnLinkMsg(g_EventSobCreate);
    UnLinkMsg(g_EventSobTargetSelect)
    UnLinkMsg(g_EventSobSkillAdd)
    UnLinkMsg(g_EventSobHTBSkillAdd)
    UnLinkMsg(g_EventSobHit)
    UnLinkMsg(g_EventTMQCleintState)
    UnLinkMsg(g_EventTSItemGet)
    UnLinkMsg(g_EventOpenBagGui)
    UnLinkMsg(g_EventOpenScouterBackgroundGui)
    UnLinkMsg(g_EventSobEquipItemDurDown)
    UnLinkMsg(g_EventMobDie)

    NTL_RETURNVOID()

#
# \brief HandleEvents
# \param msg	Event Message 구조체
def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CHelpHintConditionCheck::HandleEvents")

    # Tutorial 힌트가 업데이트 되었을 때
    if msg.Id == g_EventHelpHint:
        pData = SNtlEventHelpHint(msg.pData)
        m_uiHelpHint = pData.uiHelpHint
    elif msg.Id == g_EventEndterWorld:
        bBool = True

        bBool = IsHelpHint_EndterWorldNPCDialog(msg)  #/ woosungs_test 20090804

        if bBool:
            UnLinkMsg(g_EventEndterWorld)
    elif msg.Id == g_EventSobInfoUpdate:
        bBool = True

        bBool = IsHelpHint_First_Faint(msg)
        bBool &= IsHelpHint_Level(msg, LEVEL_2, 2)
        bBool &= IsHelpHint_Level(msg, LEVEL_3, 3)
        bBool &= IsHelpHint_Level(msg, LEVEL_4, 4)
        bBool &= IsHelpHint_Level(msg, LEVEL_5, 5)
        bBool &= IsHelpHint_Level(msg, LEVEL_6, 6)
        bBool &= IsHelpHint_Level(msg, LEVEL_7, 7)
        bBool &= IsHelpHint_Level(msg, LEVEL_8, 8)
        bBool &= IsHelpHint_Level(msg, LEVEL_9, 9)
        bBool &= IsHelpHint_Level(msg, LEVEL_10, 10)
        bBool &= IsHelpHint_Level(msg, LEVEL_15, 15)
        bBool &= IsHelpHint_Level(msg, LEVEL_20, 20)
        bBool &= IsHelpHint_Level(msg, LEVEL_25, 25)
        bBool &= IsHelpHint_Level(msg, LEVEL_30, 30)

        if bBool:
            UnLinkMsg(g_EventSobInfoUpdate)
    elif msg.Id == g_EventSobTargetSelect:
        bBool = True

        bBool = IsHelpHint_First_Click_NPC(msg, FIRST_CLICK_SHOPNPC, NPC_FUNC_FLAG_MERCHANT)
        bBool &= IsHelpHint_First_Click_NPC(msg, FIRST_CLICK_WARHOUSENPC, NPC_FUNC_FLAG_BANKER)
        bBool &= IsHelpHint_First_Click_Mob(msg)

        if bBool:
            UnLinkMsg(g_EventSobTargetSelect)
    elif msg.Id == g_EventSobSkillAdd:
        bBool = True

        bBool = IsHelpHint_Learn_Skill(msg, FIRST_LEARN_CHARGE, 320321) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_CHARGE, 420421) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_CHARGE, 20221) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_CHARGE, 120501) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_CHARGE, 520161) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_CHARGE, 620161)

        bBool &= IsHelpHint_Learn_Skill(msg, FIRST_LEARN_DASH, 320311) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_DASH, 420411) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_DASH, 20211) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_DASH, 120311) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_DASH, 520321) or
        IsHelpHint_Learn_Skill(msg, FIRST_LEARN_DASH, 620151)

        if bBool:
            UnLinkMsg(g_EventSobSkillAdd)
    elif msg.Id == g_EventSobHTBSkillAdd:
        bBool = True

        bBool = IsHelpHint_Learn_HTBSkill(msg)

        if bBool:
            UnLinkMsg(g_EventSobSkillAdd)
    elif msg.Id == g_EventSobHit:
        bBool = True

        bBool = IsHelpHint_First_Battle_Finish(msg)

        if bBool:
            UnLinkMsg(g_EventSobHit)
    #else if (msg.Id == g_EventSobCreate)
    #{
    #	RwBool bBool = TRUE;

    #	bBool = IsHelpHint_First_Drop_Item(msg);
    #	bBool &= IsHelpHint_First_Get_Pet(msg);

    #	if (bBool)
    #	{
    #		UnLinkMsg(g_EventSobCreate);
    #	}
    #}
    elif msg.Id == g_EventTMQCleintState:
        bBool = True

        bBool = IsHelpHint_First_Into_Tmq(msg)

        if bBool:
            UnLinkMsg(g_EventTMQCleintState)
    #/////////////  /// woosungs_test 20090804
    elif msg.Id == g_EventTSItemGet:  #/ item 획득  최초 item 루팅, 최초 장비item 루팅
        bBool = True

        bBool = IsHelpHint_First_TSItemGet(msg)
        bBool &= IsHelpHint_First_TSItemGetEquip(msg)
        bBool &= IsHelpHint_First_TSItemGetHoipoiStone(msg)

        if bBool:
            UnLinkMsg(g_EventTSItemGet)
    elif msg.Id == g_EventOpenBagGui:  #/ 최초 inventory open
        bBool = True

        bBool = IsHelpHint_First_OpenBagGui(msg)

        if bBool:
            UnLinkMsg(g_EventOpenBagGui)
    elif msg.Id == g_EventOpenScouterBackgroundGui:  #/ 최초 scouter use
        bBool = True

        bBool = IsHelpHint_First_OpenScouterBackgroundGui(msg)

        if bBool:
            UnLinkMsg(g_EventOpenScouterBackgroundGui)
    elif msg.Id == g_EventSobEquipItemDurDown:  #/ 최초 장비 내구도 다운
        bBool = True

        bBool = IsHelpHint_First_SobEquipItemDurDown(msg)

        if bBool:
            UnLinkMsg(g_EventSobEquipItemDurDown)
    elif msg.Id == g_EventMobDie:  #/ 최초 Mob 사냥
        bBool = True

        bBool = IsHelpHint_First_AvatarKillMob(msg)

        if bBool:
            UnLinkMsg(g_EventMobDie)

    SendPacketHintReq()

    NTL_RETURNVOID()

def SendPacketHintReq(self) -> None:
    if m_bRegNewHint:
        GetDboGlobal().GetGamePacketGenerator().SendTutorialHintUpdateReq(m_uiHelpHint)
        m_bRegNewHint = False

def RegHelpHint(self, byID) -> "RwBool":
    if byID == INVALID_BYTE:
        return False

    if GetNtlWorldConcept().IsActivePlayConcept( WORLD_PLAY_TUTORIAL ):
        return False

    it = m_mapHelpHint.find(byID)
    if it == m_mapHelpHint.end():
        return True  #/ Help_Data에 존재하지않는 조건..... 무조건 TRUE반환


    m_uiHelpHint |= 0x1 << byID
    m_bRegNewHint = True  #/ SendPacketHintReq() 예약
    #GetDboGlobal()->GetGamePacketGenerator()->SendTutorialHintUpdateReq(m_uiHelpHint);
    #같은 상황에서 합쳐서 Request 위해 HandleEvents로 옮김

    vecTable = it.second
    for i in range(0, vecTable.size()):
        CNtlSLEventGenerator.RegSideHintIcon(HINTICON_HELP, vecTable.at(i))
    return True

def IsRegedHelpHint(self, byID) -> "RwBool":
    dwCheck = 0x1 << byID
    if (m_uiHelpHint & dwCheck) == dwCheck:
        return True
    return False

def IsHelpHint_First_Battle_Finish(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_BATTLE_FINISH):
        return True

    #if (msg.Id == g_EventSobHit)
    #{
    pData = SNtlEventSobHit(msg.pData)
    pSobAttacker = GetNtlSobManager().GetSobObject(pData.sHitStuff.hAttackerSerialId)
    pSobDefender = GetNtlSobManager().GetSobObject(pData.sHitStuff.hDefenderSerialId)

    if pSobAttacker == GetNtlSLGlobal().GetSobAvatar() and pSobDefender:
        uiLp = Logic_GetLp(pSobDefender)
        if uiLp <= 0:
            return RegHelpHint(FIRST_BATTLE_FINISH)
    #}

    return False

def IsHelpHint_Level(self, msg, eHelpHint, uiLevel) -> "RwBool":
    if IsRegedHelpHint(eHelpHint):
        return True

    #if (msg.Id == g_EventSobInfoUpdate)
    #{
    pData = SNtlEventSobInfoUpdate(msg.pData)
    pSob = GetNtlSobManager().GetSobObject(pData.hSerialId)

    if pSob == GetNtlSLGlobal().GetSobAvatar():
        if pData.uiUpdateType & EVENT_AIUT_ATTR_LEVELUP:
            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
            if Logic_GetLevel(pSobAvatar) >= uiLevel:
                return RegHelpHint(eHelpHint)
    #}
    return False

def IsHelpHint_First_Faint(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_FAINT):
        return True

    #if (msg.Id == g_EventSobInfoUpdate)
    #{
    pData = SNtlEventSobInfoUpdate(msg.pData)
    pSob = GetNtlSobManager().GetSobObject(pData.hSerialId)

    if pSob == GetNtlSLGlobal().GetSobAvatar():
        if pData.uiUpdateType & EVENT_AIUT_DIE:
            return RegHelpHint(FIRST_FAINT)
    #}

    return False

def IsHelpHint_First_Click_Mob(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_CLICK_MOB):
        return True

    #if (msg.Id == g_EventSobTargetSelect)
    #{
    pData = SNtlEventSobTargetSelect(msg.pData)
    pSob = CNtlSobNpc(GetNtlSobManager().GetSobObject(pData.hSerialId))

    if pSob and pSob.GetClassID() == SLCLASS_MONSTER:
        return RegHelpHint(FIRST_CLICK_MOB)
    #}

    return False

def IsHelpHint_First_Click_NPC(self, msg, eHelpHint, uiNPC) -> "RwBool":
    if IsRegedHelpHint(eHelpHint):
        return True

    #if (msg.Id == g_EventSobTargetSelect)
    #{
    pData = SNtlEventSobTargetSelect(msg.pData)
    pSob = CNtlSobNpc(GetNtlSobManager().GetSobObject(pData.hSerialId))

    if pSob and pSob.GetClassID() == SLCLASS_NPC:
        pTableData = Logic_GetNPCDataFromSob(pData.hSerialId)
        if pTableData.dwFunc_Bit_Flag & uiNPC:
            return RegHelpHint(eHelpHint)
    #}

    return False

def IsHelpHint_Learn_HTBSkill(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_LEARN_HTB):
        return True

    #if (msg.Id == g_EventSobHTBSkillAdd)
    #{
    return RegHelpHint(FIRST_LEARN_HTB)
    #}

    #return FALSE;

def IsHelpHint_Learn_Skill(self, msg, eHelpHint, uiSkill) -> "RwBool":
    if IsRegedHelpHint(eHelpHint):
        return True

    #if (msg.Id == g_EventSobSkillAdd)
    #{
    pData = SNtlEventSobSkillAdd(msg.pData)

    if pData.uiSkillTblId == uiSkill:
        return RegHelpHint(eHelpHint)
    #}


    return False
#/ woosungs_test 20090804
def IsHelpHint_First_TSItemGet(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_LOOT_ITEM):
        return True

    return RegHelpHint(FIRST_LOOT_ITEM)

def IsHelpHint_EndterWorldNPCDialog(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_IN_MAINWORLD):
        return True

    return RegHelpHint(FIRST_IN_MAINWORLD)

def IsHelpHint_First_TSItemGetEquip(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_LOOT_EQUIP):
        return True

    pEventData = msg.pData
    pITEM_TBLDAT = API_GetTableContainer().GetItemTable().FindData(pEventData.uiItemIdx)
    #Logic_GetItemDataFromTable
    if pITEM_TBLDAT:
        if EQUIP_TYPE_UNKNOWN != pITEM_TBLDAT.byEquip_Type:  #/ equip 일때만 체크
            return RegHelpHint(FIRST_LOOT_EQUIP)

    return False

def IsHelpHint_First_AvatarKillMob(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_KILL_MOB):
        return True

    pEventMobDie = msg.pData
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    if pSobAvatar and pSobAvatar.GetSerialID() == pEventMobDie.m_hSerialID:
        return RegHelpHint(FIRST_KILL_MOB)

    return False

def IsHelpHint_First_SobEquipItemDurDown(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_DOWN_DURABILITY):
        return True

    return RegHelpHint(FIRST_DOWN_DURABILITY)

def IsHelpHint_First_TSItemGetHoipoiStone(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_LOOT_HOIPOISTONE):
        return True

    pEventData = msg.pData

    if HOIPOISTONE_ITEM_INDEX == pEventData.uiItemIdx:
        return RegHelpHint(FIRST_LOOT_HOIPOISTONE)

    return False

def IsHelpHint_First_OpenBagGui(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_OPEN_CAPSULEKIT):
        return True

    return RegHelpHint(FIRST_OPEN_CAPSULEKIT)

def IsHelpHint_First_OpenScouterBackgroundGui(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_USE_SCOUTER):
        return True

    return RegHelpHint(FIRST_USE_SCOUTER)

#
# \brief TMQ에 처음 진입한 것을 체크
def IsHelpHint_First_Into_Tmq(self, msg) -> "RwBool":
    if IsRegedHelpHint(FIRST_INTO_TMQ):
        return True

    pEvent = SNtlEventTMQServerState(msg.pData)

    # TMQ 시작의 State
    if pEvent.uiState == WORLD_STATE_TMQ_BEGIN:
        return RegHelpHint(FIRST_INTO_TMQ)

    return False

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CHintSideIconGui
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief 생성자
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)
    def m_pIconButton(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

#
# \brief 소멸자
def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION("CHintSideIconGui::Create")

    if not CNtlPLGui.Create("", "gui\\HintSideIcon.srf", "gui\\HintSideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pIconButton = (gui.CButton*)GetComponent("btnIcon")  # 포포 아이콘

    m_slotIconButtonClicked = m_pIconButton.SigClicked().Connect(self, CHintSideIconGui.OnIconButtonClicked)
    m_slotPaint = m_pIconButton.SigPaint().Connect( self, CHintSideIconGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CHintSideIconGui.OnMove )

    # Help Hint 조건 검사 생성
    m_helpHintConditionCheck.Create()

    #srfHintPulse
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "HintSideIcon.srf", "srfHintPulse" )
    m_feEffect.SetSurface( surface )
    m_feEffect.SetTime( 0.0, 0.5 )
    m_feEffect.SetAlpha( 0, 255 )


    LinkMsg(g_EventRegSideHintIcon, 0)
    LinkMsg(g_EventPopoNotify, 0)
    LinkMsg(g_EventMailSystemNfy, 0 )
    LinkMsg(g_EventHintViewClosed, 0 )
    LinkMsg(g_EventChangeClassAuthorityChangedNfy, 0)

    Show(False)
    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CHintSideIconGui::Destroy")

    m_helpHintConditionCheck.Destroy()

    while m_vecHelpHint.empty() == False:
        pHint = m_vecHelpHint.back()
        NTL_DELETE( pHint )
        m_vecHelpHint.pop_back()

    UnLinkMsg(g_EventRegSideHintIcon)
    UnLinkMsg(g_EventPopoNotify)
    UnLinkMsg(g_EventMailSystemNfy)
    UnLinkMsg(g_EventHintViewClosed)
    UnLinkMsg(g_EventChangeClassAuthorityChangedNfy)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    m_feEffect.Update( fElapsed )

#
# \brief HandleEvents
def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CHintSideIconGui::HandleEnvets")

    # Hint를 등록 하고 포포 아이콘을 보여준다.
    # ShowHint(); 내부에서 힌트의 갯수를 업데이트 한다.
    if msg.Id == g_EventRegSideHintIcon:
        pHintData = SNtlEventRegSideHintIcon(msg.pData)

        pHelpHint = NTL_NEW CHelpHint( pHintData.uiEventType, pHintData.uiTableIndex, CHint.eHINT_TYPE_HELP )
        m_vecHelpHint.push_back( CHint( pHelpHint ) )

        ShowHint()

        # HintType이 HINTICON_HELP 라면 링크된 도움말을 열어준다.
        if pHintData.uiEventType == HINTICON_HELP:
            CDboEventGenerator.OpenHelpWindow(pHintData.uiTableIndex)
        # else if (pHintData->uiEventType == HINTICON_GUIDE)
        # {
        # pHelpHint->SetType( CHint::eHINT_TYPE_GUIDE );
        # CGuideHintTable*	pGuide		= API_GetTableContainer()->GetGuideHintTable();
        # sGUIDE_HINT_TBLDAT* pGuideData	= (sGUIDE_HINT_TBLDAT*)pGuide->FindData(pHelpHint->GetTableIndex());
        # if (pGuideData && pGuideData->bAutoShow)
        # {
        # ShowHintView();
        # }
        # }

        Logic_PlayGUISound(GSD_SYSTEM_WINDOW_ALREAT)
    elif msg.Id == g_EventPopoNotify:
        pData = SNtlEventPopoNotify(msg.pData)

        pStringHint = NTL_NEW CStringHint( pData.pwcTitle, pData.pwcBuffer, pData.bImmediate, pData.fLifeTime, CHint.eHINT_TYPE_STRING )
        m_vecHelpHint.push_back( CHint( pStringHint ) )

        ShowHint()

        if pData.bImmediate:
            ShowHintView()

        Logic_PlayGUISound(GSD_SYSTEM_WINDOW_ALREAT)
    # Newmail Check
    elif msg.Id == g_EventMailSystemNfy:
        pEvent = SNtlEventMailSystemNfy( msg.pData )

        # Return if not new
        if pEvent.uiNotifyType != CNtlMailSystem.MAILSYSTEM_NOTIFY_TYPE_NEWMAIL:
            return

        pStringHint = NTL_NEW CStringHint( GetDisplayStringManager().GetString( "DST_SIDEICON_HINT_NEWMAIL_TITLE" ), GetDisplayStringManager().GetString( "DST_SIDEICON_HINT_NEWMAIL_TEXT" ), True, dSTRING_HINT_TIME_NEWMAIL, CHint.eHINT_TYPE_STRING )
        m_vecHelpHint.push_back( CHint( pStringHint ) )

        ShowHint()
        ShowHintView()

        Logic_PlayGUISound(GSD_SYSTEM_WINDOW_ALREAT)
    elif msg.Id == g_EventChangeClassAuthorityChangedNfy:
        pData = SNtlEventChangeClassAuthorityChanged(msg.pData)

        # 전직 가능 처리
        if pData.bCanChangeClass:
            pStringHint = NTL_NEW CStringHint( GetDisplayStringManager().GetString( "DST_SIDEICON_HINT_CLASS_CHANGE_TITLE" ), GetDisplayStringManager().GetString( "DST_SIDEICON_HINT_CLASS_CHANGE_TEXT" ), True, dSTRING_HINT_TIME_NEWMAIL, CHint.eHINT_TYPE_STRING )
            m_vecHelpHint.push_back( CHint( pStringHint ) )

            ShowHint()
            ShowHintView()
    elif msg.Id == g_EventHintViewClosed:
        # 지우고 출력한다.
        if not m_vecHelpHint.empty():
            pHint = m_vecHelpHint.back()

            NTL_DELETE( pHint )
            m_vecHelpHint.pop_back()

            if UpdateHint():
                ShowHintView()
            else:
                HideHint()

    NTL_RETURNVOID()

#
# \brief Update Hint
# 현재 남아있는 힌트들의 갯수를 체크하여 출력한다.
# \return 힌트가 있는지 없는지의 여부( TRUE : 힌트 남아있음, FALSE : 힌트 없음 )
def UpdateHint(self) -> "RwBool":
    if m_vecHelpHint.empty():
        m_pIconButton.ClearText()
        return False

    strText = [None] * 256  # was wchar_t[256]
    swprintf_s(strText, 256, L"%d", m_vecHelpHint.size())
    m_pIconButton.SetText(strText)
    return True

#
# \brief Show PoPo Icon
def ShowHint(self) -> None:
    if UpdateHint():
        GetNtlGuiManager().AddUpdateFunc( self )
        m_feEffect.StartProc( True )
        Show(True)

#
# \brief Hide Popo icon when hint is empty.
def HideHint(self) -> None:
    if not UpdateHint():
        GetNtlGuiManager().RemoveUpdateFunc( self )
        m_feEffect.EndProc()
        Show(False)

#
# \brief 사이드뷰가 닫길때 호출
def OnSideViewClosed(self) -> None:
    HideHint()

#
# \brief 포포 아이콘을 클릭하였을 때 호출
def OnIconButtonClicked(self, pComponent) -> None:
    eType = CSideIconGui.GetInstance().GetPresentView()
    if eType == SIDEVIEW_HINT_HELP or eType == SIDEVIEW_HINT_GUIDE or eType == SIDEVIEW_HINT_STRING:
        pView = CSideIconGui.GetInstance().GetSideView( eType )
        pView.OnSideViewClose()
    else:
        ShowHintView()

#
# \brief 힌트의 사이드 뷰를 보여준다.
def ShowHintView(self) -> None:
    # 힌트가 있을때만 보여준다.
    if not m_vecHelpHint.empty():
        pHint = m_vecHelpHint.back()

        match pHint.GetType():
            case CHint::
                eHINT_TYPE_HELP:
                    pass  # TODO(snake): port the rest of this
                pHelpHint = CHelpHint( pHint )
                pHelpData = API_GetTableContainer().GetHelpTable().FindData(pHelpHint.GetTableIndex())
                if pHelpData:
                    CSideIconGui.GetInstance().OpenSideView(self, SIDEVIEW_HINT_HELP, pHelpData)
            break
            case CHint::
                eHINT_TYPE_GUIDE:
                    pass  # TODO(snake): port the rest of this
                pHelpHint = CHelpHint( pHint )
                pGuide = API_GetTableContainer().GetGuideHintTable()
                pGuideData = pGuide.FindData( pHelpHint.GetTableIndex() )
                if pGuideData:
                    CSideIconGui.GetInstance().OpenSideView(self, SIDEVIEW_HINT_GUIDE, pGuideData)
            break
            case CHint::
                eHINT_TYPE_STRING:
                    pass  # TODO(snake): port the rest of this
                pStringHint = CStringHint( pHint )
                CSideIconGui.GetInstance().OpenSideView( self, SIDEVIEW_HINT_STRING, pStringHint )
            break
            case _:
                break

def OnPaint(self) -> None:
    m_feEffect.Render()

def OnMove(self, nOldX, nOldY) -> None:
    rect = m_pThis.GetScreenRect()

    RwInt32 nCenterX, nCenterY
    surface = m_feEffect.GetSurface()
    surface.m_Original.rtRect.GetCenterPosition( nCenterX, nCenterY )
    m_feEffect.SetCenterPos( rect.left + nCenterX, rect.top + nCenterY )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CHelpHintSideViewGui
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief 생성자
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)
    def m_pHelpHintTitle(arg0) -> ",":
        , m_pHelpHintText(None),
m_pCloseButton(None)
def m_pOpenButton(arg0) -> ",":
    def m_pHelpHintData(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

#
# \brief 소멸자
def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CHelpHintSideViewGui::Create")

    if not CNtlPLGui.Create("", "gui\\HelpHintSideView.srf", "gui\\HelpHintSideView.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pHelpHintTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pHelpHintText = (gui.CStaticBox*)GetComponent("stbText")
    m_pOpenButton = (gui.CButton*)GetComponent("btnOpen")
    m_pCloseButton = (gui.CButton*)GetComponent("btnClose")


    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("HelpHintSideView.srf", "srfDialogBackUp"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("HelpHintSideView.srf", "srfDialogBackCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("HelpHintSideView.srf", "srfDialogBackDown"))
    m_BackPanel.SetSize(43, 43)
    m_BackPanel.SetPositionfromParent(0, 0)

    m_slotMove = m_pThis.SigMove().Connect(self, CHelpHintSideViewGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CHelpHintSideViewGui.OnPaint)
    m_slotOpenButtonClicked = m_pOpenButton.SigClicked().Connect(self, CHelpHintSideViewGui.OnOpenButtonClicked)
    m_slotCloseButtonClicked = m_pCloseButton.SigClicked().Connect(self, CHelpHintSideViewGui.OnCloseButtonClicked)

    m_pOpenButton.SetText(GetDisplayStringManager().GetString("DST_SIDEICON_HINT_HELP_MORE"))

    Show(False)
    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CHelpHintSideViewGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CHelpHintSideViewGui::HandleEvents")

    NTL_RETURNVOID()

def OnMove(self, iOldX, iOldY) -> None:
    m_BackPanel.SetRect(m_pThis.GetScreenRect())

def OnPaint(self) -> None:
    m_BackPanel.Render()

def OnOpenButtonClicked(self, pComponent) -> None:
    CDboEventGenerator.OpenHelpWindow(m_pHelpHintData.tblidx)
    Show(False)

def OnCloseButtonClicked(self, pComponent) -> None:
    OnSideViewClose()

    CDboEventGenerator.HintSideViewClosed()

def OnSideViewLocate(self, rectSideIcon) -> None:
    iHeight = m_pHelpHintText.GetHeight() + dHINT_HELP_DEFAULT_HEIGHT

    m_pThis.SetHeight(iHeight)
    m_pThis.SetPosition(rectSideIcon.left - m_pThis.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - iHeight)

    iHeight -= dHINT_HELP_OPEN_POS_BY_BOTTOM
    m_pOpenButton.SetPosition(m_pOpenButton.GetPosition().left, iHeight)

def OnPressESC(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnSideViewOpen(self, pData) -> None:
    ShowHelpHint(pData)

def OnSideViewClose(self) -> None:
    Show(False)

def ShowHelpHint(self, pTableData) -> None:
    m_pHelpHintData = pTableData
    if pTableData:
        pTable = API_GetTableContainer().GetTextAllTable().GetHelpTbl()
        pPopoTable = API_GetTableContainer().GetTextAllTable().GetHelpPopoTbl()

        m_pHelpHintTitle.SetText(pTable.GetText(pTableData.dwHelpTitle).c_str())
        m_pHelpHintText.SetText(pPopoTable.GetText(pTableData.dwPopoHint).c_str())

        Show(True)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CGuideHintSideViewGui
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self, pName):
    m_pHtmlBox(None), m_pFlash(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CGuideHintSideViewGui::Create")

    if not CNtlPLGui.Create("", "gui\\GuideHintSideView.srf", "gui\\GuideHintSideView.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pCloseButton = (gui.CButton*)GetComponent("btnClose")
    m_pHtmlBox = (gui.CHtmlBox*)GetComponent("hbxHtml")
    m_pFlash = (gui.CFlash*)GetComponent("flaFlash")

    m_slotCloseButtonClicked = m_pCloseButton.SigClicked().Connect(self, CGuideHintSideViewGui.OnCloseButtonClicked)

    Show(False)
    NTL_RETURN(True)


def Destroy(self) -> None:
    NTL_FUNCTION("CGuideHintSideViewGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    m_pFlash.Update(fElapsed)

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CGuideHintSideViewGui::HandleEvents")

    NTL_RETURNVOID()

def OnCloseButtonClicked(self, pComponent) -> None:
    OnSideViewClose()

    CDboEventGenerator.HintSideViewClosed()

def OnSideViewLocate(self, rectSideIcon) -> None:
    if not m_pGuideHintData:
        Show(False)
        return

    uiLeft = 0
    uiTop = 0

    match m_pGuideHintData.byWidthPosition:
        case GUIDE_LEFT:
            uiLeft = 0
            break
        case GUIDE_CENTER:
            uiLeft = (GetDboGlobal().GetScreenWidth() - m_pThis.GetWidth()) / 2
            break
        case GUIDE_RIGHT:
            uiLeft = GetDboGlobal().GetScreenWidth() - m_pThis.GetWidth()
            break

    match m_pGuideHintData.byHeightPosition:
        case GUIDE_TOP:
            uiTop = 0
            break
        case GUIDE_MIDDLE:
            uiTop = (GetDboGlobal().GetScreenHeight() - m_pThis.GetHeight()) / 2
            break
        case GUIDE_BOTTOM:
            uiTop = GetDboGlobal().GetScreenHeight() - m_pThis.GetHeight()
            break

    m_pThis.SetPosition(uiLeft, uiTop)

def OnPressESC(self) -> None:
    OnSideViewClose()

def OnSideViewOpen(self, pData) -> None:
    pTableData = pData

    match pTableData.byType:
        case GUIDE_FLASH:
            OpenFlashBox(pTableData)
            break
        case GUIDE_HTML:
            OpenHtmlBox(pTableData)
            break

def OnSideViewClose(self) -> None:
    Show(False)
    GetNtlGuiManager().RemoveUpdateFunc( self )

def SetDialog(self, eGuideType) -> None:
    match eGuideType:
        case GUIDE_FLASH:
            m_pHtmlBox.Show( False )
            m_pFlash.Show( True )
            break
        case GUIDE_HTML:
            m_pHtmlBox.Show( True )
            m_pFlash.Show( False )
            break

def OpenHtmlBox(self, pTableData) -> None:
    SetDialog(GUIDE_HTML)
    m_pGuideHintData = pTableData

    m_pThis.SetPosition(CRectangle(0, 0, pTableData.wWidthSize, pTableData.wHeightSize))
    m_pHtmlBox.SetPosition(CRectangle(5, 5, pTableData.wWidthSize - 10, pTableData.wHeightSize - 20 - 5))
    m_pCloseButton.SetPosition(pTableData.wWidthSize - 12 - 10, pTableData.wHeightSize - 12 - 10)

    acBuffer = [None] * 1024  # was CHAR[1024]
    # #ifdef dHINTSIDEICON_DEBUG  (preprocessor? i barely know her)
    sprintf_s(acBuffer, 1024, "%s%s", dHINT_HTML_DIRECTORY_GUIDE, "test.htm")
    # #else
    sprintf_s(acBuffer, 1024, "%s%s", dHINT_HTML_DIRECTORY_GUIDE, pTableData.szResource)
    # #endif

    m_pHtmlBox.Clear()
    m_pHtmlBox.SetHtmlFromFile(acBuffer)
    Show(True)

def OpenFlashBox(self, pTableData) -> None:
    SetDialog(GUIDE_FLASH)
    m_pGuideHintData = pTableData

    CRectangle rectPosition(0, 0, pTableData.wWidthSize, pTableData.wHeightSize)

    m_pThis.SetPosition(rectPosition)

    m_pFlash.Load( pTableData.szResource )  # 로딩 부분은 이벤트 받는 곳으로 옮겨야 함. by Peessi.
    m_pFlash.SetPosition(rectPosition)
    m_pFlash.PlayMovie( True )
    m_pFlash.RestartMovie()

    GetNtlGuiManager().AddUpdateFunc( self )

    Show(True)

#//////////////////////////////////////////////////////////////////////////
# CStringHintSideViewGui
#//////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)
    ,m_pStringHintTitle(None)
,m_pStringHintText(None)
,m_pCloseButton(None)
,m_fLifeTime(0.0)
,m_fCurrentTime(0.0)
,m_bNotifyShow(False)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CStringHintSideViewGui::Create")

    if not CNtlPLGui.Create("", "gui\\StringHintSideView.srf", "gui\\StringHintSideView.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pStringHintTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pStringHintText = (gui.CStaticBox*)GetComponent("stbText")
    m_pCloseButton = (gui.CButton*)GetComponent("btnClose")


    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("StringHintSideView.srf", "srfDialogBackUp"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("StringHintSideView.srf", "srfDialogBackCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("StringHintSideView.srf", "srfDialogBackDown"))
    m_BackPanel.SetSize(200, 124)
    m_BackPanel.SetPositionfromParent(0, 0)

    m_slotMove = m_pThis.SigMove().Connect(self, CStringHintSideViewGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CStringHintSideViewGui.OnPaint)
    m_slotCloseButtonClicked = m_pCloseButton.SigClicked().Connect(self, CStringHintSideViewGui.OnCloseButtonClicked)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CStringHintSideViewGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CStringHintSideViewGui::HandleEvents")

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    if m_bNotifyShow:
        m_fCurrentTime += fElapsed

        if m_fCurrentTime > m_fLifeTime:
            # 닫아준다.
            OnSideViewClose()

            CDboEventGenerator.HintSideViewClosed()

def OnPaint(self) -> None:
    m_BackPanel.Render()

def OnMove(self, iOldX, iOldY) -> None:
    m_BackPanel.SetRect(m_pThis.GetScreenRect())

def OnCloseButtonClicked(self, pComponent) -> None:
    OnSideViewClose()

    CDboEventGenerator.HintSideViewClosed()

def OnPressESC(self) -> None:
    OnSideViewClose()

    CDboEventGenerator.HintSideViewClosed()

def OnSideViewOpen(self, pData) -> None:
    pStringHint = pData

    ShowStringHint( pStringHint.GetTitle(), pStringHint.GetBuffer() )

    m_fLifeTime = pStringHint.GetLifeTime()

    if pStringHint.GetImmdiate() and pStringHint.GetLifeTime() > 0.0:
        StartStringHint()

def OnSideViewClose(self) -> None:
    Show(False)
    EndStringHint()

def OnSideViewLocate(self, rectSideIcon) -> None:
    iHeight = m_pStringHintText.GetHeight() + dHINT_HELP_DEFAULT_HEIGHT

    m_pThis.SetHeight(iHeight)
    m_pThis.SetPosition(rectSideIcon.left - m_pThis.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - iHeight)

    iHeight -= dHINT_HELP_OPEN_POS_BY_BOTTOM

def StartStringHint(self) -> None:
    m_bNotifyShow = True
    m_fCurrentTime = 0.0
    GetNtlGuiManager().AddUpdateFunc( self )

def EndStringHint(self) -> None:
    m_bNotifyShow = False
    m_fCurrentTime = 0.0
    GetNtlGuiManager().RemoveUpdateFunc( self )
    Show(False)

def ShowStringHint(self, pwcTitle, pwcText) -> None:
    m_pStringHintTitle.SetText( pwcTitle )
    m_pStringHintText.SetText( pwcText )

    Show(True)
