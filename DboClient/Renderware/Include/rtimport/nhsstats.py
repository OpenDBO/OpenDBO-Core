# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nhsstats.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nhsstats.c` (279 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Converting no hs worlds to real binary worlds (with bsps).
# No HS worlds are used in the generation process of worlds
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from nhsworld import *  # noqa: F403 (it is fine)
from nhsstats import *  # noqa: F403 (it is fine)
from nhsutil import *  # noqa: F403 (it is fine)

RtBoundaryState = struct RtBoundaryState
@dataclass  # was a struct
class RtBoundaryState:
    self.boundaries: "RtWorldImportBuildVertex" = None

    # vertex stats for current polygon
    self.clip: "RwInt32" = None
    self.overlap: "RwInt32" = None
    RwReal dist, distLeft, distRight

    # count usage of each material
    RwUInt32 *matl, *matr, *matb

    # running polygon total
    self.stats: "RtWorldImportBuildClipStatistics" = None

InitBuildSectorGetClipStatistics = lambda _state: None
MACRO_START \
{ \
(_state).clip = rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT; \
(_state).overlap = rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT; \
(_state).distLeft = (_state).distRight = 0.0; \
\
MACRO_STOP

VertexBuildSectorGetClipStatistics = lambda _state, _vpVert, _plane, _value: None
MACRO_START \
{ \
(_state).dist = GETCOORD((_vpVert).OC, (_plane)) - (_value); \
(_state).clip &= (_vpVert).state.clipFlags[0]; \
(_state).overlap &= (_vpVert).state.clipFlags[1]; \
if (_state).dist < 0.0:
    \
{ \
if -(_state).dist > (_state).distLeft:
    \
{ \
(_state).distLeft = -(_state).dist; \
\
\
else:
    \
{ \
if (_state).dist > (_state).distRight:
    \
{ \
(_state).distRight = (_state).dist; \
\
\
\
MACRO_STOP

TerminatorBuildSectorGetClipStatistics = lambda _state: None
MACRO_START \
{ \
# figure stats for this boundary not considering the maximum overlap
\
match (_state).clip & (rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT):
    \
{ \
case rwCLIPVERTEXLEFT:
    \
{ \
(_state).stats.numPotentialLeft += 1; \
break
\
\
case rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT:
    \
case rwCLIPVERTEXRIGHT:
    \
{ \
(_state).stats.numPotentialRight += 1; \
break
\
\
case 0:
    \
{ \
(_state).stats.numPotentialSplit += 1; \
\
if (_state).distRight > (_state).distLeft:
    \
{ \
(_state).stats.numPotentialRight += 1; \
if (_state).distLeft > (_state).stats.overlapRight:
    \
{ \
(_state).stats.overlapRight = (_state).distLeft; \
\
\
else:
    \
{ \
(_state).stats.numPotentialLeft += 1; \
if (_state).distRight > (_state).stats.overlapLeft:
    \
{ \
(_state).stats.overlapLeft = (_state).distRight; \
\
\
\
break
\
\
\
(_state).matb[(_state).boundaries.pinfo.matIndex]++; \
# figure stats for this boundary considering the maximum overlap
\
match (_state).overlap & (rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT):
    \
{ \
case rwCLIPVERTEXLEFT:
    \
{ \
# Definately left
\
(_state).stats.numActualLeft += 1; \
(_state).matl[(_state).boundaries.pinfo.matIndex]++; \
break
\
\
case rwCLIPVERTEXRIGHT:
    \
{ \
# Definately right
\
(_state).stats.numActualRight += 1; \
(_state).matr[(_state).boundaries.pinfo.matIndex]++; \
break
\
\
case rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT:
    \
{ \
# straddles partition, but inside overlap
\
if (_state).distRight >= (_state).distLeft:
    \
{ \
(_state).stats.numActualRight += 1; \
(_state).matr[(_state).boundaries.pinfo.matIndex]++; \
\
else:
    \
{ \
(_state).stats.numActualLeft += 1; \
(_state).matl[(_state).boundaries.pinfo.matIndex]++; \
\
break
\
\
case 0:
    \
{ \
# Definately split, it overlaps the overlap
\
(_state).stats.numActualSplit += 1; \
(_state).matr[(_state).boundaries.pinfo.matIndex]++; \
(_state).matl[(_state).boundaries.pinfo.matIndex]++; \
break
\
\
\
\
MACRO_STOP

#
# _rtBuildSectorGetDistStatistics
#
# On entry   : Build sector
# : Overlap(OUT)
# : Alphadist(OUT)
#
# \ingroup rtworldimport
# \ref RtWorldImportSetPartitionStatistics is used to set the stats for the
# given partition. This must be called before using any of the statistics of
# a partitioner.
#
# \param buildSector  The current build sector.
# \param partition  Candidate or chosen partition.
void
def RtWorldImportSetPartitionStatistics(buildSector, partition):
    numBoundaries: "RwInt32" = None
    nJ: "RwInt32" = None
    state: "RtBoundaryState" = None
    conversionParams = RtWorldImportParametersGet()

    RWAPIFUNCTION(RWSTRING("RtWorldImportSetPartitionStatistics"))
    RWASSERT(buildSector)
    RWASSERT(partition)

    # Set the clip codes
    BuildSectorSetOverlapsMacro(buildSector.boundingBox, *partition, *conversionParams)
    BuildSectorSetWorldClipCodes(buildSector, partition.type, partition.value, partition.maxLeftValue, partition.maxRightValue)


    state.stats.overlapLeft = 0.0
    state.stats.overlapRight = 0.0
    state.stats.numPotentialLeft = 0
    state.stats.numPotentialRight = 0
    state.stats.numPotentialSplit = 0
    state.stats.numActualSplit = 0
    state.stats.numActualLeft = 0
    state.stats.numActualRight = 0
    state.stats.numMaterialLeft = 0
    state.stats.numMaterialRight = 0
    state.stats.numMaterialSplits = 0
    state.stats.numMaterialSector = 0

    state.matl = RwCalloc(len(RwUInt32), buildSector.maxNumMaterials, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)
    state.matr = RwCalloc(len(RwUInt32), buildSector.maxNumMaterials, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)
    state.matb = RwCalloc(len(RwUInt32), buildSector.maxNumMaterials, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)

    numBoundaries = buildSector.numBoundaries
    state.boundaries = buildSector.boundaries

    InitBuildSectorGetClipStatistics(state)

    for nJ in range(0, numBoundaries):

        RtWorldImportBuildVertexMode *const mode =
        &state.boundaries.mode
        RtWorldImportVertex *const vpVert = mode.vpVert

        if not vpVert:
            TerminatorBuildSectorGetClipStatistics(state)
            InitBuildSectorGetClipStatistics(state)
        else:
            VertexBuildSectorGetClipStatistics(state, vpVert, partition.type, partition.value)
        state.boundaries += 1

    # how many materials used?

    # NOTE don't think we need to initalise these
    partition.buildStats.numMaterialSplits = partition.buildStats.numMaterialSector = 0
    partition.buildStats.numMaterialLeft = partition.buildStats.numMaterialRight = 0
    for nJ in range(0, buildSector.maxNumMaterials):
        if state.matl[nJ]:
            state.stats.numMaterialLeft += 1
        if state.matr[nJ]:
            state.stats.numMaterialRight += 1
        if (state.matl[nJ]) and (state.matr[nJ]):
            state.stats.numMaterialSplits += 1
        if state.matb[nJ]:
            state.stats.numMaterialSector += 1
    RwFree(state.matr)
    RwFree(state.matl)
    RwFree(state.matb)

    # Copy the stats over
    partition.buildStats.overlapLeft = state.stats.overlapLeft
    partition.buildStats.overlapRight = state.stats.overlapRight
    partition.buildStats.numPotentialLeft = state.stats.numPotentialLeft
    partition.buildStats.numPotentialRight = state.stats.numPotentialRight
    partition.buildStats.numPotentialSplit = state.stats.numPotentialSplit
    partition.buildStats.numActualSplit = state.stats.numActualSplit
    partition.buildStats.numActualLeft = state.stats.numActualLeft
    partition.buildStats.numActualRight = state.stats.numActualRight
    partition.buildStats.numMaterialLeft = state.stats.numMaterialLeft
    partition.buildStats.numMaterialRight = state.stats.numMaterialRight
    partition.buildStats.numMaterialSplits = state.stats.numMaterialSplits
    partition.buildStats.numMaterialSector = state.stats.numMaterialSector


    # All done

    RWRETURNVOID()
