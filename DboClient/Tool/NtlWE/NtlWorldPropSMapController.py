# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropSMapController.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropSMapController.cpp` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWorldPropSMapController import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def LoadPropImage(self, pTexName, IdxProp) -> "VOID":
    pass  # TODO(snake): port the rest of this


def AppendPropDat(self, PosTile, _PropDat) -> "VOID":
    pass  # TODO(snake): port the rest of this


def DeletePropDat(self, PosTile, _PropDat) -> "VOID":
    pass  # TODO(snake): port the rest of this


def SavePropImage(self, Width, Height, Depth, IdxProp, pIdxName) -> "VOID":
    pass  # TODO(snake): port the rest of this
