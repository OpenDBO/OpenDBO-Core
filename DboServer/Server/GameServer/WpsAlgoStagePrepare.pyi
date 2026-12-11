# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsAlgoStagePrepare.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsAlgoStagePrepare.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_STATE_PREPARE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_STATE_PREPARE_H__ = True

from ScriptAlgoState import *  # noqa: F403 (it is fine)

class CWpsAlgoStagePrepare(CScriptAlgoStage):

    # public:  (we are all consenting adults here)
    def __init__(self, pOwner): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


# #endif
