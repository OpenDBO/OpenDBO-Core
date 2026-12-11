# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rperror.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rperror.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rperror.h                                                     *
# *
# Purpose : Used to generate error codes                                  *
# *

# #ifndef RPERROR_H  (preprocessor? i barely know her)
RPERROR_H = True

#
# Includes

from rpplugin import *  # noqa: F403 (it is fine)

#
# Defines

RWECODE = lambda a,b: a,

# #if !defined(RPWORLD_H)
class rwPLUGIN_ERRENUM(IntEnum):
    from rperror.def import *  # noqa: F403 (it is fine)
    rwPLUGIN_ERRENUMLAST = RWFORCEENUMSIZEINT

rwPLUGIN_ERRENUM = enum rwPLUGIN_ERRENUM
# #endif

# #endif /* RPERROR_H */
