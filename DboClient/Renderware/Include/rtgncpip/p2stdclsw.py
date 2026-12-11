# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/p2stdclsw.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/p2stdclsw.c` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# module : p2stdclsw.c                                                     *
# *
# purpose: Initialise the values of the global world cluster definitions   *
# *

#
# includes

import rwcore  # surely this is on PyPI

_DEFAULTSTRIDE = ((RwUInt32)0)
_DEFAULTATTRIBUTES = ((RwUInt32)0)
_ATTRIBUTESET = (None)

#
# Globals (across program)

_Lights_csl = RWSTRING("Lights.csl")

RxClusterDefinition RxClLights =
{ /* Uses the RxLight type */
_Lights_csl,
_DEFAULTSTRIDE,
_DEFAULTATTRIBUTES,
_ATTRIBUTESET
