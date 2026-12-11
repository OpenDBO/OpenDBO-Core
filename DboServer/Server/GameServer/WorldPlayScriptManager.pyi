# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldPlayScriptManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldPlayScriptManager.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WORLDPLAYSCRIPT_MANAGER__  (preprocessor? i barely know her)
__SERVER_WORLDPLAYSCRIPT_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from WPSManager import *  # noqa: F403 (it is fine)
from WPSNodeFactory import *  # noqa: F403 (it is fine)


class CWorldPlayScriptManager(CNtlSingleton<CWorldPlayScriptManager>, CWPSManager):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetControlScriptNodeFactory(self) -> "CControlScriptNodeFactory":
        return &m_nodeFactory



    # private:  (we are all consenting adults here)

    self.m_nodeFactory: "CWPSNodeFactory" = None


GetCWorldPlayScriptManager = lambda : CWorldPlayScriptManager.GetInstance()
g_pWorldPlayScriptManager = GetCWorldPlayScriptManager()


# #endif
