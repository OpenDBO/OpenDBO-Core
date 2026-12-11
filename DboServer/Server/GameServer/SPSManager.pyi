# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSManager.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPS_MANAGER__  (preprocessor? i barely know her)
__SERVER_SPS_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from ControlScriptManager import *  # noqa: F403 (it is fine)

CTableContainer = object  # forward declaration (python: "what is a forward declaration")
CSPSNodeScene = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")

CSPSNodeCondition_RegisterBattleScene = object  # forward declaration (python: "what is a forward declaration")


class CSPSManager(CControlScriptManager):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self, lpszScriptPath, eLoadFileType, lpszScriptFileExt, lpszScriptPackFileExt, lpszScriptEncryptFileExt) -> "bool": ...

    def CreateControlScript(self, lpszScriptFileName) -> "CControlScript": ...

    def GetTableContainer(self) -> "CTableContainer":
        return None


    # public:  (we are all consenting adults here)

    def AttachScript(self, pControlState, pFactory, dwScriptNumber, dwSceneNumber) -> "bool": ...

    def GetFirstRegBattleScene(self, scriptNumber, dwSceneNumber) -> "CSPSNodeCondition_RegisterBattleScene": ...
    def GetNextRegBattleScene(self, pBattleScene) -> "CSPSNodeCondition_RegisterBattleScene": ...


    def GetPlayScriptScene(self, scriptNumber, dwSceneNumber) -> "CSPSNodeScene": ...
    def GetPlayScriptNode(self, scriptNumber, dwNodeIndex) -> "CControlScriptNode": ...



# #endif
