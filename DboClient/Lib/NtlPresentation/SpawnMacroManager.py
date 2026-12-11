# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnMacroManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnMacroManager.cpp` (182 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from SpawnMacroManager import *  # noqa: F403 (it is fine)


def __init__(self):
    MacroIndicator: "CSpawnMacroIndicator" = None
    m_vecSpawnMacroIndicator.push_back(MacroIndicator)

    m_CurMacroIdx = 0

def __del__(self):
    m_vecSpawnMacroIndicator.clear()

def InsertMacro(self, _SpawnMacro) -> "VOID":
    LastContainerIdx = m_vecSpawnMacroIndicator.size()
    NewIdxNum = m_vecSpawnMacroIndicator[LastContainerIdx - 1].m_MacroIdx

    SMI: "CSpawnMacroIndicator" = None
    SMI.SetProp(_SpawnMacro)
    SMI.m_MacroIdx = NewIdxNum + 1
    m_vecSpawnMacroIndicator.push_back(SMI)

    m_CurMacroIdx = m_vecSpawnMacroIndicator.size() - 1

def DeleteMacro(self, _SpawnMacroIdx) -> "VOID":
    m_vecSpawnMacroIndicator.erase(m_vecSpawnMacroIndicator.begin() + _SpawnMacroIdx)
    if not m_vecSpawnMacroIndicator.size():
        m_vecSpawnMacroIndicator.clear()

    m_CurMacroIdx = 0

def GetCurSpawnMacro(self) -> "CSpawnMacro":
    Ret: "CSpawnMacro" = None
    Idx = m_CurMacroIdx

    Ret.m_CoolTime = m_vecSpawnMacroIndicator[Idx].m_CoolTime
    Ret.m_MoveType = m_vecSpawnMacroIndicator[Idx].m_MoveType
    Ret.m_WanderRange = m_vecSpawnMacroIndicator[Idx].m_WanderRange
    Ret.m_MoveRange = m_vecSpawnMacroIndicator[Idx].m_MoveRange
    Ret.m_DelayTime = m_vecSpawnMacroIndicator[Idx].m_DelayTime

    return Ret

def GetMacroIdx(self, MacroIndicatorIdx) -> "RwInt32":
    for i in range(0, m_vecSpawnMacroIndicator.size()):
        if m_vecSpawnMacroIndicator[i].m_MacroIdx == MacroIndicatorIdx:
            return i

    return -999

def SetCurMdlInfo(self, _KeyName, _CurMdlLvl, _MdlName) -> "VOID":
    m_KeyName = _KeyName
    m_CurMdlLvl = _CurMdlLvl
    m_MdlName = _MdlName

def GetCurMdlInfo(self, _KeyName, _CurMdlLvl, _MdlName) -> "VOID":
    _KeyName = m_KeyName
    _CurMdlLvl = m_CurMdlLvl
    _MdlName = m_MdlName

def Load(self, _pFile) -> "VOID":
    m_vecSpawnMacroIndicator.clear()

    Num: "RwInt32" = None
    fread(Num, len(RwInt32), 1, _pFile)

    for i in range(0, Num):
        MacroIndicator: "CSpawnMacroIndicator" = None

        # Macro index.
        fread(MacroIndicator.m_MacroIdx, len(RwInt32), 1, _pFile)

        # Macro contents.
        fread(MacroIndicator.m_CoolTime, len(RwInt32), 1, _pFile)
        fread(MacroIndicator.m_MoveType, len(RwInt32), 1, _pFile)
        fread(MacroIndicator.m_WanderRange, len(RwReal), 1, _pFile)
        fread(MacroIndicator.m_MoveRange, len(RwReal), 1, _pFile)
        fread(MacroIndicator.m_DelayTime, len(RwReal), 1, _pFile)

        m_vecSpawnMacroIndicator.push_back(MacroIndicator)

def Save(self, _pFile) -> "VOID":
    # Total count
    Num = RwInt32(m_vecSpawnMacroIndicator.size())
    fwrite(Num, len(RwInt32), 1, _pFile)

    for i in range(0, m_vecSpawnMacroIndicator.size()):
        # Macro index.
        fwrite(m_vecSpawnMacroIndicator[i].m_MacroIdx, len(RwInt32), 1, _pFile)

        # Macro contents.
        fwrite(m_vecSpawnMacroIndicator[i].m_CoolTime, len(RwInt32), 1, _pFile)
        fwrite(m_vecSpawnMacroIndicator[i].m_MoveType, len(RwInt32), 1, _pFile)
        fwrite(m_vecSpawnMacroIndicator[i].m_WanderRange, len(RwReal), 1, _pFile)
        fwrite(m_vecSpawnMacroIndicator[i].m_MoveRange, len(RwReal), 1, _pFile)
        fwrite(m_vecSpawnMacroIndicator[i].m_DelayTime, len(RwReal), 1, _pFile)

def LoadSpawnMacro(self) -> "VOID":
    m_vecSpawnMacroIndicator.clear()

    MacroIndicator: "CSpawnMacroIndicator" = None
    m_vecSpawnMacroIndicator.push_back(MacroIndicator)

    pFile = None
    fopen_s(pFile, ".\\tool\\saber\\script\\spawnmacro.txt", "r")
    if pFile:
        MacroIndicator: "CSpawnMacroIndicator" = None

        acTemp = [None] * 1024  # was char[1024]
        while fgets(acTemp, 1024, pFile) != 0:
            if acTemp[0] == '/' and acTemp[1] == '/':
                continue
            sscanf(acTemp, "%d %d %d %f %d %d", MacroIndicator.m_MacroIdx, MacroIndicator.m_CoolTime, MacroIndicator.m_MoveType, MacroIndicator.m_WanderRange, MacroIndicator.m_MoveRange, MacroIndicator.m_DelayTime)

            m_vecSpawnMacroIndicator.push_back(MacroIndicator)
        fclose(pFile)

def SaveSpawnMacro(self) -> "VOID":
    pFile = None
    fopen_s(pFile, ".\\tool\\saber\\script\\spawnmacro.txt", "w")
    if pFile:
        fprintf_s(pFile, "//INDEX\tCOOLTIME\tMOVETYPE\tWANDERRANGE\tMOVERANGE\tDELAYTIME\n")
        for i in range(1, m_vecSpawnMacroIndicator.size()):
            # Macro index.
            fprintf_s(pFile, "%d\t", m_vecSpawnMacroIndicator[i].m_MacroIdx)

            # Macro contents.
            fprintf_s(pFile, "%d\t", m_vecSpawnMacroIndicator[i].m_CoolTime)
            fprintf_s(pFile, "%d\t", m_vecSpawnMacroIndicator[i].m_MoveType)
            fprintf_s(pFile, "%f\t", m_vecSpawnMacroIndicator[i].m_WanderRange)
            fprintf_s(pFile, "%d\t", m_vecSpawnMacroIndicator[i].m_MoveRange)
            fprintf_s(pFile, "%d\n", m_vecSpawnMacroIndicator[i].m_DelayTime)
        fclose(pFile)
