# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_WpsFail.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_WpsFail.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_WPSFAIL_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_WPSFAIL_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

class CWpsAlgoAction_WpsFail(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


# #endif
