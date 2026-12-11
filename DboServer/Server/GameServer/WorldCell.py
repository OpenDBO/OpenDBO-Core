# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldCell.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WorldCell.cpp` (1085 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SpawnObject import *  # noqa: F403 (it is fine)
from WorldManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from NtlNavi import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)



def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Init(self) -> None:
    m_cellID = INVALID_CELLID
    m_vStart.Reset()
    m_vEnd.Reset()
    m_pParent = None
    m_pWorldZoneRef = None
    memset(m_sibling, None, len(m_sibling))
    m_dwNearbyPlayerCount = 0


def Create(self, pWorld, cellID, rStart, rEnd) -> "int":
    m_pParent = pWorld
    m_cellID = cellID
    m_vStart.operator=(rStart)
    m_vEnd.operator=(rEnd)

    for i in range(SELF, MAX_CELLDIR):
        siblingId = GetSiblingID(i)
        if siblingId != INVALID_CELLID:
            m_sibling[i] = m_pParent.GetWorldCell(siblingId)

    CNtlVector vCenter(rStart.operator+(rEnd))
    vCenter.operator/=(2.0)


    pWorldZone = m_pParent.FindWorldZone(GetNaviEngine().GetZoneIndex(m_pParent.GetNaviInstanceHandle(), vCenter.x, vCenter.z))
    if pWorldZone:
        m_pWorldZoneRef = pWorldZone

    #CGameServer* app = (CGameServer*)g_pApp;
    #CWorldZone* pWorldZone = m_pParent->FindWorldZone(app->GetGameMain()->GetWorldManager()->GetDboNavi()->GetZoneIndex(m_pParent->GetIdx(), vCenter.x, vCenter.z));
    #if (pWorldZone)
    #	m_pWorldZoneRef = pWorldZone;

    return NTL_SUCCESS


def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def GetCellId(self) -> "CELLID":
    return m_cellID


def GetSibling(self, dir) -> "CWorldCell":
    return m_sibling[dir]


def GetQuadSibling(self, page, dir) -> "CWorldCell":
    match page:
        case QUADPAGE_FIRST:
            if dir == QUADDIR_SELF:
                return m_sibling[SELF]
            elif dir == QUADDIR_HOTIZONTAL:
                return m_sibling[RIGHT]
            elif dir == QUADDIR_DIAGONAL:
                return m_sibling[R_BOTTOM]
            elif dir == QUADDIR_VERTICAL:
                return m_sibling[BOTTOM]
        break
        case QUADPAGE_SECOND:
            if dir == QUADDIR_SELF:
                return m_sibling[SELF]
            elif dir == QUADDIR_HOTIZONTAL:
                return m_sibling[LEFT]
            elif dir == QUADDIR_DIAGONAL:
                return m_sibling[L_BOTTOM]
            elif dir == QUADDIR_VERTICAL:
                return m_sibling[BOTTOM]
        break
        case QUADPAGE_THIRD:
            if dir == QUADDIR_SELF:
                return m_sibling[SELF]
            elif dir == QUADDIR_HOTIZONTAL:
                return m_sibling[RIGHT]
            elif dir == QUADDIR_DIAGONAL:
                return m_sibling[R_TOP]
            elif dir == QUADDIR_VERTICAL:
                return m_sibling[TOP]
        break
        case QUADPAGE_FOURTH:
            if dir == QUADDIR_SELF:
                return m_sibling[SELF]
            elif dir == QUADDIR_HOTIZONTAL:
                return m_sibling[LEFT]
            elif dir == QUADDIR_DIAGONAL:
                return m_sibling[L_TOP]
            elif dir == QUADDIR_VERTICAL:
                return m_sibling[TOP]
        break

        case _:
            break

    return None


def GetSiblingID(self, dir) -> "CELLID":
    cellID = INVALID_CELLID

    if IsValidCellID(m_cellID):
        match dir:
            case SELF:
                cellID = m_cellID
            break
            case L_TOP:
                cellID = m_cellID - m_pParent.GetCellHorizontalCount() - 1
            break
            case TOP:
                cellID = m_cellID - m_pParent.GetCellHorizontalCount()
            break
            case R_TOP:
                cellID = m_cellID - m_pParent.GetCellHorizontalCount() + 1
            break
            case RIGHT:
                cellID = m_cellID + 1
            break
            case R_BOTTOM:
                cellID = m_cellID + m_pParent.GetCellHorizontalCount() + 1
            break
            case BOTTOM:
                cellID = m_cellID + m_pParent.GetCellHorizontalCount()
            break
            case L_BOTTOM:
                cellID = m_cellID + m_pParent.GetCellHorizontalCount() - 1
            break
            case LEFT:
                cellID = m_cellID - 1
            break

            case _:
                break

        if IsValidCellID(cellID):
            return cellID


    return INVALID_CELLID


