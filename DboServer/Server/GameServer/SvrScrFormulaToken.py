# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrFormulaToken.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SvrScrFormulaToken.cpp` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SvrScrFormulaToken import *  # noqa: F403 (it is fine)

g_szSSD_FORMULA_REMOVER = [ " ", "\t", "\n", "\r", "
" ]
g_szSSD_FORMULA_SEPARATOR = [ "<=", ">=", "!=", "==", "<", ">", "+", "-", "*", "/", "=", "(", ")", "," ]

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this



def Create(self) -> "bool":
    for j in range(0, 5):
        remover = g_szSSD_FORMULA_REMOVER[j]
        AddRemover(remover)

    for k in range(0, 14):
        seperator = g_szSSD_FORMULA_SEPARATOR[k]
        AddSeparator(seperator)

    return True
