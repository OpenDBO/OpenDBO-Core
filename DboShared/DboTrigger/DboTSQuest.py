# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSQuest.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSQuest.cpp` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSQuest import *  # noqa: F403 (it is fine)


#
# Private shop


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )
