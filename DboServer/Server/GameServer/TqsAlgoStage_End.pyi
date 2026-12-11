# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoStage_End.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoStage_End.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_SCRIPT_ALGO_DBOG_STAGE_END_H__  (preprocessor? i barely know her)
__TQS_SCRIPT_ALGO_DBOG_STAGE_END_H__ = True

from TqsAlgoStage import *  # noqa: F403 (it is fine)


class CTqsAlgoStage_End(CTqsAlgoStage):

    # public:  (we are all consenting adults here)

    def __init__(self, pOwner): ...
    def __del__(self): ...


    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...



# #endif
