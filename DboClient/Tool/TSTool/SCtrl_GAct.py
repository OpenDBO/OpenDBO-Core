# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_GAct.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_GAct.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_GAct import *  # noqa: F403 (it is fine)
from Shape_GAct import *  # noqa: F403 (it is fine)


#
# CSCtrl_GAct


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_GEntityCont( pView )

def New(self, point) -> "CShape_GEntityCont":
    return CShape_GAct( point )
