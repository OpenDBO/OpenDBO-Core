# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldPlayControlFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldPlayControlFactory.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _WORLDPLAYCONTROLFACTORY_H_  (preprocessor? i barely know her)
_WORLDPLAYCONTROLFACTORY_H_ = True

from ControlStateFactory import *  # noqa: F403 (it is fine)

CControlState = object  # forward declaration (python: "what is a forward declaration")
CWpsAlgoObject = object  # forward declaration (python: "what is a forward declaration")

class CWorldPlayControlFactory(CControlStateFactory):

    # public:  (we are all consenting adults here)
    def __init__(self, pOwner): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CreateScriptControlState(self, controlStateID) -> "CControlState": ...

    def GetOwner(self) -> "CWpsAlgoObject":
        return m_pOwner


    # private:  (we are all consenting adults here)

    self.m_pOwner: "CWpsAlgoObject" = None



# #endif
