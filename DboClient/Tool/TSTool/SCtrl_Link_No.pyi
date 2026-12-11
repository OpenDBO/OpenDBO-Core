# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Link_No.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Link_No.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SCtrl_Link import *  # noqa: F403 (it is fine)


CTSView = object  # forward declaration (python: "what is a forward declaration")


#
# CSCtrl_Link_No


class CSCtrl_Link_No(CSCtrl_Link):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pView): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def OnLButtonDown(self, point, nFlags) -> None: ...

    def New(self, point, pShape) -> "CShape_Link": ...
