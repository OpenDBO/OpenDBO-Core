# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/bapipe.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/bapipe.c` (193 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  :   bapipe.c                                                    *
# *
# Purpose :   Pipeline II plugin attach/globals stuff                     *
# *

#
# \ingroup corepowerpipe
# \page coreppoverview Core PowerPipe Overview
#
# Core PowerPipe structures, types and functions and platform specific
# immediate mode pipelines.
#

#
# \ingroup altpipes
# \page altpipesoverview Alternative Pipelines Overview
#
# These toolkits provide alternative pipelines which have been part of RwCore
# or RpWorld in previous releases of RenderWare. They are supplied for
# compatibility with existing code only and should not be used in new
# projects.
#

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from bacamera import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)

from p2core import *  # noqa: F403 (it is fine)

# #if (defined(WIN32) && !(defined(_XBOX) || defined(__GNUC__)))  (preprocessor? i barely know her)

#
# GetVolumeInformation() is defined in
# /Program Files/Microsoft Visual Studio/VC98/Include/WINBASE.H
# which is brought in from the context of
# /Program Files/Microsoft Visual Studio/VC98/Include/WINDOWS.H
import windows  # surely this is on PyPI
__RWWIN32GNUCUNUSED__ = /* No op */
# #else /* (defined(WIN32) && !defined(__GNUC__)) */
__RWWIN32GNUCUNUSED__ = __RWUNUSED__
# #endif /* (defined(WIN32) && !defined(__GNUC__)) */

from bapipe import *  # noqa: F403 (it is fine)

#
# Globals (across program)

_rxPipelineGlobalsOffset: "RwInt32" = None

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# #if (defined(RWSEATIDENTIFIER))
RwBool
_rwSeatIdentifier(RwChar * RootPathName __RWWIN32GNUCUNUSED__, RwUInt32 * VolumeSerialNumber __RWWIN32GNUCUNUSED__)
    result = False

    RWFUNCTION(RWSTRING("_rwSeatIdentifier"))

    # #if (defined(WIN32) && !defined(__GNUC__))
    if True:  # scoped block (python does not have those, so here is an if)

        VolumeNameBuffer = [None] * 16  # was RwChar[16]
        FileSystemNameBuffer = [None] * 16  # was RwChar[16]
        MaximumComponentLength = 0
        FileSystemFlags = 0

        VolumeNameBuffer[0] = '\0'
        FileSystemNameBuffer[0] = '\0'
        result =
        GetVolumeInformation(RootPathName, VolumeNameBuffer, len(VolumeNameBuffer), VolumeSerialNumber, MaximumComponentLength, FileSystemFlags, FileSystemNameBuffer, len(FileSystemNameBuffer))

        # #if (0)
        RWMESSAGE(("RootPathName %s", RootPathName ? RootPathName : None))
        RWMESSAGE(("VolumeNameBuffer %s", VolumeNameBuffer))
        RWMESSAGE(("FileSystemNameBuffer %s", FileSystemNameBuffer))
        RWMESSAGE(("VolumeSerialNumber %08x", *VolumeSerialNumber))
        RWMESSAGE(("MaximumComponentLength %ld", MaximumComponentLength))
        RWMESSAGE(("FileSystemFlags %ld", FileSystemFlags))
        # #endif /* (0) */
    # #endif /* (defined(WIN32) && !defined(__GNUC__)) */

    RWRETURN(result)
# #endif /* (defined(RWSEATIDENTIFIER)) */

# 

void *
_rwRenderPipelineOpen( void *instance, RwInt32 offset, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rwRenderPipelineOpen"))

    _rxPipelineGlobalsOffset = offset

    if not _rxPipelineOpen():
        RWRETURN(None)

    #
    # if (!_rwDeviceSystemRequest(&RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMRXPIPELINEREQUESTPIPE, &RXPIPELINEGLOBAL (DefaultMaterialPipeline), NULL, rwPIPETYPEMATERIAL))
    # {
    # RWRETURN(NULL);
    # }
    #
    # if (!_rwDeviceSystemRequest(&RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMRXPIPELINEREQUESTPIPE, &RXPIPELINEGLOBAL (DefaultWorldSectorPipeline), NULL, rwPIPETYPEWORLDSECTORINSTANCE))
    # {
    # RWRETURN(NULL);
    # }
    #
    # if (!_rwDeviceSystemRequest(&RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMRXPIPELINEREQUESTPIPE, &RXPIPELINEGLOBAL (DefaultAtomicPipeline), NULL, rwPIPETYPEATOMICINSTANCE))
    # {
    # RWRETURN(NULL);
    # }

    RWRETURN(instance)

# 

void *
_rwRenderPipelineClose( void *instance, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rwRenderPipelineClose"))

    _rxPipelineClose()

    RWRETURN(instance)

# 

RwBool
_rwPipeAttach(void)
    RWFUNCTION(RWSTRING("_rwPipeAttach"))

    RWRETURN(True)

# 

void
_rwPipeInitForCamera(const RwCamera * camera __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rwPipeInitForCamera"))

    RWRETURNVOID()
