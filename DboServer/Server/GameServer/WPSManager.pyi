# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSManager.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPS_MANAGER__  (preprocessor? i barely know her)
__SERVER_WPS_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from ControlScriptManager import *  # noqa: F403 (it is fine)


CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")
CWorldPlayControlFactory = object  # forward declaration (python: "what is a forward declaration")

class CWPSManager(CControlScriptManager):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self, lpszScriptPath, eLoadFileType, lpszScriptFileExt, lpszScriptPackFileExt, lpszScriptEncryptFileExt) -> "bool": ...

    def CreateControlScript(self, lpszScriptFileName) -> "CControlScript": ...


    # public:  (we are all consenting adults here)

    def AttachScript(self, pControlState, pFactory, dwScriptNumber, dwStageNumber) -> "bool": ...

    def GetWorldPlayScriptNode(self, scriptNumber, dwNodeIndex) -> "CControlScriptNode": ...



# #endif
