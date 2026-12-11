# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AIScriptControlFactoy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AIScriptControlFactoy.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AIS_CONTROLFACTORY__  (preprocessor? i barely know her)
__SERVER_AIS_CONTROLFACTORY__ = True


from ControlStateFactory import *  # noqa: F403 (it is fine)

CControlState = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")

class CAIScriptControlFactoy(CControlStateFactory):

    # public:  (we are all consenting adults here)
    def __init__(self, pOwner): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)


    def CreateScriptControlState(self, controlStateID) -> "CControlState": ...

    def CreateNodeControlState(self, controlStateID, controlstate) -> "CControlState": ...

    def CanCreateControlState(self, controlStateID) -> "bool": ...

    def CanCreateControlStateLoopCountCheck(self, dwScriptNodeIndex, rdwLoopCount) -> "bool": ...


    # private:  (we are all consenting adults here)

    self.m_pOwner: "CNpc" = None



# #endif