def IsValidCellID(self, cellID) -> "bool":
    if cellID < m_pParent.GetCellTotalCount():
        if cellID / m_pParent.GetCellHorizontalCount():
            if m_pParent.GetCellVerticalCount() - 1 == cellID / m_pParent.GetCellHorizontalCount():
                return False
            else:
                if cellID % m_pParent.GetCellHorizontalCount():
                    return m_pParent.GetCellHorizontalCount() - 1 != cellID % m_pParent.GetCellHorizontalCount()

    return False


def GetObjectList(self) -> "CWorldObjectList":
    return &m_objectList


def GetWorldZone(self) -> "CWorldZone":
    return m_pWorldZoneRef


def GetStartLoc(self) -> "CNtlVector":
    return m_vStart

def GetEndLoc(self) -> "CNtlVector":
    return m_vEnd


def GetNearbyPlayerCount(self) -> "DWORD":
    return m_dwNearbyPlayerCount


def Broadcast(self, rPacketList) -> None:
    n = 0
    for i in range(0, MAX_CELLDIR):
        pCell = m_sibling[i]
        if pCell:
            for d in :list<CNtlPacket*>.iterator it = rPacketList.begin(); it != rPacketList.end(); it += 1:
                n += 1
                pPacket = *it
                if pPacket:
                    pCell.SendPacket(pPacket)

                if n >= MAX_PC:
                    ERR_LOG(LOG_GENERAL, "ERROR !! ENDLESS LOOP.")
                    return


def Broadcast(self, pPacket, pExcept=None*/, bQuad=False*/) -> None:
    n = 0
    for i in range(0, MAX_CELLDIR):
        pCell = m_sibling[i]
        if pCell:
            pObjList = pCell.GetObjectList()
            if pObjList:
                while True:  # was: for(CSpawnObject* pObj = pObjList->GetFirst(OBJTYPE_PC); pObj; pObj = pObjList->GetNext(pObj->GetWorldCellObjectLinker()))  TODO(snake): figure out what this loop does
                    n += 1
                    if pObj != pExcept:
                        pObj.SendPacket(pPacket)
                    if n >= MAX_PC:
                        ERR_LOG(LOG_GENERAL, "ERROR !! ENDLESS LOOP.")
                        return


def EnterObject(self, pSpawnObject, bIsServerStart=False*/) -> "int":
    if pSpawnObject:
        if pSpawnObject.GetCurWorldCell():
            ERR_LOG(LOG_USER, "[Handle : %u] (NULL != pSpawnObject->GetCurWorldCell())", pSpawnObject.GetID())
        else:
            if MoveObject_SELF(pSpawnObject, bIsServerStart):
                if MoveZone(pSpawnObject):
                    return NTL_SUCCESS
    else:
        ERR_LOG(LOG_USER, "[Handle : %u] (pSpawnObject == NULL)", pSpawnObject.GetID())

    return 100001

def LeaveObject(self, pSpawnObject) -> "int":
    if pSpawnObject:
        if not pSpawnObject.GetCurWorldCell():
            ERR_LOG(LOG_USER, "[Handle : %u] (NULL == pSpawnObject->GetCurWorldCell())", pSpawnObject.GetID())

        if MoveObject_NONE(pSpawnObject, False):
            if MoveZone(pSpawnObject):
                return NTL_SUCCESS
    else:
        CNtlMiniDump.Snapshot()

    return 100001


