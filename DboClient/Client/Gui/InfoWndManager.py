# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/InfoWndManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/InfoWndManager.cpp` (286 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)

# Dbo
from Dbodef import *  # noqa: F403 (it is fine)
from InfoWindowGui import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from PortalGui import *  # noqa: F403 (it is fine)
from SkillCustomizeItem import *  # noqa: F403 (it is fine)

CInfoWndManager* CInfoWndManager.m_pInstance = None


def __init__(self, arg1):
    m_pInfoWnd = None

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CInfoWndManager::CreateInstance" )

    if not m_pInstance:
        m_pInstance = NTL_NEW CInfoWndManager
        NTL_ASSERT( m_pInstance, "CInfoWndManager::CreateInstance : Instance Allocate Fail" )

        m_pInstance.m_pInfoWnd = NTL_NEW CInfoWindowGui( "InfoWndGui" )
        NTL_ASSERT( m_pInstance.m_pInfoWnd, "CInfoWndManager::CreateInstance : InfoWnd Allocate Fail" )
        if not m_pInstance.m_pInfoWnd.Create():
            m_pInstance.m_pInfoWnd.Destroy()
            NTL_DELETE( m_pInstance.m_pInfoWnd )
            NTL_RETURN( False )
        CNtlPLGuiManager.GetInstance().AddGui( m_pInstance.m_pInfoWnd )

        m_pInstance.LinkEvent()

    NTL_RETURN( True )

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance:
        m_pInstance.UnLinkEvent()

        if m_pInstance.m_pInfoWnd:
            CNtlPLGuiManager.GetInstance().RemoveGui( m_pInstance.m_pInfoWnd )
            m_pInstance.m_pInfoWnd.Destroy()
            NTL_DELETE( m_pInstance.m_pInfoWnd )

        NTL_DELETE( m_pInstance )

def GetInstance(self, arg1) -> "CInfoWndManager":
    return m_pInstance

