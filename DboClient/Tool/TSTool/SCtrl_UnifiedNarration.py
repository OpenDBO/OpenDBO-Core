# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_UnifiedNarration.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_UnifiedNarration.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_UnifiedNarration import *  # noqa: F403 (it is fine)
from Shape_UnifiedNarration import *  # noqa: F403 (it is fine)


#
# CSCtrl_UnifiedNarration


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_GEntityCont( pView )

def New(self, point) -> "CShape_GEntityCont":
    return CShape_UnifiedNarration( point )
