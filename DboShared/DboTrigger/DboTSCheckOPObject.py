# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckOPObject.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckOPObject.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckOPObject import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )
