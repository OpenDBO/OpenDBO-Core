# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrFormulaToken.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SvrScrFormulaToken.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SRV_SCR_FORMULA_TOKEN__  (preprocessor? i barely know her)
__SERVER_SRV_SCR_FORMULA_TOKEN__ = True


from StringSeparator import *  # noqa: F403 (it is fine)


class CSvrScrFormulaToken(CStringSeparator):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...




# #endif
