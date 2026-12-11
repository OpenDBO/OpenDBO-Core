# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teampipes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teampipes.h` (189 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMPIPES_H  (preprocessor? i barely know her)
TEAMPIPES_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

from teamtypes import *  # noqa: F403 (it is fine)

# #if (defined(TEAMPIPEEXTENSIONS))

# =======================================================================
# --- Private defines ---------------------------------------------------*
# =======================================================================
TEAMPIPE_MAX = 10
TEAMPIPENULL = ((RwUInt32)~0)
TEAMPIPEHEAPFLUSH = True

# =======================================================================
# --- Private Types -----------------------------------------------------*
# =======================================================================
# typedef void (* TeamPipeOpen) (void)
# typedef void (* TeamPipeClose) (void)
TeamPipeIndex = RwUInt32

TeamPipeDefinition = struct TeamPipeDefinition
@dataclass  # was a struct
class TeamPipeDefinition:
    self.render: "RxPipeline" = None
    self.open: "TeamPipeOpen" = None
    self.close: "TeamPipeClose" = None

# =======================================================================
# --- Private Variables -------------------------------------------------*
# =======================================================================
PipeData = [None] * TEAMPIPE_MAX  # was TeamPipeDefinition[TEAMPIPE_MAX]
lastDefinition: "TeamPipeDefinition" = None

# =======================================================================
# --- Private functions -------------------------------------------------*
# =======================================================================
_rpTeamPipeGetPipeDefinition = lambda pipeIndex: None
&(PipeData[pipeIndex])

_rpTeamPipeOpenPipe = lambda definition: None
(definition.open)()

_rpTeamPipeClosePipe = lambda definition: None
(definition.close)()

_rpTeamPipeOpenGlobalPipe = lambda definition: None
MACRO_START \
{ \
thisDefinition: "TeamPipeDefinition" = None
\
\
thisDefinition = definition; \
RWASSERT(None != thisDefinition.render); \
\
if lastDefinition == None:
    \
{ \
# Open the new one.
\
if None != thisDefinition.open:
    \
{ \
_rpTeamPipeOpenPipe(thisDefinition); \
\
\
elif lastDefinition.render != thisDefinition.render:
    \
{ \
# Close the old pipe.
\
if None != lastDefinition.close:
    \
{ \
_rpTeamPipeClosePipe(lastDefinition); \
\
\
# And open the new one.
\
if None != thisDefinition.open:
    \
{ \
_rpTeamPipeOpenPipe(thisDefinition); \
\
\
\
# And render it.
\
lastDefinition = thisDefinition
\
\
MACRO_STOP

_rpTeamPipeCloseGlobalPipe = lambda : None
MACRO_START \
{ \
# Close the old one.
\
if (None != lastDefinition) and \ (None != lastDefinition.close):
    \
{ \
(lastDefinition.close)(); \
\
\
lastDefinition = None; \
\
MACRO_STOP

_rpTeamPipeGetPipeline = lambda pipeIndex: None
((_rpTeamPipeGetPipeDefinition(pipeIndex)))

_rpTeamPipeRenderAtomic = lambda atomic: None
(RxPipelineExecute( \ ((atomic.pipeline)).render, \ atomic, TEAMPIPEHEAPFLUSH))

void: "extern" = None
_rpTeamPipeRemovePipeDefinition(TeamPipeIndex pipeIndex)

TeamPipeIndex: "extern" = None
_rpTeamPipeAddPipeDefinition( RxPipeline *pipeline, TeamPipeOpen openPipe, TeamPipeClose closePipe )

# #else /* (defined(TEAMPIPEEXTENSIONS)) */

# =======================================================================
# --- Private defines ---------------------------------------------------*
# =======================================================================
TEAMPIPENULL = (None)

#
# Since the PS2 version of RpTeam does not use memory allocations on the
# global heap, the parameter to reset the heap to RxPipelineExecute() can
# be FALSE on the PS2 and it will save the call to RxHeapReset.
# This saves probably 60-100 or so cycles per atomic rendered by RpTeam.
#
# On all other platforms this is defaulted to TRUE.
TEAMPIPEHEAPFLUSH = False

# =======================================================================
# --- Private Types -----------------------------------------------------*
# =======================================================================
TeamPipeIndex = RxPipeline

# =======================================================================
# --- Private Variables -------------------------------------------------*
# =======================================================================

# =======================================================================
# --- Private functions -------------------------------------------------*
# =======================================================================
_rpTeamPipeGetPipeDefinition = lambda pipeIndex: None
_rpTeamPipeOpenPipe = lambda definition: None
_rpTeamPipeClosePipe = lambda definition: None
_rpTeamPipeOpenGlobalPipe = lambda definition: None
_rpTeamPipeCloseGlobalPipe = lambda : None

_rpTeamPipeGetPipeline = lambda pipeIndex: None
(pipeIndex)

_rpTeamPipeRenderAtomic = lambda atomic: None
(RxPipelineExecute(atomic.pipeline, atomic, TEAMPIPEHEAPFLUSH))

_rpTeamPipeRemovePipeDefinition = lambda pipeIndex: None
def RxPipelineDestroy(pipeIndex):

    _rpTeamPipeAddPipeDefinition = lambda pipeline, open, close: None
    (pipeline)

# #endif /* (defined(TEAMPIPEEXTENSIONS)) */

# =======================================================================
# --- Private defines ---------------------------------------------------*
# =======================================================================

# =======================================================================
# --- Private Types -----------------------------------------------------*
# =======================================================================

# =======================================================================
# --- Private Variables -------------------------------------------------*
# =======================================================================

# =======================================================================
# --- Private functions -------------------------------------------------*
# =======================================================================

# #endif /* TEAMPIPES_H */
