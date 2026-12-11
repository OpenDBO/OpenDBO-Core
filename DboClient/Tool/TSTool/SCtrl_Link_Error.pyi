# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Link_Error.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Link_Error.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SCtrl_Link import *  # noqa: F403 (it is fine)


CTSView = object  # forward declaration (python: "what is a forward declaration")


#
# CSCtrl_Link_Error


class CSCtrl_Link_Error(CSCtrl_Link):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pView): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def OnLButtonDown(self, point, nFlags) -> None: ...

    def New(self, point, pShape) -> "CShape_Link": ...
