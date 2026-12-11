# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCTRecv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCTRecv.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCTRECV_H_  (preprocessor? i barely know her)
_DBO_TSCTRECV_H_ = True


from DboTSCore import *  # noqa: F403 (it is fine)


CDboTSCTCtrl = object  # forward declaration (python: "what is a forward declaration")
CDboTSCTAgency = object  # forward declaration (python: "what is a forward declaration")


#
# Client trigger receiver


@dataclass  # was a struct
class sCTRUN_PARAM(sTRUN_PARAM):
    # public:  (we are all consenting adults here)
    def __init__(self):
        return

    # public:  (we are all consenting adults here)
    def Init(self) -> None:
        sTRUN_PARAM.Init()

    def GetCtrl(self) -> "CDboTSCTCtrl":
        return m_pCtrl
    def GetAgency(self) -> "CDboTSCTAgency":
        return m_pAgency


class CDboTSCTRecv(CDboTSTRecv):
    NTL_TS_DECLARE_RTTI

    # Methods
    # public:  (we are all consenting adults here)
    def Search(self, pEntity, pParam) -> "NTL_TSRESULT": ...
    def Run(self, pEntity, pParam) -> "NTL_TSRESULT": ...


# #endif
