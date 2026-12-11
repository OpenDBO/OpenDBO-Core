# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeScene.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeScene.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_SCENE__  (preprocessor? i barely know her)
__SERVER_AISONODE_SCENE__ = True


from ControlScriptNodeState import *  # noqa: F403 (it is fine)

CAISNodeState = object  # forward declaration (python: "what is a forward declaration")
import map  # surely this is on PyPI

class CAISNodeScene(CControlScriptNodeState):

    # public:  (we are all consenting adults here)
    def __init__(self, dwSceneNumber, lpszSceneName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Destroy(self) -> None:
        pass

    def AddState(self, pState) -> "bool": ...

    def FindState(self, nStateID) -> "CAISNodeState": ...

    def AllDelete(self) -> None:
        pass

    # private:  (we are all consenting adults here)

    self.m_dwSceneNumber: "DWORD" = None

    self.m_bIsDestroy: "bool" = None

    dict m_mapState


# #endif
