# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoAction_DWC_fail.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoAction_DWC_fail.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_DWC_FAIL_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_DWC_FAIL_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)


class CWpsScriptAlgoAction_DWC_fail(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_bDone: "bool" = None


# #endif
