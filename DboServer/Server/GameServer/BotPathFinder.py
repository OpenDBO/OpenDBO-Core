# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotPathFinder.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotPathFinder.cpp` (432 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotPathFinder import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from NtlNavi import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Create(self, pBot, bUsePathFinding) -> "bool":
    if pBot:
        m_pOwnerRef = pBot
        m_bUsePathFinding = bUsePathFinding
        return True

    ERR_LOG(LOG_BOTAI, "pBot == NULL")
    return False


def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Reset(self) -> None:
    m_hTarget = INVALID_HOBJECT
    m_vDestLoc.Reset()
    m_bCachedResult = False
    m_vCachedLoc.x = INVALID_FLOAT
    m_vCachedLoc.y = INVALID_FLOAT
    m_vCachedLoc.z = INVALID_FLOAT
    m_hChachedTarget = INVALID_HOBJECT
    m_dwCurNavStep = INVALID_DWORD

def SetDestLoc(self, rLoc) -> None:
    m_vDestLoc = rLoc
    m_hTarget = INVALID_HOBJECT

def SetTarget(self, pBot) -> None:
    if pBot:
        m_hTarget = pBot.GetID()
        m_vDestLoc = pBot.GetCurLoc()
    else:
        ERR_LOG(LOG_BOTAI, "pBot == NULL")

def SetWayPointData(self, pPathData) -> None:
    m_wayPointList.Create(pPathData)

def IsArrived(self) -> "bool":
    return m_vDestLoc == m_pOwnerRef.GetCurLoc()

def GetCurWayPoint(self, rLoc) -> "bool":
    return m_wayPointList.GetCurWayPoint(rLoc)

def GetNextWayPoint(self, rLoc) -> "bool":
    return m_wayPointList.GetNextWayPoint(rLoc)

def GetCurNavLoc(self, rLoc) -> "bool":
    if m_bUsePathFinding:
        if m_dwCurNavStep < m_vecPosList.size():
            svPos = m_vecPosList[m_dwCurNavStep]
            rLoc.x = svPos.x
            rLoc.y = svPos.y
            rLoc.z = svPos.z
            return True
    else:
        rLoc = m_vDestLoc
        return True

    return False

def GetNextNavLoc(self, rLoc) -> "bool":
    if m_bUsePathFinding:
        if m_dwCurNavStep += 1 < m_vecPosList.size():
            svPos = m_vecPosList[m_dwCurNavStep]
            rLoc.x = svPos.x
            rLoc.y = svPos.y
            rLoc.z = svPos.z
            return True
        else:
            m_dwCurNavStep = m_vecPosList.size()
            return False
    else:
        rLoc = m_vDestLoc
        return True

    return False

def GetAllNextNavLoc(self, pavLoc) -> "BYTE":
    if pavLoc:
        if m_bUsePathFinding:
            if m_vecPosList.size() > m_dwCurNavStep:
                byLocations = 0
                while True:  # was: for(DWORD _Pos = m_dwCurNavStep; ; _Pos++)  TODO(snake): figure out what this loop does
                    if _Pos >= m_vecPosList.size():
                        break

                    loc = m_vecPosList[_Pos]

                    pavLoc[byLocations].x = loc.x
                    pavLoc[byLocations].y = loc.y
                    pavLoc[byLocations += 1].z = loc.z

                    if byLocations >= DBO_MAX_NEXT_DEST_LOC_COUNT:
                        break
                return byLocations
        else:
            m_vDestLoc.CopyTo(pavLoc[0])
            return 1
    else:
        ERR_LOG(LOG_BOTAI, "pavLoc == invalid")

    return 0

