# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpnormmapskin/null/normmapnullskin.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpnormmapskin/null/normmapnullskin.c` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# normmapnullskin.c
#

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpskin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpnormmap import *  # noqa: F403 (it is fine)
from normmap import *  # noqa: F403 (it is fine)
from normmapnull import *  # noqa: F403 (it is fine)

# --- Global ---

# --- Local Variables ---

NormalMapAtomicPipeline = None
NormalMapAtomicSkinPipeline = None

#
#
void
def RpNormMapAtomicInitialize(atomic, pipeline):

    RWAPIFUNCTION(RWSTRING("RpNormMapAtomicInitialize"))
    RWASSERT(atomic != None)

    if pipeline == rpNORMMAPATOMICSKINNEDPIPELINE:
        RpAtomicSetPipeline(atomic, NormalMapAtomicSkinPipeline)
    else:
        RWASSERT(pipeline == rpNORMMAPATOMICSTATICPIPELINE)

        RpAtomicSetPipeline(atomic, NormalMapAtomicPipeline)

    RWRETURNVOID()

#
#
static RxPipeline *
def NormalMapCreateAtomicSkinPipeline():
    pipe: "RxPipeline" = None
    clone: "RxPipeline" = None

    RWFUNCTION(RWSTRING("NormalMapCreateAtomicSkinPipeline"))

    # We create the GENERIC pipe by cloning the default pipe.
    pipe = RpAtomicGetDefaultPipeline()
    RWASSERT(None != pipe)

    clone = RxPipelineClone(pipe)
    RWASSERT(None != clone)

    # Identify the pipeline with it's plugin and id.
    clone.pluginId = rwPLUGIN_ID
    clone.pluginData = rpNORMMAPATOMICSKINNEDPIPELINE

    RWRETURN(clone)

#
#
RwBool
def NormalMapCreatePipelines():
    RWFUNCTION(RWSTRING("NormalMapCreatePipelines"))

    #
    # Create a new atomic pipeline
    NormalMapAtomicPipeline = NormalMapCreateAtomicPipeline()
    if NormalMapAtomicPipeline == None:
        RWRETURN(False)

    #
    # Create a new skin atomic pipeline
    NormalMapAtomicSkinPipeline = NormalMapCreateAtomicSkinPipeline()
    if NormalMapAtomicSkinPipeline == None:
        RWRETURN(False)

    #
    # Create a new world sector pipeline
    _rpNormMapWorldSectorPipeline = NormalMapCreateWorldSectorPipeline()
    if _rpNormMapWorldSectorPipeline == None:
        RWRETURN(False)

    RWRETURN(True)

#
#
void
def NormalMapDestroyPipelines():
    RWFUNCTION(RWSTRING("NormalMapDestroyPipelines"))

    if _rpNormMapWorldSectorPipeline != None:
        RxPipelineDestroy(_rpNormMapWorldSectorPipeline)
        _rpNormMapWorldSectorPipeline = None

    if NormalMapAtomicSkinPipeline != None:
        RxPipelineDestroy(NormalMapAtomicSkinPipeline)
        NormalMapAtomicSkinPipeline = None

    if NormalMapAtomicPipeline != None:
        RxPipelineDestroy(NormalMapAtomicPipeline)
        NormalMapAtomicPipeline = None

    RWRETURNVOID()

#
#
RxPipeline *
def RpNormMapGetAtomicPipeline(pipeline):
    RWAPIFUNCTION(RWSTRING("RpNormMapGetAtomicPipeline"))

    if pipeline == rpNORMMAPATOMICSKINNEDPIPELINE:
        RWRETURN(NormalMapAtomicSkinPipeline)
    else:
        RWRETURN(NormalMapAtomicPipeline)
