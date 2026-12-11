# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AIScriptManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AIScriptManager.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISCRIPT_MANAGER__  (preprocessor? i barely know her)
__SERVER_AISCRIPT_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from AISManager import *  # noqa: F403 (it is fine)
from AISNodeFactory import *  # noqa: F403 (it is fine)


class CAIScriptManager(CNtlSingleton<CAIScriptManager>, CAISManager):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)


    def GetControlScriptNodeFactory(self) -> "CControlScriptNodeFactory":
        return CControlScriptNodeFactory(m_nodeFactory)


    # private:  (we are all consenting adults here)

    self.m_nodeFactory: "CAISNodeFactory" = None


GetCAIScriptManager = lambda : CAIScriptManager.GetInstance()
g_pAiScriptManager = GetCAIScriptManager()

# #endif
