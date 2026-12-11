# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_End.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_End.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SCtrl_GEntityCont import *  # noqa: F403 (it is fine)


CTSView = object  # forward declaration (python: "what is a forward declaration")


#
# CSCtrl_End


class CSCtrl_End(CSCtrl_GEntityCont):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pView): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def New(self, point) -> "CShape_GEntityCont": ...