def AddObject(self, pSpawnObject) -> None:
    if pSpawnObject.GetWorldCellObjectLinker().GetPrev() or pSpawnObject.GetWorldCellObjectLinker().GetNext():
        ERR_LOG(LOG_USER, "[Handle : %u] pPrevLinker = %016x, pNextLinker = %016x", pSpawnObject.GetID(), pSpawnObject.GetWorldCellObjectLinker().GetPrev(), pSpawnObject.GetWorldCellObjectLinker().GetNext())

        if pSpawnObject.GetWorldCellObjectLinker().GetPrev() and not pSpawnObject.GetWorldCellObjectLinker().GetNext():
            ERR_LOG(LOG_USER, "[Handle : %u] pPrevLinker actually is not linked with the current linker.(NULL == pPrevLinker->GetNext())", pSpawnObject.GetID())
        if not pSpawnObject.GetWorldCellObjectLinker().GetPrev() and pSpawnObject.GetWorldCellObjectLinker().GetNext():
            ERR_LOG(LOG_USER, "[Handle : %u] pNextLinker actually is not linked with the current linker.(NULL == pNextLinker->GetPrev())", pSpawnObject.GetID())

    m_objectList.Add(pSpawnObject.GetWorldCellObjectLinker())
    OnObjectAdded(pSpawnObject)


def RemoveObject(self, pSpawnObject) -> None:
    m_objectList.Remove(pSpawnObject.GetWorldCellObjectLinker())

    if pSpawnObject.GetWorldCellObjectLinker().GetPrev() or pSpawnObject.GetWorldCellObjectLinker().GetNext():
        ERR_LOG(LOG_USER, "[Handle : %u] pPrevLinker = %016x, pNextLinker = %016x", pSpawnObject.GetID(), pSpawnObject.GetWorldCellObjectLinker().GetPrev(), pSpawnObject.GetWorldCellObjectLinker().GetNext())

        if pSpawnObject.GetWorldCellObjectLinker().GetPrev() and not pSpawnObject.GetWorldCellObjectLinker().GetNext():
            ERR_LOG(LOG_USER, "[Handle : %u] pPrevLinker actually is not linked with the current linker.(NULL == pPrevLinker->GetNext())", pSpawnObject.GetID())
        if not pSpawnObject.GetWorldCellObjectLinker().GetPrev() and pSpawnObject.GetWorldCellObjectLinker().GetNext():
            ERR_LOG(LOG_USER, "[Handle : %u] pNextLinker actually is not linked with the current linker.(NULL == pNextLinker->GetPrev())", pSpawnObject.GetID())

    OnObjectRemoved(pSpawnObject)


def MoveObject(self, pSpawnObject) -> "bool":
    dir = GetCellDir(pSpawnObject.GetCurLoc())
    if dir:
        if MoveCell(pSpawnObject, dir):
            MoveZone(pSpawnObject)
            return True

    return False


def GetCellDir(self, rLoc) -> "CWorldCell.CELLDIR":
    if IsAdjoining(rLoc):
        if m_vEnd.x < rLoc.x:
            if rLoc.x <= m_vStart.x:
                if rLoc.z <= m_vStart.z:
                    if m_vEnd.z < rLoc.z:
                        return SELF
                    else:
                        return BOTTOM
                else:
                    return TOP
            elif rLoc.z <= m_vStart.z:
                if m_vEnd.z < rLoc.z:
                    return LEFT
                else:
                    return L_BOTTOM
            else:
                return L_TOP
        elif rLoc.z <= m_vStart.z:
            if m_vEnd.z < rLoc.z:
                return RIGHT
            else:
                return R_BOTTOM
        else:
            return R_TOP

    return MAX_CELLDIR


def GetCellQuadPage(self, rLoc) -> "CWorldCell.QUADPAGE":
    CNtlVector vHalf(m_vStart.operator+(m_vEnd))
    if vHalf.x != 0.0:
        vHalf.x = vHalf.x / 2.0
    if vHalf.z != 0.0:
        vHalf.z = vHalf.z / 2.0
    if vHalf.x < rLoc.x:
        if vHalf.z < rLoc.z:
            return QUADPAGE_FOURTH
        else:
            return QUADPAGE_SECOND
    elif vHalf.z < rLoc.z:
        return QUADPAGE_THIRD

    return QUADPAGE_FIRST


def IsInsideObject(self, pSpawnObject) -> "bool":
    return IsInBoundary(pSpawnObject.GetCurLoc())


def IsInBoundary(self, rhs) -> "bool":
    return rhs.x <= self.m_vStart.x and rhs.z <= self.m_vStart.z and self.m_vEnd.x < rhs.x and self.m_vEnd.z < rhs.z


