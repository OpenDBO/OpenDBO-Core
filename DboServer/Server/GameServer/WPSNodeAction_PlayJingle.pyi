# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_PlayJingle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_PlayJingle.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_PLAYJINGLE__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_PLAYJINGLE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

CNtlString = object  # forward declaration (python: "what is a forward declaration")

class CWPSNodeAction_PlayJingle(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_bApplyFadeInOut: "bool" = None

    self.m_strName: "CNtlString" = None



# #endif