def ShowInfoWindow(self, bShow, eState=INFOWND_NOTSHOW */, nXPos=0 */, nYPos=0 */, pInstance=None */, eRequestGui=DIALOG_UNKNOWN */) -> "VOID":
    if GetPopupManager().IsVisiblePopupGui():
        return

    m_eWndState = eState
    m_eRequestGui = eRequestGui

    # 일단 지움.
    m_pInfoWnd.Show( False )

    if bShow:
        match eState:
            case INFOWND_ITEM:
                m_pInfoWnd.SetItemInfo( CNtlSobItem( pInstance ) )
            break
            case INFOWND_ITEM_DATA:
                pItemData = sITEM_DATA( pInstance )
                sItemProfile: "sITEM_PROFILE" = None

                sItemProfile.bNeedToIdentify = pItemData.bNeedToIdentify
                sItemProfile.byCurDur = pItemData.byCurrentDurability
                sItemProfile.byGrade = pItemData.byGrade
                sItemProfile.byPlace = pItemData.byPlace
                sItemProfile.byPos = pItemData.byPosition
                sItemProfile.byRank = pItemData.byRank
                sItemProfile.byStackcount = pItemData.byStackcount
                sItemProfile.tblidx = pItemData.itemNo
                sItemProfile.byBattleAttribute = pItemData.byBattleAttribute
                sItemProfile.byRestrictState = pItemData.byRestrictState
                sItemProfile.byDurationType = pItemData.byDurationType
                sItemProfile.nUseStartTime = pItemData.nUseStartTime
                sItemProfile.nUseEndTime = pItemData.nUseEndTime

                wcscpy_s(sItemProfile.awchMaker, NTL_MAX_SIZE_CHAR_NAME + 1, pItemData.awchMaker)
                memcpy(sItemProfile.sOptionSet, pItemData.sOptionSet, len(sITEM_OPTION_SET))

                m_pInfoWnd.SetProfileItemInfo( sItemProfile )
            break
            case INFOWND_PROFILE_ITEM:
                m_pInfoWnd.SetProfileItemInfo( sITEM_PROFILE( pInstance ) )
            break
            case INFOWND_TABLE_ITEM:
                m_pInfoWnd.SetTableItemInfo( sITEM_TBLDAT( pInstance ) )
            break
            case INFOWND_JUST_ITEM_NAME:
                m_pInfoWnd.SetJustItemNameInfo( sITEM_TBLDAT( pInstance ) )
            break
            case INFOWND_UNIDENTIFIED_ITEM:
                m_pInfoWnd.SetUnIdentifiedInfo()
            break
            case INFOWND_SKILL:
                m_pInfoWnd.SetSkillInfo( CNtlSobSkill( pInstance ) )
            break
            case INFOWND_NOTLEARN_SKILL:
                m_pInfoWnd.SetNotLearnSkillInfo( sSKILL_TBLDAT( pInstance ) )
            break
            case INFOWND_SKILLRQ:
                m_pInfoWnd.SetSkillRQInfo( RwInt32( pInstance ) )
            break
            case INFOWND_BUFF:
                m_pInfoWnd.SetBuffInfo( CNtlSobBuff( pInstance ) )
            break
            case INFOWND_HTBSKILL:
                m_pInfoWnd.SetHTBSkillInfo( CNtlSobHTBSkill( pInstance ) )
            break
            case INFOWND_NOTLEARN_HTBSKILL:
                m_pInfoWnd.SetNotLearnHTBSkillInfo( sHTB_SET_TBLDAT( pInstance ) )
            break
            case INFOWND_JUST_WTEXT:
                m_pInfoWnd.SetJustWTextInfo( WCHAR( pInstance ) )
            break
            case INFOWND_ACTIONSKILL:
                m_pInfoWnd.SetActionSkillInfo( CNtlSobActionSkill( pInstance ) )
            break
            case INFOWND_QUESTITEM:
                m_pInfoWnd.SetQuestItemInfo( sQUESTITEM_TBLDAT( pInstance ) )
            break
            case INFOWND_NOTSOBBUFF:
                m_pInfoWnd.SetBuffInfo( sSKILL_TBLDAT( pInstance ) )
            break
            case INFOWND_REWARD:
                m_pInfoWnd.SetRewardInfo( stINFOWND_REWARD( pInstance ) )
            break
            case INFOWND_FAKEBUFF:
                m_pInfoWnd.SetFakeBuffInfo( sNtlFakeBuff( pInstance ) )
            break
            case INFOWND_MINIMAP:
                m_pInfoWnd.SetMiniMapInfo( MINIMAPINFO_LIST( pInstance ) )
            break
            case INFOWND_PORTAL:
                pPortalToolTip = SPortalTooltip(pInstance)
                m_pInfoWnd.SetPortalInfo(pPortalToolTip.nPortalID, pPortalToolTip.ePortalIconType, pPortalToolTip.nZenny)
            break
            case INFOWND_FRIEND_LIST:  # 친구 리스트에서 세부 정보를 표시하기 위한 툴팁
                m_pInfoWnd.SetFriendInfo(sFriendMember(pInstance))
            break
            case INFOWND_UPGRADE:
                m_pInfoWnd.SetUpgradeInfo( stINFOWND_UPGRADE( pInstance ) )
            break
            case INFOWND_BATTLEATTRIBUTE:
                m_pInfoWnd.SetBattleAttributeDisplay( stINFOWND_BATTLEATTR( pInstance ) )
            break
            case INFOWND_BATTLEATTRIBUTE_ARMOR:
                m_pInfoWnd.SetBattleAttributeDisplay(stINFOWND_BATTLEATTR(pInstance))
            break
            case INFOWND_CHARTITLE_EFFECT:
                m_pInfoWnd.SetCharTitleEffectInfo(str(pInstance))
            break
            case INFOWND_WEIGHT:
                m_pInfoWnd.SetWeightInfo()
            break
            case INFOWND_QUEST_SEARCH:
                m_pInfoWnd.SetQuestSearch( QUEST_SEARCH_LIST( pInstance ) )
            break
            case INFOWND_QUEST_INDICATOR:
                pData = stINFOWND_QUESTINDICATOR( pInstance )
                m_pInfoWnd.SetQuestIndicateInfo( pData.uiQuestTitle, pData.uiQuestGoal )
            break
            case INFOWND_SKILL_SPUPGRADE:
                pData = stSkillUpgradeInfo( pInstance )
                m_pInfoWnd.SetSkillUpgradeInfo( pData )
            break
            case INFOWND_RECIPE:
                m_pInfoWnd.SetRecipeInfo( sITEM_RECIPE_TBLDAT( pInstance ) )
            break
            case INFOWND_HLS_ITEM:
                m_pInfoWnd.SetHlsItemInfo(sCASHITEM(pInstance))
            break
            # Mascot
            case INFOWND_MASCOT_INFO:
                m_pInfoWnd.SetMascotInfo(stMACOT_INFO(pInstance))
            break
            case INFOWND_MASCOT_SKILL_INFO:
                m_pInfoWnd.SetMascotSkillInfo(sSKILL_TBLDAT(pInstance))
            break
            case _:
                NTL_ASSERTFAIL( "CInfoWndManager::ShowInfoWindow : Invalid State" )
            return

        m_pInfoWnd.CalcPos( nXPos, nYPos )
        m_pInfoWnd.Show( True )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventToolTip:
        pData = SNtlEventToolTip(msg.pData)
        if pData and pData.bShow:
            RwInt32 nX, nY

            if pData.nX == 0 and pData.nY == 0:
                nX = CMouse.GetX()
                nY = CMouse.GetY()
            else:
                nX = pData.nX
                nY = pData.nY

            ShowInfoWindow(True, INFOWND_JUST_WTEXT, nX, nY, pData.wstrText.c_str())
        elif GetRequestGui() == DIALOG_UNKNOWN:
            ShowInfoWindow(False)
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( msg.pData )

        if pEvent.uiState == WORLD_STATE_EXIT:
            ShowInfoWindow(False)

def LinkEvent(self, arg1) -> "VOID":
    # Event Link
    LinkMsg(g_EventToolTip)
    LinkMsg(g_EventChangeWorldConceptState)

def UnLinkEvent(self, arg1) -> "VOID":
    # Event Unlink
    UnLinkMsg(g_EventToolTip)
    UnLinkMsg(g_EventChangeWorldConceptState)
