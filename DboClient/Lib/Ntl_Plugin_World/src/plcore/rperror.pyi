# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/rperror.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/rperror.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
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

class rwPLUGIN_ERRENUM(IntEnum):
    from rperror.def import *  # noqa: F403 (it is fine)
    rwPLUGIN_ERRENUMLAST = RWFORCEENUMSIZEINT

rwPLUGIN_ERRENUM = enum rwPLUGIN_ERRENUM

# #endif /* RPERROR_H */
