# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/handler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/handler.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : handler.h                                                     *
# *
# Purpose :                                                               *
# *

# #ifndef HANDLER_H  (preprocessor? i barely know her)
HANDLER_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

from message import *  # noqa: F403 (it is fine)
from handler import *  # noqa: F403 (it is fine)

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Defines

    #
    # Function prototypes
    void: "extern" = None
    _rt2dApplyMouseState(Rt2dMaestro *maestro, RwV2d *point)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* HANDLER_H */
