# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSDefine.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBOTSDEFINE_H_  (preprocessor? i barely know her)
_DBOTSDEFINE_H_ = True


from NtlConsole import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from DboTSCore import *  # noqa: F403 (it is fine)


# #ifdef RWDEBUG
##define __OUT_QUEST_TRACE__
# #endif


def ConvertSkillUseTargetHandleToInfo(hTarget, sTargetInfo) -> "RwBool": ...

def ConvertItemUseTargetHandleToInfo(hTarget, sTargetInfo) -> "RwBool": ...


class CDummyConsole:
    # public:  (we are all consenting adults here)
    self.m_clConsole: "CNtlConsole" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        m_clConsole.Create( "Quest" )
        m_clConsole.Show()
        m_clConsole.Color( FOREGROUND_GREEN|FOREGROUND_BLUE )
    def __del__(self):
        m_clConsole.Close()


# #ifdef __OUT_QUEST_TRACE__
g_clConsole: "CDummyConsole" = None

OUT_QMSG_0 = lambda s: g_clConsole.m_clConsole.Output(s"\n");
OUT_QMSG_1 = lambda s,p1: g_clConsole.m_clConsole.Output(s"\n",p1)
OUT_QMSG_2 = lambda s,p1,p2: g_clConsole.m_clConsole.Output(s"\n",p1,p2)
OUT_QMSG_3 = lambda s,p1,p2,p3: g_clConsole.m_clConsole.Output(s"\n",p1,p2,p3)
OUT_QMSG_4 = lambda s,p1,p2,p3,p4: g_clConsole.m_clConsole.Output(s"\n",p1,p2,p3,p4)
OUT_QMSG_5 = lambda s,p1,p2,p3,p4,p5: g_clConsole.m_clConsole.Output(s"\n",p1,p2,p3,p4,p5)
OUT_QMSG_6 = lambda s,p1,p2,p3,p4,p5,p6: g_clConsole.m_clConsole.Output(s"\n",p1,p2,p3,p4,p5,p6)
OUT_QMSG_9 = lambda s,p1,p2,p3,p4,p5,p6,p7,p8,p9: g_clConsole.m_clConsole.Output(s"\n",p1,p2,p3,p4,p5,p6,p7,p8,p9)
# #else
OUT_QMSG_0 = lambda s: None
OUT_QMSG_1 = lambda s,p1: None
OUT_QMSG_2 = lambda s,p1,p2: None
OUT_QMSG_3 = lambda s,p1,p2,p3: None
OUT_QMSG_4 = lambda s,p1,p2,p3,p4: None
OUT_QMSG_5 = lambda s,p1,p2,p3,p4,p5: None
OUT_QMSG_6 = lambda s,p1,p2,p3,p4,p5,p6: None
OUT_QMSG_9 = lambda s,p1,p2,p3,p4,p5,p6,p7,p8,p9: None
# #endif


SYNC_WITH_MIDDLE_BEGIN = lambda  tg, tc, ta : None
if NTL_TS_MAIN_GROUP_ID == tg:
    def AddContSyncQueue(tc, ta): ...
    \
else:
    def AddUpdateExceptionGroupActRef(tg): ...


SYNC_WITH_MIDDLE_END = lambda  tg, tc, ta : None
if NTL_TS_MAIN_GROUP_ID == tg:
    def DelContSyncQueue(tc, ta): ...
    \
else:
    def ReleaseUpdateExceptionGroupActRef(tg): ...


# #endif
