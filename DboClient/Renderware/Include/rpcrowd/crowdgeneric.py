# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcrowd/crowdgeneric.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpcrowd/crowdgeneric.c` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# crowdgeneric.c
#
# Generic implementation of RpCrowd
#
# Uses the static billboard system (see crowdstatic.c|h);

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpcrowd import *  # noqa: F403 (it is fine)
from crowdcommon import *  # noqa: F403 (it is fine)
from crowdstaticbb import *  # noqa: F403 (it is fine)

#
# Defines

#
# NUMMATPERSEQ is the number of points in a sequence of an
# RpCrowdAnimation which are simultaneously referenced by materials
# of the crowd. This should be <= rpCROWDANIMATIONMAXSTEPS. Large
# numbers give a crowd more randomness, whereas smaller numbers might
# be more efficient.
NUMMATPERSEQ = rpCROWDANIMATIONMAXSTEPS

#
# Global variables

# RpCrowd device extension data
_rpCrowdDeviceDataSize = len(rpCrowdStaticBB)

#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Standard interface functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
RwBool
_rpCrowdDeviceOpen(void)
    RWFUNCTION(RWSTRING("_rpCrowdDeviceOpen"))

    # Nothing to do

    RWRETURN(True)

#
RwBool
_rpCrowdDeviceClose(void)
    RWFUNCTION(RWSTRING("_rpCrowdDeviceClose"))

    # Nothing to do

    RWRETURN(True)

#
RpCrowd *
_rpCrowdDeviceInitCrowd(RpCrowd *crowd)
    staticBB = CROWDGETDEVICEDATA(crowd)

    RWFUNCTION(RWSTRING("_rpCrowdDeviceInitCrowd"))
    RWASSERT(crowd)

    if not _rpCrowdStaticBBCreate(crowd, staticBB, NUMMATPERSEQ):
        RWRETURN(None)

    RWRETURN(crowd)

#
RwBool
_rpCrowdDeviceDeInitCrowd(RpCrowd *crowd)
    staticBB = CROWDGETDEVICEDATA(crowd)

    RWFUNCTION(RWSTRING("_rpCrowdDeviceDeInitCrowd"))
    RWASSERT(crowd)

    _rpCrowdStaticBBDestroy(crowd, staticBB)

    RWRETURN(True)

#
RpCrowd *
_rpCrowdDeviceRenderCrowd(RpCrowd *crowd)
    staticBB = CROWDGETDEVICEDATA(crowd)

    RWFUNCTION(RWSTRING("_rpCrowdDeviceRenderCrowd"))
    RWASSERT(crowd)

    _rpCrowdStaticBBSetTextures(crowd, staticBB)

    # Render the atomic
    RpAtomicRender(staticBB.atomic)

    RWRETURN(crowd)
