# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobActionSkillAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobActionSkillAttr.cpp` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)

# shared
from ActionTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simualtion
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def HandleEvents(self, pMsg) -> None:
        if pMsg.Id == g_EventSobCreate:
            pActionSkillCreate = SNtlEventSobActionSkillCreate(pMsg.pData)

            pActionSkillTable = API_GetTableContainer().GetActionTable()
            m_pActionSkillTbl = sACTION_TBLDAT( pActionSkillTable.FindData(pActionSkillCreate.uiActionSkillTblId) )
            NTL_ASSERT( m_pActionSkillTbl, "ActionSkill table is null (" << pActionSkillCreate.uiActionSkillTblId << ")" )