def IsAdjoining(self, rhs) -> "bool":
    return rhs.x <= (m_vStart.x + m_pParent.GetSplitSize())
    and rhs.z <= (m_vStart.z + m_pParent.GetSplitSize())
    and (m_vEnd.x - m_pParent.GetSplitSize()) < rhs.x
    and (m_vEnd.z - m_pParent.GetSplitSize()) < rhs.z


def UpdateNearbyPlayerCount_Enter(self) -> None:
    for i in range(0, MAX_CELLDIR):
        pCell = m_sibling[i]
        if pCell:
            bWasEmpty = (pCell.m_dwNearbyPlayerCount == 0)
            pCell.m_dwNearbyPlayerCount = UnsignedSafeIncrease<DWORD>(pCell.m_dwNearbyPlayerCount, 1)

            # Idle mob tick slicing: a player arriving must not wait for the next slice of the idle mobs around him,
            # so they are woken now and get their skipped time on their next tick.
            if bWasEmpty and CObjectManager.IsTickSlicingEnabled():
                pList = pCell.GetObjectList()
                while True:  # was: for(CSpawnObject* pObj = pList->GetFirst(OBJTYPE_MOB); pObj; pObj = pList->GetNext(pObj->GetWorldCellObjectLinker()))  TODO(snake): figure out what this loop does
                    g_pObjectManager.SetTickSleeping(pObj.GetID(), False)

def UpdateNearbyPlayerCount_Leave(self) -> None:
    for i in range(0, MAX_CELLDIR):
        pCell = m_sibling[i]
        if pCell:
            pCell.m_dwNearbyPlayerCount = UnsignedSafeDecrease<DWORD>(pCell.m_dwNearbyPlayerCount, 1)


def NotifyEnterObject(self, pObject) -> None:
    # A non-PC entrant can only exchange packets with PCs (see the two IsPC() tests below), so only the PC list is
    # scanned for it. A PC entrant still scans every list. Clients receive exactly the same packets as before.
    nLastType = pObject.IsPC() ? OBJTYPE_DROPITEM : OBJTYPE_PC
    for objType in range(OBJTYPE_PC, nLastType + 1):
        while True:  # was: for(CSpawnObject* pObj = m_objectList.GetFirst((eOBJTYPE)objType); pObj; pObj = m_objectList.GetNext(pObj->GetWorldCellObjectLinker()))  TODO(snake): figure out what this loop does
            if pObj != pObject:
                if pObj.IsInitialized() and pObject.IsInitialized():
                    if pObject.IsPC():
                        pObj.EncodeInsertPacket(pObject)

                    if pObj.IsPC():
                        pObject.EncodeInsertPacket(pObj)

    if pObject.IsPC() and pObject.IsInitialized():
        while True:  # was: for(CSpawnObject* pObj = m_objectList.GetFirst(OBJTYPE_TOBJECT); pObj; pObj = m_objectList.GetNext(pObj->GetWorldCellObjectLinker()))  TODO(snake): figure out what this loop does
            if pObj != pObject:
                if pObj.IsInitialized():
                    pObj.EncodeInsertPacket(pObject)

def NotifyLeaveObject(self, pObject) -> None:
    # Same as NotifyEnterObject: a non-PC leaver only needs the PC list.
    nLastType = pObject.IsPC() ? OBJTYPE_DROPITEM : OBJTYPE_PC
    for objType in range(OBJTYPE_PC, nLastType + 1):
        while True:  # was: for(CSpawnObject* pObj = m_objectList.GetFirst((eOBJTYPE)objType); pObj; pObj = m_objectList.GetNext(pObj->GetWorldCellObjectLinker()))  TODO(snake): figure out what this loop does
            if pObj != pObject:
                if pObject.IsPC():
                    pObj.EncodeRemovePacket(pObject)

                if pObj.IsPC():
                    pObject.EncodeRemovePacket(pObj)


def MoveCell(self, pSpawnObject, dir) -> "bool":
    match dir:
        case SELF:
            return MoveObject_SELF(pSpawnObject)
        break
        case L_TOP:
            return MoveObject_LTOP(pSpawnObject)
        break
        case TOP:
            return MoveObject_TOP(pSpawnObject)
        break
        case R_TOP:
            return MoveObject_RTOP(pSpawnObject)
        break
        case RIGHT:
            return MoveObject_RIGHT(pSpawnObject)
        break
        case R_BOTTOM:
            return MoveObject_RBOTTOM(pSpawnObject)
        break
        case BOTTOM:
            return MoveObject_BOTTOM(pSpawnObject)
        break
        case L_BOTTOM:
            return MoveObject_LBOTTOM(pSpawnObject)
        break
        case LEFT:
            return MoveObject_LEFT(pSpawnObject)
        break
        case MAX_CELLDIR:
            return MoveObject_NONE(pSpawnObject, True)
        break

        case _:
            break

    return False


def MoveZone(self, pSpawnObject) -> "bool":
    pOldZone = pSpawnObject.GetCurWorldZone()
    pNewZone = None

    if pSpawnObject.GetCurWorldCell():
        pNewZone = pSpawnObject.GetCurWorldCell().GetWorldZone()

    if pNewZone != pOldZone:
        if pOldZone:
            pSpawnObject.OnLeaveWorldZone(pOldZone)
        if pNewZone:
            pSpawnObject.OnEnterWorldZone(pNewZone)

    return True


def OnObjectAdded(self, pSpawnObject) -> None:
    pass  # TODO(snake): port the rest of this

def OnObjectRemoved(self, pSpawnObject) -> None:
    pass  # TODO(snake): port the rest of this


def MoveObject_SELF(self, pSpawnObject, bIsServerStart=False*/) -> "bool":
    pDestinationWorldCell = m_sibling[SELF]
    if pDestinationWorldCell:
        if not bIsServerStart:
            pWorldCell = None
            for i in range(0, MAX_CELLDIR):
                pWorldCell = m_sibling[i]
                if pWorldCell:
                    pWorldCell.NotifyEnterObject(pSpawnObject)
        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True
    else:
        ERR_LOG(LOG_USER, "[Handle : %u] (pDestinationWorldCell == NULL)", pSpawnObject.GetID())

    return False

def MoveObject_LTOP(self, pSpawnObject) -> "bool":
    pDestinationWorldCell = m_sibling[L_TOP]
    if pDestinationWorldCell:
        pWorldCell = None
        for i in range(R_TOP, L_BOTTOM + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)

        pSpawnObject.OnLeaveWorldCell(self)

        for i in range(L_TOP, R_TOP + 1):
            pWorldCell = m_sibling[L_TOP].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        for i in range(L_BOTTOM, LEFT + 1):
            pWorldCell = m_sibling[L_TOP].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True

    return False

def MoveObject_TOP(self, pSpawnObject) -> "bool":
    pDestinationWorldCell = m_sibling[TOP]
    if pDestinationWorldCell:
        pWorldCell = None
        for i in range(R_BOTTOM, L_BOTTOM + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)

        pSpawnObject.OnLeaveWorldCell(self)

        for i in range(L_TOP, R_TOP + 1):
            pWorldCell = m_sibling[TOP].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True

    return False

def MoveObject_RTOP(self, pSpawnObject) -> "bool":
    pDestinationWorldCell = m_sibling[R_TOP]
    if pDestinationWorldCell:
        pWorldCell = None
        for i in range(R_BOTTOM, LEFT + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)
        for i in range(L_TOP, L_TOP + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)

        pSpawnObject.OnLeaveWorldCell(self)

        for i in range(L_TOP, R_BOTTOM + 1):
            pWorldCell = m_sibling[R_TOP].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True

    return False

def MoveObject_RIGHT(self, pSpawnObject) -> "bool":
    pDestinationWorldCell = m_sibling[RIGHT]
    if pDestinationWorldCell:
        pWorldCell = None
        for i in range(L_BOTTOM, LEFT + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)
        for i in range(L_TOP, L_TOP + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)

        pSpawnObject.OnLeaveWorldCell(self)

        for i in range(R_TOP, R_BOTTOM + 1):
            pWorldCell = m_sibling[RIGHT].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True

    return False

def MoveObject_RBOTTOM(self, pSpawnObject) -> "bool":
    pDestinationWorldCell = m_sibling[R_BOTTOM]
    if pDestinationWorldCell:
        pWorldCell = None
        for i in range(L_BOTTOM, LEFT + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)
        for i in range(L_TOP, R_TOP + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)

        pSpawnObject.OnLeaveWorldCell(self)

        for i in range(R_TOP, L_BOTTOM + 1):
            pWorldCell = m_sibling[R_BOTTOM].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True

    return False

