# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Reward.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Reward.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl_Reward import *  # noqa: F403 (it is fine)
from Shape_Reward import *  # noqa: F403 (it is fine)


#
# CSCtrl_Reward


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: CSCtrl_GEntityCont( pView )

def New(self, point) -> "CShape_GEntityCont":
    return CShape_Reward( point )