def PathFind(self) -> "CBotPathFinder.ePATH_FINDING_RESULT":
    if m_bUsePathFinding == False:
        return PATH_FINDING_RESULT_CACHE_HIT

    if m_bCachedResult and m_vCachedLoc == m_vDestLoc:
        return PATH_FINDING_RESULT_CACHE_HIT

    if m_hTarget != INVALID_HOBJECT:
        pTarget = g_pObjectManager.GetChar(m_hTarget)
        if pTarget == None or not pTarget.IsInitialized():
            return PATH_FINDING_RESULT_FAILED

        if m_hChachedTarget == m_hTarget and pTarget.IsInRange(m_vCachedLoc, m_pOwnerRef.GetAttackFollowRange()):
            return PATH_FINDING_RESULT_CACHE_HIT

    m_hChachedTarget = m_hTarget
    m_vCachedLoc = m_vDestLoc
    m_bCachedResult = False

    if m_pOwnerRef.GetCurWorld():
        sNAVI_POS vParentCurLoc(m_pOwnerRef.GetCurLoc().x, m_pOwnerRef.GetCurLoc().y, m_pOwnerRef.GetCurLoc().z)
        sNAVI_POS dest(m_vDestLoc.x, m_vDestLoc.y, m_vDestLoc.z)

        fSubjectAgentRadius = Dbo_ConvertToAgentRadius(m_pOwnerRef.GetObjectRadius())

        if GetNaviEngine().IsPathDataLoaded(m_pOwnerRef.GetCurWorld().GetTbldat().dwWorldResourceID):
            sFirstCollision: "sNAVI_POS" = None

            eResult = GetNaviEngine().FirstCollisionTest(m_pOwnerRef.GetCurWorld().GetNaviInstanceHandle(), fSubjectAgentRadius, vParentCurLoc, dest, sFirstCollision)
            match eResult:
                case eCOL_TEST_RESULT_INVALID_DEST_POS:
                    case eCOL_TEST_RESULT_COL:
                        if GetNaviEngine().FindPath(m_pOwnerRef.GetCurWorld().GetNaviInstanceHandle(), fSubjectAgentRadius, vParentCurLoc, dest, m_vecPosList) == False:
                            return PATH_FINDING_RESULT_FAILED
                break

                case eCOL_TEST_RESULT_NO_COL:
                    m_vecPosList.clear()
                    m_vecPosList.push_back(vParentCurLoc)
                    m_vecPosList.push_back(dest)
                break

                case _:
                    return PATH_FINDING_RESULT_FAILED
                    break
        else:
            m_vecPosList.clear()
            m_vecPosList.push_back(vParentCurLoc)
            m_vecPosList.push_back(dest)

        if m_vecPosList.size() >= 2:
            m_bCachedResult = True
            m_dwCurNavStep = 1
            return PATH_FINDING_RESULT_NEW_RESULT
        else:
            m_vecPosList.clear()

    return PATH_FINDING_RESULT_FAILED

def PathDirectFind(self) -> "bool":
    return True

