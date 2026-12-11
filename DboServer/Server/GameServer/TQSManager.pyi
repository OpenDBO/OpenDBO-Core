# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSManager.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQS_MANAGER__  (preprocessor? i barely know her)
__SERVER_TQS_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from ControlScriptManager import *  # noqa: F403 (it is fine)


CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")


class CTQSManager(CControlScriptManager):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Create(self, lpszScriptPath, eLoadFileType, lpszScriptFileExt, lpszScriptPackFileExt, lpszScriptEncryptFileExt) -> "bool": ...

    def CreateControlScript(self, lpszScriptFileName) -> "CControlScript": ...


    # public:  (we are all consenting adults here)

    def AttachScript(self, pControlState, pFactory, dwScriptNumber, dwStageNumber) -> "bool": ...



# #endif
