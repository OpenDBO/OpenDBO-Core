# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSSearchQuest.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSSearchQuest.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSSearchQuest import *  # noqa: F403 (it is fine)


#
# Search quest event


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )
