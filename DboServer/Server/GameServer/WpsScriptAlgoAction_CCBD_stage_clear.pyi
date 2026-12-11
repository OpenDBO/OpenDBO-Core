# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_stage_clear.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_stage_clear.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_CCBD_STAGE_CLEAR_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_CCBD_STAGE_CLEAR_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)


class CWpsScriptAlgoAction_CCBD_stage_clear(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


# #endif
