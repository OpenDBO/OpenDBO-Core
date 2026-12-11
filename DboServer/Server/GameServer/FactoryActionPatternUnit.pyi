# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/FactoryActionPatternUnit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/FactoryActionPatternUnit.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_FACTORY_ACTIONPATTERN_UNIT__  (preprocessor? i barely know her)
__SERVER_FACTORY_ACTIONPATTERN_UNIT__ = True

from NtlActionPattern import *  # noqa: F403 (it is fine)
from ActionPatternMove import *  # noqa: F403 (it is fine)
from ActionPatternIdle1 import *  # noqa: F403 (it is fine)
from ActionPatternIdle2 import *  # noqa: F403 (it is fine)
from ActionPatternMIdle1 import *  # noqa: F403 (it is fine)
from ActionPatternMIdle2 import *  # noqa: F403 (it is fine)


class CFactoryActionPatternUnit:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    def CreateActionPattern(self, eActionPatternID) -> "CActionPatternUnit":
        pUnit = None

        match eActionPatternID:
            case BOTAP_MOVE:
                pUnit = CActionPatternMove()
            break
            case BOTAP_IDLE1:
                pUnit = CActionPatternIdle1()
            break
            case BOTAP_IDLE2:
                pUnit = CActionPatternIdle2()
            break
            case BOTAP_MIDLE1:
                pUnit = CActionPatternMIdle1()
            break
            case BOTAP_MIDLE2:
                pUnit = CActionPatternMIdle2()
            break

            case _:
                ERR_LOG(LOG_BOTAI, "fail : Over switch : eActionPatternID(%d)", eActionPatternID)

        return pUnit



# #endif
