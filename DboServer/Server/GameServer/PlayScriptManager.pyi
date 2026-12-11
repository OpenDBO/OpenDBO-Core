# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PlayScriptManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/PlayScriptManager.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_PLAYSCRIPT_MANAGER__  (preprocessor? i barely know her)
__SERVER_PLAYSCRIPT_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from SPSManager import *  # noqa: F403 (it is fine)
from SPSNodeFactory import *  # noqa: F403 (it is fine)


class CPlayScriptManager(CNtlSingleton<CPlayScriptManager>, CSPSManager):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetControlScriptNodeFactory(self) -> "CControlScriptNodeFactory":
        return &m_nodeFactory

    def GetTableContainer(self) -> "CTableContainer": ...


    # private:  (we are all consenting adults here)

    self.m_nodeFactory: "CSPSNodeFactory" = None


GetCPlayScriptManager = lambda : CPlayScriptManager.GetInstance()
g_pPlayScriptManager = GetCPlayScriptManager()

# #endif
