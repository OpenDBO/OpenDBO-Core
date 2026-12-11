# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ServerAIScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ServerAIScript.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AIS_SCRIPT__  (preprocessor? i barely know her)
__SERVER_AIS_SCRIPT__ = True

from ControlScript import *  # noqa: F403 (it is fine)
from AISNodeScene import *  # noqa: F403 (it is fine)

from AISDefine.h_.._enum_eAIS_NODE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CServerAIScript(CControlScript):

    # public:  (we are all consenting adults here)
    def __init__(self, pManager, lpszFileName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Load(self, achBuffer) -> "bool":
        return True
    def Load(self, lpszScriptFile) -> "bool": ...
    def CheckIntegrity(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None:
        pass

    def Find(self, dwSceneNumber) -> "CAISNodeScene": ...

    def AddScene(self, dwSceneNumber, pScene) -> "bool": ...

    def AttachScript(self, pControlState, pFactory, dwSceneNumber, eAttachAisNode) -> "bool": ...

    def LuaBind(self) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # private:  (we are all consenting adults here)

    dict m_sceneList




# #endif
