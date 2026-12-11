# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeScene.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeScene.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_SCENE__  (preprocessor? i barely know her)
__SERVER_SPSONODE_SCENE__ = True


from ControlScriptNodeState import *  # noqa: F403 (it is fine)


class CSPSNodeScene(CControlScriptNodeState):

    # public:  (we are all consenting adults here)
    def __init__(self, dwSceneNumber, lpszSceneName): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    self.m_dwSceneNumber: "DWORD" = None


# #endif
