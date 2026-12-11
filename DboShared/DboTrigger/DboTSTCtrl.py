# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSTCtrl.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSTCtrl.cpp` (1439 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSTCtrl import *  # noqa: F403 (it is fine)
from DboTSTRecv import *  # noqa: F403 (it is fine)
from DboTSTAgency import *  # noqa: F403 (it is fine)
from DboTSContStart import *  # noqa: F403 (it is fine)
from DboTSContGCond import *  # noqa: F403 (it is fine)
from DboTSContEnd import *  # noqa: F403 (it is fine)
from DboTSContGAct import *  # noqa: F403 (it is fine)
from DboTSActETimerS import *  # noqa: F403 (it is fine)
from DboTSActETimerE import *  # noqa: F403 (it is fine)


#
# Quest controller


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_pParent = 0

        m_uiCurState = 0
        m_pCurTSP = 0
        memset( m_sSSM, 0xff, len(m_sSSM) )
        m_uiTWPeriod = 0
        m_uiTWStart = 0

        m_byEventType = 0xff
        m_uiEventData = 0xffffffff

        m_eEvtGenType = eEVENT_GEN_TYPE_INVALID
        m_uiEvtGenId = 0xffffffff

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self) -> None:
    SetError()
    CNtlTSLog.Log( "Not implemented. [%s]", TS_CODE_TRACE() )

