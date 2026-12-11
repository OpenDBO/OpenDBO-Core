# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSFreeBattle.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSFreeBattle.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSFreeBattle import *  # noqa: F403 (it is fine)


#
# free battle


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )
