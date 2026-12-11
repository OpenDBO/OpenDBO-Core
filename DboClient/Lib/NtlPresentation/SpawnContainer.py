# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnContainer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnContainer.cpp` (387 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from SpawnContainer import *  # noqa: F403 (it is fine)
from SpawnTreeNode import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from SpawnInstNode import *  # noqa: F403 (it is fine)
from SpawnParty import *  # noqa: F403 (it is fine)
from SpawnMOB import *  # noqa: F403 (it is fine)
from SpawnNPC import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    TheTree = m_mapSpawnTreeNode.begin()
    while TheTree != m_mapSpawnTreeNode.end():
        p4Del = TheTree.second
        NTL_DELETE(p4Del)

        TheTree += 1

    m_mapSpawnTreeNode.clear()

    TheInst = m_mapSpawnInstNode.begin()
    while TheInst != m_mapSpawnInstNode.end():
        p4Del = TheInst.second
        NTL_DELETE(p4Del)

        TheInst += 1

    m_mapSpawnInstNode.clear()

def FindSpawnInst(self, _FieldIdx) -> "CSpawnContainer.SPAWN_INST_NODE_ITER":
    The = m_mapSpawnInstNode.begin()
    while The != m_mapSpawnInstNode.end():
        if The.first == _FieldIdx:
            return The

        The += 1

    return m_mapSpawnInstNode.end()

def FindSpawnTree(self, _SortCodeIdx) -> "CSpawnContainer.SPAWN_TREE_NODE_ITER":
    The = m_mapSpawnTreeNode.begin()
    while The != m_mapSpawnTreeNode.end():
        if The.first == _SortCodeIdx:
            return The

        The += 1

    return m_mapSpawnTreeNode.end()

def InsertSpawnTree(self, _SortCode, _MdlGUID, _MdlLvl, _Name, _MdlName) -> "RwBool":
    The = FindSpawnTree(_SortCode)
    if The == m_mapSpawnTreeNode.end():
        pSpawnTreeNode = NTL_NEW CSpawnTreeNode()
        pSpawnTreeNode.Insert(_MdlGUID, _MdlLvl, _Name, _MdlName)

        m_mapSpawnTreeNode.insert(SPAWN_TREE_NODE_VALUE(_SortCode, pSpawnTreeNode))
    else:
        pSpawnTreeNode = The.second
        pSpawnTreeNode.Insert(_MdlGUID, _MdlLvl, _Name, _MdlName)

    return True

def InsertSpawnLoad(self, _pSpawn, pFMgr) -> "CSpawn":
    FieldIdx = pFMgr.GetFieldIdx(_pSpawn.m_T)
    The = FindSpawnInst(FieldIdx)
    Ret = None

    if The == m_mapSpawnInstNode.end():
        pSpawnInstNode = NTL_NEW CSpawnInstNode
        Ret = pSpawnInstNode.Insert(_pSpawn)
        m_mapSpawnInstNode.insert(SPAWN_INST_NODE_VALUE(FieldIdx, pSpawnInstNode))
    else:
        Ret = The.second.Insert(_pSpawn)

    return Ret

def InsertSpawnInst(self, _pSpawn, pFMgr) -> "CSpawn":
    FieldIdx = pFMgr.GetFieldIdx(_pSpawn.GetNtlPLEntity().GetPosition())
    The = FindSpawnInst(FieldIdx)
    Ret = None

    if The == m_mapSpawnInstNode.end():
        pSpawnInstNode = NTL_NEW CSpawnInstNode
        Ret = pSpawnInstNode.Insert(_pSpawn)
        m_mapSpawnInstNode.insert(SPAWN_INST_NODE_VALUE(FieldIdx, pSpawnInstNode))
    else:
        Ret = The.second.Insert(_pSpawn)

    return Ret

def InsertSpawnInst(self, pNtlPLEntity, pFMgr, eSpawnType) -> "CSpawn":
    FieldIdx = pFMgr.GetFieldIdx(pNtlPLEntity.GetPosition())
    The = FindSpawnInst(FieldIdx)
    Ret = None

    if The == m_mapSpawnInstNode.end():
        pSpawnInstNode = NTL_NEW CSpawnInstNode
        Ret = pSpawnInstNode.Insert(pNtlPLEntity, eSpawnType)
        m_mapSpawnInstNode.insert(SPAWN_INST_NODE_VALUE(FieldIdx, pSpawnInstNode))
    else:
        Ret = The.second.Insert(pNtlPLEntity, eSpawnType)

    return Ret

def DeleteSpawnInst(self, _Pos, pFMgr) -> "VOID":
    FieldIdx = pFMgr.GetFieldIdx(_Pos)
    The = FindSpawnInst(FieldIdx)

    if The != m_mapSpawnInstNode.end():
        The.second.Delete(_Pos)

        if not The.second.GetSpawnCnt():
            pDel = The.second
            NTL_DELETE(pDel)

            m_mapSpawnInstNode.erase(The)

            if not m_mapSpawnInstNode.size():
                m_mapSpawnInstNode.clear()

def DeleteSpawnInst(self, pSpawn, pFMgr) -> "VOID":
    FieldIdx = pFMgr.GetFieldIdx(pSpawn.GetNtlPLEntity().GetPosition())
    The = FindSpawnInst(FieldIdx)

    The.second.Delete(pSpawn)
    if not The.second.GetSpawnCnt():
        pDel = The.second
        NTL_DELETE(pDel)

        m_mapSpawnInstNode.erase(The)

        if not m_mapSpawnInstNode.size():
            m_mapSpawnInstNode.clear()

def CreateSpawnEntity(self, FieldIdx, pFMgr) -> "VOID":
    The = FindSpawnInst(FieldIdx)
    if The != m_mapSpawnInstNode.end():
        The.second.CreateEntity(pFMgr)

def DestroySpawnEntity(self, FieldIdx) -> "VOID":
    The = FindSpawnInst(FieldIdx)
    if The != m_mapSpawnInstNode.end():
        The.second.DestroyEntity()

def GetSpawn(self, _pNtlPLEntity, pFMgr) -> "CSpawn":
    FieldIdx = pFMgr.GetFieldIdx(_pNtlPLEntity.GetPosition())
    if FieldIdx == -1:
        return None

    The = FindSpawnInst(FieldIdx)
    if The != m_mapSpawnInstNode.end():
        return The.second.GetSpawn(_pNtlPLEntity)

    return None

def MoveSpawn(self, Pos, pSpawn, pFMgr, _CurSpawnType) -> "VOID":
    CurFieldIdx = pFMgr.GetFieldIdx(pSpawn.GetNtlPLEntity().GetPosition())
    NewFieldIdx = pFMgr.GetFieldIdx(Pos)

    if CurFieldIdx == NewFieldIdx:
        pSpawn.Move(Pos, pFMgr)
    else:
        The = FindSpawnInst(CurFieldIdx)
        The.second.DeleteSpawnElement(pSpawn)
        if not The.second.GetSpawnCnt():
            NTL_DELETE(The.second)

            m_mapSpawnInstNode.erase(The)

            if not m_mapSpawnInstNode.size():
                m_mapSpawnInstNode.clear()

        pSpawn.Move(Pos, pFMgr)
        InsertSpawnInst(pSpawn, pFMgr)

def DeleteSpawnLoadAtField(self, FieldIdx, _vecSpawnLoad) -> "VOID":
    The = FindSpawnInst(FieldIdx)

    if The != m_mapSpawnInstNode.end():
        The.second.DeleteSpawnLoadAtField(_vecSpawnLoad)

def InsertSpawnLoadAtField(self, FieldIdx, _vecSpawnLoad) -> "VOID":
    The = FindSpawnInst(FieldIdx)

    if The != m_mapSpawnInstNode.end():
        The.second.InsertSpawnLoadAtField(_vecSpawnLoad)

def GetSpawnCnt(self, _FieldIdx) -> "RwInt32":
    The = FindSpawnInst(_FieldIdx)

    if The == m_mapSpawnInstNode.end():
        return 0

    return The.second.GetSpawnNestCnt()

def Save(self, _pFile) -> "VOID":
    # Party container.
    CSpawnPartyContainer.Save(_pFile)

    # Total spawn count
    TotSpawnCnt = 0
    TheInst = m_mapSpawnInstNode.begin()
    while TheInst != m_mapSpawnInstNode.end():
        TotSpawnCnt += TheInst.second.GetSpawnCnt()
        TheInst += 1

    fwrite(TotSpawnCnt, len(RwInt32), 1, _pFile)

    # Each spawn
    TheInst = m_mapSpawnInstNode.begin()
    while TheInst != m_mapSpawnInstNode.end():
        # SpawnInstNode
        TheInst.second.Save(_pFile)

        TheInst += 1

def Load(self, _pFile, _eSpawnType, pMgr) -> "VOID":
    # Party container.
    CSpawnPartyContainer.Load(_pFile)

    # Create all spawn
    TotSpawnCnt: "RwInt32" = None
    fread(TotSpawnCnt, len(RwInt32), 1, _pFile)

    for i in range(0, TotSpawnCnt):
        pSpawn = None

        if _eSpawnType == eSPAWN_MOB:
            pSpawn = NTL_NEW CSpawnMOB
        elif _eSpawnType == eSPAWN_NPC:
            pSpawn = NTL_NEW CSpawnNPC

        if pSpawn:
            pSpawn.Load(_pFile)

        # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

        spawnTreeElement: "CSpawnTreeElement" = None
        if FindSpawnTree(pSpawn.m_MdlGUID, spawnTreeElement):
            pSpawn.m_MdlName = spawnTreeElement.m_MdlName
            pSpawn.m_Name = spawnTreeElement.m_Name

        # #endif

        InsertSpawnLoad(pSpawn, pMgr)

def FindSpawnTree(self, uiMdlGUID, pOutSpawnTreeElement) -> "RwBool":
    iFirstIdx = uiMdlGUID / 10000

    it = m_mapSpawnTreeNode.find(iFirstIdx)
    if it != m_mapSpawnTreeNode.end():
        pSpawnTreeNode = it.second
        for i in range(0, pSpawnTreeNode.m_vecSpawnTreeNode.size()):
            spawnTreeNode = pSpawnTreeNode.m_vecSpawnTreeNode.at(i)
            if spawnTreeNode.m_MdlGUID == uiMdlGUID:
                pOutSpawnTreeElement.m_Name = spawnTreeNode.m_Name
                pOutSpawnTreeElement.m_MdlName = spawnTreeNode.m_MdlName
                pOutSpawnTreeElement.m_MdlGUID = spawnTreeNode.m_MdlGUID
                pOutSpawnTreeElement.m_MdlLvl = spawnTreeNode.m_MdlLvl
                pOutSpawnTreeElement.m_LastMacroIdx = spawnTreeNode.m_LastMacroIdx

                return True


    return False
