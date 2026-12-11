# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Start.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Start.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SCtrl_GEntityCont import *  # noqa: F403 (it is fine)


CTSView = object  # forward declaration (python: "what is a forward declaration")


#
# CSCtrl_Start


class CSCtrl_Start(CSCtrl_GEntityCont):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pView): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def New(self, point) -> "CShape_GEntityCont": ...
