# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMEventQueuingHelper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMEventQueuingHelper.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMEventQueuingHelper.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 9. 26
# Abstract		: FSM event queuing helper
#
# Desc         :  잠시 잠깐 임시로 쓴다.
# - state를 stack 하는 기능을 agent에 만든다.
#


# #ifndef __NTL_FSM_EVENTQUEUING_HELPER_H__  (preprocessor? i barely know her)
__NTL_FSM_EVENTQUEUING_HELPER_H__ = True

CNtlFSMAgent = object  # forward declaration (python: "what is a forward declaration")

def AgentQueuingTerrainClick(pAgent, vPos) -> None: ...

def AgentQueuingKeyboardMove(pAgent, byMoveFlags) -> None: ...

# #endif
