# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_GCond.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_GCond.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_GCond import *  # noqa: F403 (it is fine)
from Shape_GCond import *  # noqa: F403 (it is fine)


#
# CSCtrl_GCond


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_GEntityCont( pView )

def New(self, point) -> "CShape_GEntityCont":
    return CShape_GCond( point )
