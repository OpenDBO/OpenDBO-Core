# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobNpcAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobNpcAttr.cpp` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)

# shared
from NPCTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_pNpcTbl = None

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobNpcCreate = pMsg.pData

        pNpcTbl = API_GetTableContainer().GetNpcTable()
        pTextTable = API_GetTableContainer().GetTextAllTable().GetNPCTbl()
        m_pNpcTbl = pNpcTbl.FindData(pSobNpcCreate.pNpcBrief.tblidx)
        if not m_pNpcTbl:
            szBuf = [0,]
            sprintf_s(szBuf, "NPC Table is Not Exist. ID - %d", pSobNpcCreate.pNpcBrief.tblidx)
            NTL_ASSERTFAIL(szBuf)

            return

        SetLevel(m_pNpcTbl.byLevel)
        SetLp(pSobNpcCreate.pNpcBrief.curLp)
        SetMaxLp(pSobNpcCreate.pNpcBrief.maxLp)
        SetRadius(m_pNpcTbl.fRadius)
        SetModelName(m_pNpcTbl.szModel)

        pTextTblData: "sTEXT_TBLDAT" = None

        pTextTblData = sTEXT_TBLDAT( pTextTable.FindData( m_pNpcTbl.Name ) )
        if pTextTblData:
            SetName(pTextTblData.wstrText.c_str())
        SetNameColor(NTL_NPC_NAME_COLOR)

        if NPC_JOB_BUS == m_pNpcTbl.byJob:
            pNickTextTblData = sTEXT_TBLDAT( pTextTable.FindData( pSobNpcCreate.pNpcBrief.nicknameTblidx ) )
            if pNickTextTblData:
                SetNickName(pNickTextTblData.wstrText.c_str())

            SetNickNameColor(NTL_BUS_NICK_NAME_COLOR)
        else:
            pwcNPCJobName = Logic_GetSLNPCJobName(m_pNpcTbl.byJob)

            if pwcNPCJobName:
                SetNickName(pwcNPCJobName)

            SetNickNameColor(NTL_NPC_NICK_NAME_COLOR)

        SetDefaultWalkSpeed(pSobNpcCreate.pNpcBrief.fLastWalkingSpeed)
        SetDefaultRunSpeed(pSobNpcCreate.pNpcBrief.fLastRunningSpeed)
        SetWalkSpeed(pSobNpcCreate.pNpcBrief.fLastWalkingSpeed)
        SetRunSpeed(pSobNpcCreate.pNpcBrief.fLastRunningSpeed)
        SetRunAnimSpeed(m_pNpcTbl.fRun_Speed / m_pNpcTbl.fRun_Speed_Origin)
        if pSobNpcCreate.pNpcBrief.wAttackSpeedRate > 0:
            SetAttackAnimSpeed((RwReal)1000/pSobNpcCreate.pNpcBrief.wAttackSpeedRate)
        SetFlyHeight(m_pNpcTbl.fFly_Height)
        SetScale(m_pNpcTbl.fScale)
        SetAttackRange(m_pNpcTbl.fAttack_Range)
        SetNameCreate(pSobNpcCreate.bCreateName)

        if pTextTblData == None:
            SetNameCreate(False)
    elif pMsg.Id == g_EventChangeNickName:
        pData = pMsg.pData

        pTextTable = API_GetTableContainer().GetTextAllTable().GetNPCTbl()
        pTextTblData = sTEXT_TBLDAT( pTextTable.FindData( pData.nicknameTblidx ) )
        if pTextTblData:
            SetNickName(pTextTblData.wstrText.c_str())

        if NPC_JOB_BUS == m_pNpcTbl.byJob:
            SetNickNameColor(NTL_BUS_NICK_NAME_COLOR)
        else:
            SetNickNameColor(NTL_NPC_NICK_NAME_COLOR)

def GetNpcTbl(self) -> "sNPC_TBLDAT":
    return m_pNpcTbl
