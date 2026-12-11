# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISManager.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AIS_MANAGER__  (preprocessor? i barely know her)
__SERVER_AIS_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from ControlScriptManager import *  # noqa: F403 (it is fine)
from AISDefine import *  # noqa: F403 (it is fine)


class CAISManager(CControlScriptManager):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self, lpszScriptPath, eLoadFileType, lpszScriptFileExt, lpszScriptPackFileExt, lpszScriptEncryptFileExt) -> "bool": ...

    def CreateControlScript(self, lpszScriptFileName) -> "CControlScript": ...

    def AttachScript(self, pControlState, pFactory, dwScriptNumber, dwSceneNumber, eAttachAisNode) -> "bool": ...



# #endif
