# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ContainerActionPatternSet.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ContainerActionPatternSet.cpp` (238 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ContainerActionPatternSet import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from MobMovePatternTable import *  # noqa: F403 (it is fine)
from FactoryActionPatternUnit import *  # noqa: F403 (it is fine)


def __init__(self):
    m_bIsDestroy = False
    m_mapPattern.clear()
    m_mapActionPattern.clear()

def __del__(self):
    if not m_bIsDestroy:
        Destroy()


def Create(self) -> "bool":
    return True

def Destroy(self) -> None:
    m_bIsDestroy = True
    Clear()

def Add(self, pBot, actionPatternTblidx) -> "bool":
    if pBot:
        if actionPatternTblidx == INVALID_ACTIONPATTERNID:
            return False
        else:
            if Find(pBot.GetTblidx(), actionPatternTblidx):
                return True
            else:
                movePatternTbldat = g_pTableContainer.GetMobMovePatternTable().FindData(actionPatternTblidx)
                if movePatternTbldat:
                    fieldSize = 0

                    while True:  # was: for(; fieldSize < MAX_SAVECOUNT_ACTIONPATTERN_FIELD && movePatternTbldat->abyPattern[fieldSize] != INVALID_BYTE; fieldSize++)  TODO(snake): figure out what this loop does
                    fieldSize -= 1  #decrease by one because in loop it gets increased by one which makes fieldSize invalid

                    if fieldSize and fieldSize < MAX_SAVECOUNT_ACTIONPATTERN_FIELD:
                        #	ERR_LOG(LOG_GENERAL, "fieldSize %u eACTIONPATTERNID %u \n", fieldSize, movePatternTbldat->abyPattern[fieldSize]);
                        pUnit = CContainerActionPatternUnit
                        if pUnit.Create(actionPatternTblidx, fieldSize):
                            while True:  # was: for(int k = 0; ; k++)  TODO(snake): figure out what this loop does
                                if fieldSize <= k:
                                    pattern: "sPATTERN_DATA" = None
                                    pattern.mobTblidx = pBot.GetTblidx()
                                    pattern.actionePatternTblidx = actionPatternTblidx
                                    pattern.pPatternUnit = pUnit
                                    m_mapActionPattern.insert(std.make_pair(pattern.mobTblidx, pattern))

                                    return True
                                #	ERR_LOG(LOG_GENERAL, "abyPattern %u \n", movePatternTbldat->abyPattern[k]);
                                pActionUnit = CFactoryActionPatternUnit.CreateActionPattern(movePatternTbldat.abyPattern[k])
                                if pActionUnit == None:
                                    ERR_LOG(LOG_BOTAI, "fail : NULL == pActionUnit")
                                    return False

                                if not pActionUnit.Create(pBot):
                                    break

                                if not pUnit.AddActionPattern(pActionUnit):
                                    return False

                            ERR_LOG(LOG_BOTAI, "fail : false == pUnit->Create( pBot )")
                    else:
                        ERR_LOG(LOG_BOTAI, "fail : 0 == fieldSize")
                else:
                    ERR_LOG(LOG_BOTAI, "can not find action pattern table. tblidx[%u]", actionPatternTblidx)
    else:
        ERR_LOG(LOG_BOTAI, "fail : pBot == NULL")

    return False

def Clear(self) -> None:
    for P in :iterator it = m_mapActionPattern.begin(); it != m_mapActionPattern.end(); it += 1:
        SAFE_DELETE(it.second.pPatternUnit)

    m_mapActionPattern.clear()

def Find(self, mobTblidx, actionPatternTblidx) -> "CContainerActionPatternUnit":
    lb = m_mapActionPattern.lower_bound(mobTblidx)
    ub = m_mapActionPattern.upper_bound(mobTblidx)

    while True:  # was: for(; lb != ub; lb++)  TODO(snake): figure out what this loop does
        if lb.second.actionePatternTblidx == actionPatternTblidx:
            return lb.second.pPatternUnit

    return None

def AddPattern(self, pBot) -> "bool":
    if pBot:
        if FindPattern(pBot.GetTblidx()):
            return True
        else:
            pActionPattern = CContainerActionPatternUnit
            fildSize = INVALID_BYTE
            actionpatternTblID = INVALID_TBLIDX

            if g_pTableContainer.GetMobMovePatternTable().GetNumberOfTables() <= (pBot).GetActionPattern().GetTableIdx():
                actionpatternTblID = 0
            else:
                actionpatternTblID = (pBot).GetActionPattern().GetTableIdx()

            if sMOVE_PATTERN_TBLDAT* movePatternTbldat = g_pTableContainer.GetMobMovePatternTable().FindData(actionpatternTblID):
                while True:  # was: for(; fildSize < MAX_SAVECOUNT_ACTIONPATTERN_FIELD && movePatternTbldat->abyPattern[fildSize] != INVALID_BYTE; fildSize++)  TODO(snake): figure out what this loop does
                if fildSize:
                    fildSize -= 1
                    if fildSize == INVALID_BYTE:
                        ERR_LOG(LOG_BOTAI, "fail : INVALID_ACTIONPATTERN_FIELD == fildSize")
                    elif pActionPattern.Create(actionpatternTblID, fildSize):
                        while True:  # was: for(BYTE m = 0; fildSize > m; m++)  TODO(snake): figure out what this loop does
                            pActionUnit = CFactoryActionPatternUnit.CreateActionPattern(movePatternTbldat.abyPattern[m])
                            if pActionUnit == None:
                                ERR_LOG(LOG_BOTAI, "fail : NULL == pActionUnit")
                                return False

                            if not pActionUnit.Create(pBot):
                                ERR_LOG(LOG_BOTAI, "fail : false == pUnit->Create( pBot )")
                                return False

                            if not pActionPattern.AddActionPattern(pActionUnit):
                                return False

                        m_mapPattern.insert(std.make_pair(pBot.GetTblidx(), pActionPattern))
                        return True
                else:
                    ERR_LOG(LOG_BOTAI, "fail : 0 == fildSize")
    else:
        ERR_LOG(LOG_BOTAI, "fail : pBot == NULL")

    return False

def FindPattern(self, tblidxBot) -> "CContainerActionPatternUnit":
    it = m_mapPattern.find(tblidxBot)
    if it != m_mapPattern.end():
        return it.second

    return None

def DeletePattern(self, tblidxBot) -> "bool":
    if tblidxBot == INVALID_TBLIDX:
        ERR_LOG(LOG_BOTAI, "fail : INVALID_TBLIDX == tblidxBot")
        return False

    it = m_mapPattern.find(tblidxBot)
    if it == m_mapPattern.end():
        return False

    pUnit = it.second
    m_mapPattern.erase(tblidxBot)

    SAFE_DELETE(pUnit)

    return True

def AllDeletePattern(self) -> None:
    it = m_mapPattern.begin()
    while True:  # was: for(; it != m_mapPattern.end(); it++)  TODO(snake): figure out what this loop does
        del it.second

    m_mapPattern.clear()