def CanProgressClickObject(self, uiObjId) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_CLICK_OBJECT )
    SetEventGenId( uiObjId )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressCollisionObject(self, uiObjId) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_COL_OBJECT )
    SetEventGenId( uiObjId )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressClickNPC(self, uiNPCId) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_CLICK_NPC )
    SetEventGenId( uiNPCId )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressItemUse(self, uiItemIdx, pdefItemTargetList) -> "bool":
    if None == pdefItemTargetList:
        return False
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_ITEM_USE )
    SetEventGenId( uiItemIdx )
    SetEventGenItemTargetInfo( pdefItemTargetList )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressItemGet(self, uiItemIdx) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_ITEM_GET )
    SetEventGenId( uiItemIdx )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressItemEquip(self, uiItemIdx) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_ITEM_EQUIP )
    SetEventGenId( uiItemIdx )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressScoutUse(self, uiItemIdx, pTargetInfo) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_SCOUT_USE )
    SetEventGenId( uiItemIdx )
    SetEventGenScouterUseTargetInfo( pTargetInfo )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressRcvSvrEvt(self, uiEvtID) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_RCV_SVR_EVT )
    SetEventGenId( uiEvtID )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressSkillUse(self, uiSkillIdx, psSkillUseInfo) -> "bool":
    if None == psSkillUseInfo:
        return False
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_SKILL_USE )
    SetEventGenId( uiSkillIdx )
    SetEventGenSkillUseInfo( psSkillUseInfo )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressColRgn(self, pColRgnData) -> "bool":
    if None == pColRgnData:
        return False
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_COL_REGION )
    SetEventGenColRgnInfo( pColRgnData )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressRB(self, uiRBTblIdx, psRBData) -> "bool":
    if None == psRBData:
        return False
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_RB )
    SetEventGenId( uiRBTblIdx )
    SetEventGenRBData( psRBData )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressClickMob(self, uiMobGroupID, pMobTargetData) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_CLICK_MOB )
    SetEventGenId( uiMobGroupID )
    SetEventGenMobTargetData( pMobTargetData )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressBindStone(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_BIND_STONE )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressSearchQuest(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_SEARCH_QUEST )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressItemUpgrade(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_ITEM_UPGRADE )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressTeleport(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_TELEPORT )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressBudokai(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_BUDOKAI )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressSlotMachine(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_SLOTMACHINE )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressHoipoiMix(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_HOIPOIMIX )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressPrivateShop(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_PRIVATESHOP )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressFreeBattle(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_FREEBATTLE )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressItemIdentity(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_ITEMIDENTITY )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressUseMail(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_USEMAIL )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressParty(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not ( m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl( self )
    sTParam.SetAgency( GetParent() )

    SetEventGenType( eEVENT_GEN_TYPE_PARTY )

    tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam )

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressFLink(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not (m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl(self)
    sTParam.SetAgency(GetParent())

    SetEventGenType(eEVENT_GEN_TYPE_FLINK)

    tsResult = GetTrigger().RunTarget(NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam)

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressClickSideIcon(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not (m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl(self)
    sTParam.SetAgency(GetParent())

    SetEventGenType(eEVENT_GEN_TYPE_CLICK_SIDEICON)

    tsResult = GetTrigger().RunTarget(NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam)

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressLevelCheck(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not (m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl(self)
    sTParam.SetAgency(GetParent())

    SetEventGenType(eEVENT_GEN_TYPE_LEVELCHECK)

    tsResult = GetTrigger().RunTarget(NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam)

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressQuest(self) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not (m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl(self)
    sTParam.SetAgency(GetParent())

    SetEventGenType(eEVENT_GEN_TYPE_QUEST)

    tsResult = GetTrigger().RunTarget(NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam)

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False

def CanProgressDialogOpen(self, uiDialogOpenType) -> "bool":
    if IsCSComunication():
        return False
    if IsClientWait():
        return False
    if IsSvrWait():
        return False
    if IsFailed():
        return False
    if IsError():
        return False
    if IsExitState():
        return False
    if IsTimeWait():
        return False
    if IsSvrComAfterClientWait():
        return False
    if not IsContSyncQueueEmpty():
        return False
    if None == m_pCurTSP:
        return False
    if not (m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or m_pCurTSP.GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD):
        return False

    sTParam: "sTRUN_PARAM" = None
    sTParam.SetControl(self)
    sTParam.SetAgency(GetParent())

    SetEventGenType(eEVENT_GEN_TYPE_DIALOGOPEN)
    SetEventGenId(uiDialogOpenType)  # the receiver checks it against the dialog open type of the event

    tsResult = GetTrigger().RunTarget(NTL_TS_MAIN_GROUP_ID, m_pCurTSP.GetID(), GetParent().GetRecv(), sTParam)

    ClearAllEventGenInfo()

    return NTL_TSRESULT_TYPE_SUCCESS == tsResult ? True : False


def SetParent(self, pParent) -> None:
    m_pParent = pParent

def SetCurState(self, uiState) -> None:
    if (m_uiCurState & eTS_PROG_STATE_PROGRESS_FAILED) and not (uiState & eTS_PROG_STATE_PROGRESS_FAILED):
        SetFailed( False )
    elif not (m_uiCurState & eTS_PROG_STATE_PROGRESS_FAILED) and (uiState & eTS_PROG_STATE_PROGRESS_FAILED):
        SetFailed( True )

    if (m_uiCurState & eTS_PROG_STATE_ERROR_BLOCK) and not (uiState & eTS_PROG_STATE_ERROR_BLOCK):
        SetError( False )
    elif not (m_uiCurState & eTS_PROG_STATE_ERROR_BLOCK) and (uiState & eTS_PROG_STATE_ERROR_BLOCK):
        SetError( True )

    if (m_uiCurState & eTS_PROG_STATE_CLEARED) and not (uiState & eTS_PROG_STATE_CLEARED):
        SetCleared( False )
    elif not (m_uiCurState & eTS_PROG_STATE_CLEARED) and (uiState & eTS_PROG_STATE_CLEARED):
        SetCleared( True )

    if (m_uiCurState & eTS_PROG_STATE_EXIT) and not (uiState & eTS_PROG_STATE_EXIT):
        SetExitState( False )
    elif not (m_uiCurState & eTS_PROG_STATE_EXIT) and (uiState & eTS_PROG_STATE_EXIT):
        SetExitState( True )

    if (m_uiCurState & eTS_PROG_STATE_CS_COM_WAIT) and not (uiState & eTS_PROG_STATE_CS_COM_WAIT):
        SetCSComunication( False )
    elif not (m_uiCurState & eTS_PROG_STATE_CS_COM_WAIT) and (uiState & eTS_PROG_STATE_CS_COM_WAIT):
        SetCSComunication( True )

    if (m_uiCurState & eTS_PROG_STATE_CLIENT_COM_WAIT) and not (uiState & eTS_PROG_STATE_CLIENT_COM_WAIT):
        SetClientWait( False )
    elif not (m_uiCurState & eTS_PROG_STATE_CLIENT_COM_WAIT) and (uiState & eTS_PROG_STATE_CLIENT_COM_WAIT):
        SetClientWait( True )

    if (m_uiCurState & eTS_PROG_STATE_SVR_COM_WAIT) and not (uiState & eTS_PROG_STATE_SVR_COM_WAIT):
        SetSvrWait( False )
    elif not (m_uiCurState & eTS_PROG_STATE_SVR_COM_WAIT) and (uiState & eTS_PROG_STATE_SVR_COM_WAIT):
        SetSvrWait( True )

    if (m_uiCurState & eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT) and not (uiState & eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT):
        SetSvrComAfterClientWait( False )
    elif not (m_uiCurState & eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT) and (uiState & eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT):
        SetSvrComAfterClientWait( True )

    if (m_uiCurState & eTS_PROG_STATE_ESCORT) and not (uiState & eTS_PROG_STATE_ESCORT):
        SetEscort( False )
    elif not (m_uiCurState & eTS_PROG_STATE_ESCORT) and (uiState & eTS_PROG_STATE_ESCORT):
        SetEscort( True )

    if (m_uiCurState & eTS_PROG_STATE_SVR_EVT_WORLD_RANGE) and not (uiState & eTS_PROG_STATE_SVR_EVT_WORLD_RANGE):
        SetSvrEvtWorldRange( False )
    elif not (m_uiCurState & eTS_PROG_STATE_SVR_EVT_WORLD_RANGE) and (uiState & eTS_PROG_STATE_SVR_EVT_WORLD_RANGE):
        SetSvrEvtWorldRange( True )

    if (m_uiCurState & eTS_PROG_STATE_WPS_MODE) and not (uiState & eTS_PROG_STATE_WPS_MODE):
        SetWPSMode( False )
    elif not (m_uiCurState & eTS_PROG_STATE_WPS_MODE) and (uiState & eTS_PROG_STATE_WPS_MODE):
        SetWPSMode( True )

    if (m_uiCurState & eTS_PROG_STATE_USER_OUT_FAILED_WPS) and not (uiState & eTS_PROG_STATE_USER_OUT_FAILED_WPS):
        SetUserOutFailedWPS( False )
    elif not (m_uiCurState & eTS_PROG_STATE_USER_OUT_FAILED_WPS) and (uiState & eTS_PROG_STATE_USER_OUT_FAILED_WPS):
        SetUserOutFailedWPS( True )

def AttachExceptionTimer(self, tcId, taId, uiCurTime, uiRemainTime) -> None:
    pCont = GetTrigger().GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( tcId )
    if 0 == pCont:
        CNtlTSLog.Log( "Can not attach the exception timer. Info[%d, %d, %d]. [%s]", GetTrigger().GetID(), tcId, taId, TS_CODE_TRACE() )
        return
    pEntity = pCont.FindChildEntity( taId )
    if 0 == pEntity:
        CNtlTSLog.Log( "Can not attach the exception timer. Info[%d, %d, %d]. [%s]", GetTrigger().GetID(), tcId, taId, TS_CODE_TRACE() )
        return
    if not pEntity.IsDerivedClass( "CDboTSActETimerS" ):
        CNtlTSLog.Log( "Attach delete only the exception timer. Info[%d, %d, %d, %s]. [%s]", GetTrigger().GetID(), tcId, taId, pEntity.GetClassName(), TS_CODE_TRACE() )
        return

    stExceptTimer: "sEXCEPTION_TIMER" = None
    stExceptTimer.tcId = tcId
    stExceptTimer.taId = taId
    stExceptTimer.uiCurTime = uiCurTime
    stExceptTimer.uiRemainTime = uiRemainTime
    stExceptTimer.pActExceptTimer = pEntity

    uiKey = MAKE_EXCEPTION_TIMER_KEY( tcId, taId )
    m_defExceptTimerSlot[uiKey] = stExceptTimer

def DetachExceptionTimer(self, tcId, taId) -> None:
    uiKey = MAKE_EXCEPTION_TIMER_KEY( tcId, taId )

    it = m_defExceptTimerSlot.find( uiKey )
    if it != m_defExceptTimerSlot.end():
        m_defExceptTimerSlot.erase( it )

def UpdateExceptionTimer(self) -> None:
    if IsError():
        return
    if IsFailed():
        return

    nRemainTime: "__int64" = None

    it = m_defExceptTimerSlot.begin()
    while True:  # was: for(; it != m_defExceptTimerSlot.end(); ++it)  TODO(snake): figure out what this loop does
        stTimer = it.second

        uiOldTime = stTimer.uiCurTime
        stTimer.uiCurTime = GetCurTime()

        nRemainTime = stTimer.uiRemainTime
        nRemainTime -= (stTimer.uiCurTime - uiOldTime)

        # 시간 제한은 한번만 호출되도록 한다
        if stTimer.pActExceptTimer.GetTimerSort() == eEXCEPT_TIMER_SORT_LIMIT_TIMER:
            if 0xffffffff == stTimer.uiRemainTime:
                continue

            if nRemainTime <= 0:
                if IfInterestingDoExceptionGroup( stTimer.pActExceptTimer.GetTGId() ):
                    AttachUpdateExceptionGroup( stTimer.pActExceptTimer.GetTGId() )

                stTimer.uiRemainTime = 0xffffffff
            else:
                stTimer.uiRemainTime -= (stTimer.uiCurTime - uiOldTime)
        # 시간 제한 타이머를 제외한 타이머는 주기적으로 호출된다
        else:
            if nRemainTime <= 0:
                if IfInterestingDoExceptionGroup( stTimer.pActExceptTimer.GetTGId() ):
                    AttachUpdateExceptionGroup( stTimer.pActExceptTimer.GetTGId() )

                stTimer.uiRemainTime = stTimer.pActExceptTimer.GetTime()
            else:
                stTimer.uiRemainTime -= (stTimer.uiCurTime - uiOldTime)

    UpdateExceptionGroup()

def GetTimeLimitInfo(self) -> "CDboTSTCtrl.sEXCEPTION_TIMER":
    it = m_defExceptTimerSlot.begin()
    while True:  # was: for(; it != m_defExceptTimerSlot.end(); ++it)  TODO(snake): figure out what this loop does
        if it.second.pActExceptTimer.GetTimerSort() == eEXCEPT_TIMER_SORT_LIMIT_TIMER:
            return &it.second

    return 0

def SetSSM(self, eSSMId, uiVal) -> None:
    m_sSSM.auiSSM[eSSMId] = uiVal

def AddContSyncQueue(self, tcId, taId) -> None:
    wSyncKey = MAKE_EXCEPTION_TIMER_KEY( tcId, taId )
    m_sSyncQueue.defContSyncQueue[wSyncKey] = wSyncKey

def DelContSyncQueue(self, tcId, taId) -> None:
    if IsContSyncQueueEmpty():
        return

    wSyncKey = MAKE_EXCEPTION_TIMER_KEY( tcId, taId )

    it = m_sSyncQueue.defContSyncQueue.find( wSyncKey )
    if it != m_sSyncQueue.defContSyncQueue.end():
        m_sSyncQueue.defContSyncQueue.erase( it )

def StartTimeWait(self, uiTime) -> None:
    if not IsTimeWait():
        m_uiTWPeriod = uiTime
        m_uiTWStart = GetCurTime()
    else:
        if (uiTime - m_uiTWPeriod) > 0:
            m_uiTWPeriod = uiTime

def GetEventType(self) -> "char":
    return m_byEventType

def GetEventData(self) -> "int":
    return m_uiEventData

def SetEventData(self, byEventType, uiEventData) -> None:
    m_byEventType = byEventType
    m_uiEventData = uiEventData

def InitEventData(self) -> None:
    m_byEventType = 0xff
    m_uiEventData = 0xffffffff

def SetEventGenType(self, eEvtGenType) -> None:
    m_eEvtGenType = eEvtGenType

def SetEventGenId(self, uiEvtGenId) -> None:
    m_uiEvtGenId = uiEvtGenId

def SetEventGenScouterUseTargetInfo(self, psTargetInfo) -> None:
    if psTargetInfo:
        m_sScouterUseTargetInfo = *psTargetInfo
    else:
        m_sScouterUseTargetInfo.Clear()

def SetEventGenSkillUseInfo(self, psSkillUseInfo) -> None:
    if psSkillUseInfo:
        m_sSkillUserInfo = *psSkillUseInfo
    else:
        m_sSkillUserInfo.byRpBonusType = 0xff
        m_sSkillUserInfo.defSkillTargetList.clear()

def SetEventGenItemTargetInfo(self, pdefItemTargetList) -> None:
    if pdefItemTargetList:
        m_defItemTargetList = *pdefItemTargetList
    else:
        m_defItemTargetList.clear()

def SetEventGenColRgnInfo(self, pColRgnData) -> None:
    if pColRgnData:
        m_sColRgnData = *pColRgnData
    else:
        m_sColRgnData.Clear()

def SetEventGenRBData(self, pRBData) -> None:
    if pRBData:
        m_sRBData = *pRBData
    else:
        m_sRBData.Clear()

def SetEventGenMobTargetData(self, pMobTargetData) -> None:
    if pMobTargetData:
        m_sMobTargetData = *pMobTargetData
    else:
        m_sMobTargetData.Clear()

def ClearAllEventGenInfo(self) -> None:
    m_eEvtGenType = eEVENT_GEN_TYPE_INVALID
    m_uiEvtGenId = 0xffffffff
    m_sScouterUseTargetInfo.Clear()
    m_sSkillUserInfo.byRpBonusType = 0xff
    m_sSkillUserInfo.defSkillTargetList.clear()
    m_defItemTargetList.clear()
    m_sColRgnData.Clear()
    m_sRBData.Clear()

def GetCurTime(self) -> "int":
    return GetTickCount()

def AttachUpdateExceptionGroup(self, tgId) -> None:
    # 기존에 등록된 그룹이 존재하면 해당 그룹이 종료할 때 까지 기다려야 한다
    if m_defGroupUpdateList.end() != m_defGroupUpdateList.find( tgId ):
        return

    sInfo: "sGROPU_UPDATE_INFO" = None

    sInfo.pCurGroup = GetTrigger().GetGroup( tgId )
    if 0 == sInfo.pCurGroup:
        SetError()
        CNtlTSLog.Log( "Can not find TG id. Info[%d, %d], [%s]", GetTrigger().GetID(), tgId, TS_CODE_TRACE() )
        return

    sInfo.pCurCont = sInfo.pCurGroup.GetChildCont( START_CONTAINER_ID )
    if 0 == sInfo.pCurCont:
        SetError()
        CNtlTSLog.Log( "Can not find TC id. Info[%d, %d, %d], [%s]", GetTrigger().GetID(), tgId, START_CONTAINER_ID, TS_CODE_TRACE() )
        return

    sInfo.nActionRef = 0

    m_defGroupUpdateList[tgId] = sInfo

def UpdateTSStep(self) -> None:
    SetError()
    CNtlTSLog.Log( "Not implemented. [%s]", TS_CODE_TRACE() )

def UpdateExceptionGroup(self) -> None:
    pUpdateInfo: "sGROPU_UPDATE_INFO" = None

    for O in :iterator it = m_defGroupUpdateList.begin(); it != m_defGroupUpdateList.end();:
        pUpdateInfo = it.second

        # 현재 진행중인 컨테이너가 존재하지 않는 경우
        # Update list 에서 제거한다
        if None == pUpdateInfo.pCurCont:
            AutoDetachedUpdateExceptionGroup( it.second.pCurGroup )

            it = m_defGroupUpdateList.erase( it )
            continue
        else:
            # 현재 Exception group에 대한 기존 Action이 동작중인 경우는
            # 응답이 올때까지 대기 한다
            if pUpdateInfo.nActionRef > 0:
                it += 1
                continue

            sTParam: "sTRUN_PARAM" = None
            sTParam.SetControl( self )
            sTParam.SetAgency( GetParent() )

            match pUpdateInfo.pCurCont.GetEntityType():
                case DBO_CONT_TYPE_ID_CONT_START:
                    pStart = pUpdateInfo.pCurCont
                    tsResult = pStart.RunAll( GetParent().GetRecv(), sTParam )

                    if tsResult & NTL_TSRESULT_TYPE_ERROR:
                        SetError()
                        CNtlTSLog.Log( "TS exception progress is failed. Info[%d,%d,%d]. [%s]", GetTrigger().GetID(), pUpdateInfo.pCurGroup.GetID(), pStart.GetID(), TS_CODE_TRACE() )
                        break

                    if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
                        pUpdateInfo.pCurCont = pUpdateInfo.pCurGroup.GetChildCont( pStart.GetYesLinkID() )
                    else:
                        pUpdateInfo.pCurCont = pUpdateInfo.pCurGroup.GetChildCont( pStart.GetNoLinkID() )
                break
                case DBO_CONT_TYPE_ID_CONT_GCOND:
                    pCond = pUpdateInfo.pCurCont
                    tsResult = pCond.RunAll( GetParent().GetRecv(), sTParam )

                    if tsResult & NTL_TSRESULT_TYPE_ERROR:
                        SetError()
                        CNtlTSLog.Log( "TS exception progress is failed. Info[%d,%d,%d]. [%s]", GetTrigger().GetID(), pUpdateInfo.pCurGroup.GetID(), pCond.GetID(), TS_CODE_TRACE() )
                        break

                    if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
                        pUpdateInfo.pCurCont = pUpdateInfo.pCurGroup.GetChildCont( pCond.GetYesLinkID() )
                    else:
                        pUpdateInfo.pCurCont = pUpdateInfo.pCurGroup.GetChildCont( pCond.GetNoLinkID() )
                break
                case DBO_CONT_TYPE_ID_CONT_END:
                    pEnd = pUpdateInfo.pCurCont
                    tsResult = pEnd.RunAll( GetParent().GetRecv(), sTParam )

                    if tsResult & NTL_TSRESULT_TYPE_ERROR:
                        SetError()
                        CNtlTSLog.Log( "TS exception progress is failed. Info[%d,%d,%d]. [%s]", GetTrigger().GetID(), pUpdateInfo.pCurGroup.GetID(), pEnd.GetID(), TS_CODE_TRACE() )
                        break

                    pUpdateInfo.pCurCont = 0
                break
                case DBO_CONT_TYPE_ID_CONT_GACT:
                    pAct = pUpdateInfo.pCurCont

                    sTS_KEY sKey; sKey.Init()
                    sKey.tID = GetTrigger().GetID()
                    sKey.tgID = (pAct.GetParent()).GetID()
                    sKey.tcID = pAct.GetID()

                    BeginExceptionAction( sKey )

                    tsResult = pAct.RunAll( GetParent().GetRecv(), sTParam )

                    EndExceptionAction( sKey )

                    if tsResult & NTL_TSRESULT_TYPE_ERROR:
                        SetError()
                        CNtlTSLog.Log( "TS exception progress is failed. Info[%d,%d,%d]. [%s]", GetTrigger().GetID(), pUpdateInfo.pCurGroup.GetID(), pAct.GetID(), TS_CODE_TRACE() )
                        break

                    pUpdateInfo.pCurCont = pUpdateInfo.pCurGroup.GetChildCont( pAct.GetNextLinkID() )
                break

                case _:
                    SetError()
                    CNtlTSLog.Log( "Not supported container type. Info[%d,%d]. [%s]", GetTrigger().GetID(), pUpdateInfo.pCurGroup.GetID(), TS_CODE_TRACE() )
                    break

            it += 1

def AutoDetachedUpdateExceptionGroup(self, pAutoDetachedGroup) -> None:
    UNREFERENCED_PARAMETER( pAutoDetachedGroup )

def AddUpdateExceptionGroupActRef(self, tgId) -> None:
    it = m_defGroupUpdateList.find( tgId )

    if it != m_defGroupUpdateList.end():
        it.second.nActionRef += 1

def ReleaseUpdateExceptionGroupActRef(self, tgId) -> None:
    it = m_defGroupUpdateList.find( tgId )

    if it != m_defGroupUpdateList.end():
        it.second.nActionRef -= 1

def UpdateTimeWait(self) -> None:
    # 타임 대기 중이 아님
    if 0 == m_uiTWPeriod:
        return

    # 타임 대기 종료
    if GetCurTime() - m_uiTWStart > m_uiTWPeriod:
        m_uiTWPeriod = 0

def MoveTSP(self, arg1, pNextCont, bool) -> None:
    m_pCurTSP = pNextCont
