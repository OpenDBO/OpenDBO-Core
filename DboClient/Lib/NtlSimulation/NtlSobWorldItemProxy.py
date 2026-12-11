# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobWorldItemProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobWorldItemProxy.cpp` (248 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobWorldItemProxy import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from DragonBallTable import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

#// presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobWorldItem import *  # noqa: F403 (it is fine)
from NtlSobWorldItemAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)


WORLDITEM_MODELNAME_NORMAL = "I_DRP_01"
WORLDITEM_MODELNAME_SUPERIOR = "I_DRP_02"
WORLDITEM_MODELNAME_EXCELLENT = "I_DRP_07"
WORLDITEM_MODELNAME_RARE = "I_DRP_03"
WORLDITEM_MODELNAME_LEGENDARY = "I_DRP_04"
WORLDITEM_MODELNAME_ETC = "I_DRP_05"
WORLDITEM_MODELNAME_UNIDENTIFIED = "I_DRP_06"

WORLDITEM_MODELNAME_MONEY_SMALL = "I_DRP_11"
WORLDITEM_MODELNAME_MONEY_NORMAL = "I_DRP_12"
WORLDITEM_MODELNAME_MONEY_BIG = "I_DRP_13"

WORLDITEM_MODELNAME_DRANGONBALL_BASIC = "I_DRP_21"
WORLDITEM_MODELNAME_DRANGONBALL_NORMAL = "I_DRP_22"

ITEM_EVENT_MODEL = "I_DRP_40"

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_pWorldItem = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, uiCompType) -> "RwBool":
    CNtlSobProxy.Create(uiCompType)

    return True

# Human_Male
def Destroy(self, arg1) -> "VOID":
    DeletePLWorldItem()

    CNtlSobProxy.Destroy()


def HandleEvents(self, pMsg) -> "VOID":
    if pMsg.Id == g_EventSobCreate:
        CreatePLWorldItem( pMsg )
    elif pMsg.Id == g_EventSobGotFocus:
        m_pWorldItem.SetAddColor(40, 40, 40)
    elif pMsg.Id == g_EventSobLostFocus:
        m_pWorldItem.SetAddColor(0, 0, 0)

def CreatePLWorldItem(self, msg) -> "VOID":
    NTL_FUNCTION("CNtlSobWorldItemProxy::CreatePLWorldItem")

    szModelName = None
    pAttr = CNtlSobWorldItemAttr( m_pSobObj.GetSobAttr() )

    if pAttr.IsItem():
        if pAttr.IsIdentified():
            pTblDat = pAttr.GetItemTbl()

            if pAttr.IsDragonBall():
                # Handles the Dragon Ball type.
                pTblDat = pAttr.GetItemTbl()
                if not pTblDat:
                    return

                pDBTable = API_GetTableContainer().GetDragonBallTable()
                if not pDBTable:
                    return

                byType = pDBTable.GetDropItemType(pTblDat.tblidx)
                # NTL_ASSERT(byType != DRAGON_BALL_TYPE_NONE, __FUNCTION__ << "DragonBall Drop Type Invalid" );

                if byType == DRAGON_BALL_TYPE_NONE:  # by daneos
                    szModelName = WORLDITEM_MODELNAME_DRANGONBALL_BASIC
                elif byType == DRAGON_BALL_TYPE_BASIC:
                    szModelName = WORLDITEM_MODELNAME_DRANGONBALL_BASIC
                elif byType == DRAGON_BALL_TYPE_NORMAL:
                    szModelName = WORLDITEM_MODELNAME_DRANGONBALL_NORMAL
                else:
                    szModelName = WORLDITEM_MODELNAME_DRANGONBALL_NORMAL

                    # to do: set model-name depending on the amount of db stars
            else:
                if pTblDat.byItem_Type == ITEM_TYPE_EVENT_MASCOT_EXP_FOOD or pTblDat.byItem_Type == ITEM_TYPE_EVENT_MASCOT_FOOD or pTblDat.byItem_Type == ITEM_TYPE_EVENT_MASCOT_AUTO_FOOD or pTblDat.byItem_Type == ITEM_TYPE_EVENT_MASCOT_CHANGE_SKILL or pTblDat.byItem_Type == ITEM_TYPE_EVENT_MASCOT_LEVELUP:
                    szModelName = ITEM_EVENT_MODEL

                match pAttr.GetRank():
                    case ITEM_RANK_NOTHING:
                        szModelName = WORLDITEM_MODELNAME_ETC
                        break
                    case ITEM_RANK_NORMAL:
                        szModelName = WORLDITEM_MODELNAME_NORMAL
                        break
                    case ITEM_RANK_SUPERIOR:
                        szModelName = WORLDITEM_MODELNAME_SUPERIOR
                        break
                    case ITEM_RANK_EXCELLENT:
                        szModelName = WORLDITEM_MODELNAME_EXCELLENT
                        break
                    case ITEM_RANK_RARE:
                        szModelName = WORLDITEM_MODELNAME_RARE
                        break
                    case ITEM_RANK_LEGENDARY:
                        szModelName = WORLDITEM_MODELNAME_LEGENDARY
                        break
        else:
            szModelName = WORLDITEM_MODELNAME_UNIDENTIFIED
    elif pAttr.IsMoney():
        if pAttr.GetMoney() < 101:
            szModelName = WORLDITEM_MODELNAME_MONEY_SMALL
        elif pAttr.GetMoney() < 301:
            szModelName = WORLDITEM_MODELNAME_MONEY_NORMAL
        else:
            szModelName = WORLDITEM_MODELNAME_MONEY_BIG
    else:
        NTL_ASSERTFAIL( "World Item type is worng" )

    m_pWorldItem = CNtlPLItem( GetSceneManager().CreateEntity( PLENTITY_ITEM, szModelName ) )
    NTL_ASSERT( m_pWorldItem, "world item proxy is NULL  : " << szModelName )
    if not m_pWorldItem:
        NTL_RETURNVOID()

    m_pWorldItem.SetSerialID( m_pSobObj.GetSerialID() )

    NTL_RETURNVOID()

def DeletePLWorldItem(self, arg1) -> "VOID":
    # pl character destroy
    if m_pWorldItem:
        GetSceneManager().DeleteEntity( m_pWorldItem )
        m_pWorldItem = None

def AddWorld(self) -> None:
    if m_pWorldItem:
        m_pWorldItem.AddWorld()

def RemoveWorld(self) -> None:
    if m_pWorldItem:
        m_pWorldItem.RemoveWorld()

def SetBaseAnimation(self, uiAnimKey, bLoop=True*/, fStartTime=0.0*/) -> None:
    if m_pWorldItem:
        m_pWorldItem.SetAnimation(uiAnimKey, fStartTime, bLoop)

def SetPosition(self, pPos) -> "VOID":
    if m_pWorldItem:
        m_pWorldItem.SetPosition(pPos)

def SetDirection(self, pDir) -> "VOID":
    if m_pWorldItem:
        fAngle = CNtlMath.LineToAngleY(pDir)
        m_pWorldItem.SetRotate( 0.0, fAngle, 0.0 )

def SetAngleY(self, fAngle) -> "VOID":
    if m_pWorldItem:
        m_pWorldItem.SetRotate( 0.0, fAngle, 0.0 )

def EnableVisible(self, bEnable) -> "VOID":
    CNtlSobProxy.EnableVisible(bEnable)

    if m_pWorldItem:
        m_pWorldItem.SetVisible( bEnable )
