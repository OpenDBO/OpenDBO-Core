# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_GetLocation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_GetLocation.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_ACTION_GETLOCATION_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_ACTION_GETLOCATION_H__ = True

from ScriptAlgoAction import *  # noqa: F403 (it is fine)

CNtlVector = object  # forward declaration (python: "what is a forward declaration")

class CWpsAlgoAction_GetLocation(CScriptAlgoAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eTargetType: "eSSD_TARGET_TYPE" = None

    self.m_dwTargetIndex: "DWORD" = None

    self.m_strLoc: "str" = None
    self.m_strDir: "str" = None

    self.m_cDefaultLoc: "CNtlVector" = None
    self.m_cDefaultDir: "CNtlVector" = None



# #endif
