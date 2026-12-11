# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PlayScriptControlFactoy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/PlayScriptControlFactoy.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPS_CONTROLFACTORY__  (preprocessor? i barely know her)
__SERVER_SPS_CONTROLFACTORY__ = True


from ControlStateFactory import *  # noqa: F403 (it is fine)

CControlState = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")

class CPlayScriptControlFactoy(CControlStateFactory):

    # public:  (we are all consenting adults here)
    def __init__(self, pOwner): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)


    def CreateScriptControlState(self, ctrlScrNodeID) -> "CControlState": ...

    def CanCreateControlState(self, ctrlScrNodeID) -> "bool": ...


    # private:  (we are all consenting adults here)

    self.m_pOwner: "CNpc" = None



# #endif
