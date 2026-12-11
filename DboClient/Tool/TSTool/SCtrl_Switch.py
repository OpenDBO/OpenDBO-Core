# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Switch.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Switch.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_Switch import *  # noqa: F403 (it is fine)
from Shape_Switch import *  # noqa: F403 (it is fine)


#
# CSCtrl_Switch


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_GEntityCont( pView )

def New(self, point) -> "CShape_GEntityCont":
    return CShape_Switch( point )
