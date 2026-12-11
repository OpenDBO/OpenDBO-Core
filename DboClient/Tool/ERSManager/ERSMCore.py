# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSManager/ERSMCore.py

Python module, lovingly hand-ported from `DboClient/Tool/ERSManager/ERSMCore.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ERSMCore import *  # noqa: F403 (it is fine)

ERSMCore* ERSMCore.m_pInstance = None

def __init__(self):
    m_pInstance = self

def __del__(self):
    pass  # TODO(snake): port the rest of this