def MoveObject_BOTTOM(self, pSpawnObject) -> "bool":
    pDestinationWorldCell = m_sibling[BOTTOM]
    if pDestinationWorldCell:
        pWorldCell = None
        for i in range(L_TOP, R_TOP + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)

        pSpawnObject.OnLeaveWorldCell(self)

        for i in range(R_BOTTOM, L_BOTTOM + 1):
            pWorldCell = m_sibling[BOTTOM].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True

    return False

def MoveObject_LBOTTOM(self, pSpawnObject) -> "bool":
    pDestinationWorldCell = m_sibling[L_BOTTOM]
    if pDestinationWorldCell:
        pWorldCell = None
        for i in range(L_TOP, R_BOTTOM + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)

        pSpawnObject.OnLeaveWorldCell(self)

        for i in range(R_BOTTOM, LEFT + 1):
            pWorldCell = m_sibling[L_BOTTOM].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        for i in range(L_TOP, L_TOP + 1):
            pWorldCell = m_sibling[L_BOTTOM].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True

    return False

def MoveObject_LEFT(self, pSpawnObject) -> "bool":
    pDestinationWorldCell = m_sibling[LEFT]
    if pDestinationWorldCell:
        pWorldCell = None
        for i in range(R_TOP, R_BOTTOM + 1):
            pWorldCell = m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyLeaveObject(pSpawnObject)

        pSpawnObject.OnLeaveWorldCell(self)

        for i in range(L_BOTTOM, LEFT + 1):
            pWorldCell = m_sibling[LEFT].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        for i in range(L_TOP, L_TOP + 1):
            pWorldCell = m_sibling[LEFT].m_sibling[i]
            if pWorldCell:
                pWorldCell.NotifyEnterObject(pSpawnObject)

        pSpawnObject.OnEnterWorldCell(pDestinationWorldCell)

        return True

    return False

def MoveObject_NONE(self, pSpawnObject, bEnter) -> "bool":
    pDestWorldCell = None

    if bEnter == True:
        pDestWorldCell = m_pParent.GetWorldCellWithLoc(pSpawnObject.GetCurLoc())
        if pDestWorldCell == None:
            ERR_LOG(LOG_USER, "[Handle : %u] (NULL == pCurrentWorldCell), pSpawnObject->GetCurLoc() = (%f, %f, %f), m_cellID = %u, m_pParent->GetID() = %u, pSpawnObject->GetObjType() = %u", pSpawnObject.GetID(), pSpawnObject.GetCurLoc().x, pSpawnObject.GetCurLoc().y, pSpawnObject.GetCurLoc().z, m_cellID, m_pParent.GetID(), pSpawnObject.GetObjType())

            return False

    pCurrentWorldCell = m_sibling[SELF]
    if not pCurrentWorldCell:
        ERR_LOG(LOG_USER, "[Handle : %u] (NULL == pCurrentWorldCell), m_cellID = %u, m_pParent->GetID() = %u", pSpawnObject.GetID(), m_cellID, m_pParent.GetID())

    pWorldCell = None
    for i in range(SELF, MAX_CELLDIR):
        pWorldCell = m_sibling[i]
        if pWorldCell:
            pWorldCell.NotifyLeaveObject(pSpawnObject)
    pSpawnObject.OnLeaveWorldCell(self)

    if bEnter:
        if pDestWorldCell:
            for i in range(SELF, MAX_CELLDIR):
                pWorldCell = pDestWorldCell.m_sibling[i]
                if pWorldCell:
                    pWorldCell.NotifyEnterObject(pSpawnObject)

            pSpawnObject.OnEnterWorldCell(pDestWorldCell)
        else:
            ERR_LOG(LOG_USER, "pDestWorldCell is NULL even though bEnter is true.")

            return False

    return True

def SendPacket(self, pPacket, pExcept=None*/) -> None:
    i = 0
    pObj = m_objectList.GetFirst(OBJTYPE_PC)
    while pObj:
        if pObj != pExcept:
            pObj.SendPacket(pPacket)

        pObj = m_objectList.GetNext(pObj.GetWorldCellObjectLinker())

        if i += 1 >= MAX_PC:
            ERR_LOG(LOG_SYSTEM, "tried to send packet to more than 3000 people")
            break
