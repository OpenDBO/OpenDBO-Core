# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCObjAgency.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCObjAgency.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTSCObjAgency import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)


#
# Client object agency


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_QuestInfo.QuestInfoList.reserve( 10 )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetQuestInfoList(self, eEvtGenType, uiOwnerId) -> "SGET_QUEST_INFO":
    m_QuestInfo.dwType = 0
    m_QuestInfo.QuestInfoList.clear()

    return &m_QuestInfo

def HandleEvents(self, Msg) -> None:
    pass  # TODO(snake): port the rest of this
