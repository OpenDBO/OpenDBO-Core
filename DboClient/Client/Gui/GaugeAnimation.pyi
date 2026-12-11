# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GaugeAnimation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GaugeAnimation.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: GaugeAnimation.h
# Desc:
#
# 2008.08.14 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GAUGE_ANIMATION_H__  (preprocessor? i barely know her)
__GAUGE_ANIMATION_H__ = True

from gui_progressbar import *  # noqa: F403 (it is fine)

class CGaugeAnimation:
    # public:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Init(self, arg1) -> "VOID": ...
    def Update(self, fElapsed, pGaugeComponent) -> "VOID": ...

    def SetValue(self, nValue, nMaxValue, pGaugeComponent, bNoAnimation=False) -> "VOID": ...
    def SetSpeed(self, fSpeed) -> "VOID":
        m_fSpeed = fSpeed

    # private:  (we are all consenting adults here)
    self.m_fAnimationTime: "RwReal" = None
    self.m_fCurrentTime: "RwReal" = None
    self.m_fStartValue: "RwReal" = None
    self.m_fDestValue: "RwReal" = None
    self.m_fSpeed: "RwReal" = None  # pixel per second;

# #endif//__GAUGE_ANIMATION_H__
