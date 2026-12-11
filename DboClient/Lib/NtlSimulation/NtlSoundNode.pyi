# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSoundNode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSoundNode.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlSoundNode.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			:
# Update		: 2009. 7. 10
# Abstract		: Simulation sound Node
#
# Desc         :

# #ifndef __NTL_SOUND_NODE_H__  (preprocessor? i barely know her)
__NTL_SOUND_NODE_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)

class CNtlSoundNode:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    @abstractmethod
    def Create(self) -> "RwBool": ...
    @abstractmethod
    def Update(self, fElapsed) -> "VOID": ...
    @abstractmethod
    def Destory(self) -> "VOID": ...
    def HandleEvents(self, pMsg) -> "VOID":
        pass

# #endif
