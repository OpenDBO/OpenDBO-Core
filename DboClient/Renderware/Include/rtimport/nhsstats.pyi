# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nhsstats.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nhsstats.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : nhsstats.h                                                      *
# *
# Purpose : World handling functions.                                     *
# *

# #ifndef RTNHSSTATS_H  (preprocessor? i barely know her)
RTNHSSTATS_H = True

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)

from nhsworld import *  # noqa: F403 (it is fine)
from rtimport import *  # noqa: F403 (it is fine)

#
# Defines
# Clip codes used when forming bsp sectors
rwCLIPVERTEXLEFT = (1)
rwCLIPVERTEXRIGHT = (2)
BuildSectorSetWorldClipCodes = lambda buildSector, type, value, maxLeftValue, maxRightValue: None
MACRO_START \
{ \
nI: "RwInt32" = None
\
\
for nI in range(0, buildSector.numVertices):
    \
{ \
RtWorldImportVertex *const vpVert = buildSector.vertices[nI]
\
test = GETCOORD(vpVert.OC, type) - value; \
leftRelativeValue = maxLeftValue - value
\
rightRelativeValue = maxRightValue - value
\
\
vpVert.state.clipFlags[0] = 0
\
vpVert.state.clipFlags[1] = 0
\
\
# \
# NOTE: if the vertex is within the plane it                  \
# will be classifed as being on both sides of the plane,      \
# this is intentional.                                        \
\
if test <= 0.001:
    vpVert.state.clipFlags[0] |= rwCLIPVERTEXLEFT
    \
if test <= leftRelativeValue:
    vpVert.state.clipFlags[1] |= rwCLIPVERTEXLEFT
    \
\
if test >= -0.001:
    vpVert.state.clipFlags[0] |= rwCLIPVERTEXRIGHT
    \
if test >= rightRelativeValue:
    vpVert.state.clipFlags[1] |= rwCLIPVERTEXRIGHT
    \
\
\
MACRO_STOP
#
# Global types

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RTNHSSTATS_H */
