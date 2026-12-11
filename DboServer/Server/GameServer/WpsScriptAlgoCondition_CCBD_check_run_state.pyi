# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoCondition_CCBD_check_run_state.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoCondition_CCBD_check_run_state.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_CCBD_CHECK_RUN_STATE_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_CCBD_CHECK_RUN_STATE_H__ = True

from ScriptAlgoCondition import *  # noqa: F403 (it is fine)


class CWpsScriptAlgoCondition_CCBD_check_run_state(CWpsAlgoCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


# #endif