def WanderPathFind(self) -> "CBotPathFinder.ePATH_FINDING_RESULT":
    if m_bUsePathFinding == False:
        return PATH_FINDING_RESULT_CACHE_HIT

    if m_bCachedResult and m_vCachedLoc == m_vDestLoc:
        return PATH_FINDING_RESULT_CACHE_HIT

    if m_hTarget != INVALID_HOBJECT:
        pTarget = g_pObjectManager.GetChar(m_hTarget)
        if pTarget == None or not pTarget.IsInitialized():
            return PATH_FINDING_RESULT_FAILED

        if m_hChachedTarget == m_hTarget and pTarget.IsInRange(m_vCachedLoc, m_pOwnerRef.GetAttackFollowRange()):
            return PATH_FINDING_RESULT_CACHE_HIT

    m_hChachedTarget = m_hTarget
    m_vCachedLoc = m_vDestLoc
    m_bCachedResult = False

    if m_pOwnerRef.GetCurWorld():
        sNAVI_POS src(m_pOwnerRef.GetCurLoc().x, m_pOwnerRef.GetCurLoc().y, m_pOwnerRef.GetCurLoc().z)
        sNAVI_POS dest(m_vDestLoc.x, m_vDestLoc.y, m_vDestLoc.z)

        fSubjectAgentRadius = Dbo_ConvertToAgentRadius(m_pOwnerRef.GetObjectRadius())

        if GetNaviEngine().IsPathDataLoaded(m_pOwnerRef.GetCurWorld().GetTbldat().dwWorldResourceID):
            sFirstCollision: "sNAVI_POS" = None

            eResult = GetNaviEngine().FirstCollisionTest(m_pOwnerRef.GetCurWorld().GetNaviInstanceHandle(), fSubjectAgentRadius, src, dest, sFirstCollision)
            match eResult:
                case eCOL_TEST_RESULT_INVALID_SRC_POS:
                    return PATH_FINDING_RESULT_SRC_FAILED
                break

                case eCOL_TEST_RESULT_COL:
                    m_vecPosList.clear()
                    m_vecPosList.push_back(src)
                    m_vecPosList.push_back(sFirstCollision)
                break

                case eCOL_TEST_RESULT_NO_COL:
                    fNewY = GetNaviEngine().GetGuaranteedHeight(m_pOwnerRef.GetCurWorld().GetNaviInstanceHandle(), dest.x, dest.y, dest.z)
                    if fNewY != NAVI_FLT_MAX:
                        dest.y = fNewY

                        m_vecPosList.clear()
                        m_vecPosList.push_back(src)
                        m_vecPosList.push_back(dest)
                break

                case _:
                    return PATH_FINDING_RESULT_FAILED
                    break
        else:
            m_vecPosList.clear()
            m_vecPosList.push_back(src)
            m_vecPosList.push_back(dest)

        if m_vecPosList.size() >= 2:
            m_bCachedResult = True
            m_dwCurNavStep = 1
            return PATH_FINDING_RESULT_NEW_RESULT
        else:
            m_vecPosList.clear()
    else:
        ERR_LOG(LOG_BOTAI, "The bot doesn't belong to any world.(NULL == m_pOwnerRef->GetSectree())")

    return PATH_FINDING_RESULT_FAILED

def IsValidPos(self, rLoc) -> "bool":
    if m_pOwnerRef.GetCurWorld():
        if GetNaviEngine().IsPathDataLoaded(m_pOwnerRef.GetCurWorld().GetTbldat().dwWorldResourceID):
            sNAVI_POS sNaviPos(m_pOwnerRef.GetCurLoc().x, m_pOwnerRef.GetCurLoc().y, m_pOwnerRef.GetCurLoc().z)

            return GetNaviEngine().IsValidPos(m_pOwnerRef.GetCurWorld().GetNaviInstanceHandle(), sNaviPos)
        else:
            return True

    return False

def GetNearestPos(self, rLoc) -> "bool":
    if m_pOwnerRef.GetCurWorld():
        if GetNaviEngine().IsPathDataLoaded(m_pOwnerRef.GetCurWorld().GetTbldat().dwWorldResourceID):
            fSubjectAgentRadius = Dbo_ConvertToAgentRadius(m_pOwnerRef.GetObjectRadius())
            nClosestRange = (fSubjectAgentRadius * PATH_RATIO)
            sNAVI_POS src(rLoc.x, rLoc.y, rLoc.z)

            return GetNaviEngine().FindNearestPos(m_pOwnerRef.GetCurWorld().GetNaviInstanceHandle(), fSubjectAgentRadius, src, PATH_HORIZ_RANGE, nClosestRange)
        else:
            return True

    return False

def IsCachedMoveNearestDest(self, pBot) -> "bool":
    return False



def Init(self) -> None:
    m_pOwnerRef = None

    Reset()

    m_sCachedMoveNearestDest.bCached = False
    m_sCachedMoveNearestDest.worldTblidx = INVALID_TBLIDX
    m_sCachedMoveNearestDest.sSrcPos.x = 0.0
    m_sCachedMoveNearestDest.sSrcPos.y = 0.0
    m_sCachedMoveNearestDest.sSrcPos.z = 0.0

    m_sCachedMoveNearestDest.hTarget = INVALID_HOBJECT

    m_sCachedMoveNearestDest.sDestPos.x = 0.0
    m_sCachedMoveNearestDest.sDestPos.y = 0.0
    m_sCachedMoveNearestDest.sDestPos.z = 0.0

    m_sCachedMoveNearestDest.sNearestDest.x = 0.0
    m_sCachedMoveNearestDest.sNearestDest.y = 0.0
    m_sCachedMoveNearestDest.sNearestDest.z = 0.0
