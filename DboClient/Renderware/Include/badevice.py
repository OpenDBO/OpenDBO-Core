# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/badevice.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/badevice.c` (1650 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Device handling.
#
# Devices are the libraries interface onto a piece of rendering technology
#
# Copyright (c) 1998 Criterion Software Ltd.
#

#
# \ingroup rwengine
# \page rwengineoverview RwEngine Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# \subsection engineoverview Overview
#
# This object exposes RenderWare Graphics engine. The engine manages:
#
# \li memory handling
# \li plugin registration;
# \li enumerating and querying available output devices;
# \li setting and querying video modes;
# \li Texture memory;
# \li obtaining focus in a windowed environment;
# \li Metrics (in Metrics Builds only) and;
# \li initializing and terminating RenderWare Graphics itself.
#
# All RenderWare Graphics applications must Initialize, Open, then Start the RenderWare Graphics
# Engine before entering their main loop.
#
# All plugins must be registered - by calling their respective "PluginAttach()"
# functions - prior to calling \ref RwEngineStart.
#

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)

from bamemory import *  # noqa: F403 (it is fine)

# String abstraction API for unicode support
from rwstring import *  # noqa: F403 (it is fine)

# The core modules
from baerr import *  # noqa: F403 (it is fine)
from bavector import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from baframe import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)
from bacamera import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from baraster import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from bapipe import *  # noqa: F403 (it is fine)
from baim3d import *  # noqa: F403 (it is fine)
from baresour import *  # noqa: F403 (it is fine)
from rwgrp import *  # noqa: F403 (it is fine)

from badebug import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)
from drvfns import *  # noqa: F403 (it is fine)

from bapipe import *  # noqa: F403 (it is fine)
from batkreg import *  # noqa: F403 (it is fine)

# devices !!
from batkreg import *  # noqa: F403 (it is fine)
from badevice import *  # noqa: F403 (it is fine)

# for the OutputDebugString function for RWMEMDEBUG builds
# #if defined(RWMEMDEBUG)  (preprocessor? i barely know her)
# #if defined(_XBOX)
import xtl  # surely this is on PyPI
# #elif defined(WIN32)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
# #endif /* defined(RWMEMDEBUG) */

# #if (!defined(DOXYGEN))
# We stick the build date and time in a local var here so that in a last
# ditch effort, people who roll their own libs can tell when the build
# happened using egrep.
static const char _rwBuildDateTime[] __RWUNUSED__ =
"\nCore built at " __DATE__ " " __TIME__ "\n"
# #endif /* (!defined(DOXYGEN)) */

#
# Local Types

#
# Local Static/Prototypes

#
# Local Defines

#
# Globals -- across program

engineInstancesOpened = 0

# These are global to all instances
static RwPluginRegistry engineTKList =
{ len(RwGlobals),
len(RwGlobals),
# #ifdef RWGLOBALSIZE
RWGLOBALSIZE,
# #else  /* RWGLOBALSIZE */
0,
# #endif  /* RWGLOBALSIZE */
0,
None,
None }

# The majority of globals across the library
# #ifndef RWGLOBALSIZE
RwEngineInstance = None
staticGlobals: "RwGlobals" = None
# #else /* RWGLOBALSIZE */
ourGlobals = [None] * RWGLOBALSIZE / len(RwUInt32)  # was RwUInt32[RWGLOBALSIZE / sizeof(RwUInt32)]
# #endif /* RWGLOBALSIZE */

RwInt8 _rwMsbBit[256] =
{ 0, 1, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4,
5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5,
6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6,
6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6,
7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7,
7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7,
7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7,
7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7,
8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8,
8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8,
8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8,
8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8,
8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8,
8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8,
8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8,
8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8 }

#
# Local (static) Globals


# #if (defined(RWDEBUG) && defined(RWMEMDEBUG) && defined(_MSC_VER))
# #if ((_MSC_VER>=1000) && defined(_DEBUG))
_InitialMemState: "_CrtMemState" = None
# #endif /* ((_MSC_VER>=1000) && defined(_DEBUG)) */
# #endif /* (defined(RWDEBUG) && defined(RWMEMDEBUG) && defined(_MSC_VER)) */

# #ifdef RWMETRICS

#
# MetricsOpen
#
# On entry   : Instance, offset, size
# On exit    : Instance pointer on success

static void *
def MetricsOpen(instance, offset, __RWUNUSED__):
    RwMetrics *metrics =
    ((instance) + offset)

    RWFUNCTION(RWSTRING("MetricsOpen"))
    RWASSERT(instance)

    # Put the pointer to the metrics data block into the globals
    RWSRCGLOBAL(metrics) = metrics

    # Zero the metrics values
    metrics.numTriangles = 0
    metrics.numProcTriangles = 0
    metrics.numVertices = 0
    metrics.numTextureUploads = 0
    metrics.sizeTextureUploads = 0
    metrics.numResourceAllocs = 0
    if not _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETMETRICBLOCK, metrics.devSpecificMetrics, None, 0):
        # There are no device specific metrics
        metrics.devSpecificMetrics = None

    RWRETURN(instance)

#
# MetricsClose
#
# On entry   : Instance, offset, size
# On exit    : Instance pointer on success

static void *
def MetricsClose(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MetricsClose"))

    # May as well remove the metrics pointer from the globals
    RWSRCGLOBAL(metrics) = None

    RWRETURN(instance)

# #endif /* RWMETRICS */

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Device layer
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# CorePluginAttach
#
# On entry   :
# On exit    : TRUE on success

RwBool: "static" = None
def CorePluginAttach():
    state = 0

    RWFUNCTION(RWSTRING("CorePluginAttach"))

    # Register a bunch of default modules
    state |=
    RwEngineRegisterPlugin(len(rwErrorGlobals), rwID_ERRORMODULE, _rwErrorOpen, _rwErrorClose)
    state |=
    RwEngineRegisterPlugin(len(rwVectorGlobals), rwID_VECTORMODULE, _rwVectorOpen, _rwVectorClose)
    state |=
    RwEngineRegisterPlugin(0, rwID_COLORMODULE, _rwColorOpen, _rwColorClose)
    state |=
    RwEngineRegisterPlugin(len(rwMatrixGlobals), rwID_MATRIXMODULE, _rwMatrixOpen, _rwMatrixClose)
    state |=
    RwEngineRegisterPlugin(len(rwFrameGlobals), rwID_FRAMEMODULE, _rwFrameOpen, _rwFrameClose)
    state |=
    RwEngineRegisterPlugin(len(rwStreamGlobals), rwID_STREAMMODULE, _rwStreamModuleOpen, _rwStreamModuleClose)
    state |=
    RwEngineRegisterPlugin(len(rwCameraGlobals), rwID_CAMERAMODULE, _rwCameraOpen, _rwCameraClose)
    state |=
    RwEngineRegisterPlugin(len(rwImageGlobals), rwID_IMAGEMODULE, _rwImageOpen, _rwImageClose)
    state |=
    RwEngineRegisterPlugin(len(rwRasterGlobals), rwID_RASTERMODULE, _rwRasterOpen, _rwRasterClose)
    state |=
    RwEngineRegisterPlugin(len(rwTextureGlobals), rwID_TEXTUREMODULE, _rwTextureOpen, _rwTextureClose)
    state |=
    RwEngineRegisterPlugin(len(rwPipeGlobals), rwID_PIPEMODULE, _rwRenderPipelineOpen, _rwRenderPipelineClose)
    state |=
    RwEngineRegisterPlugin(len(rwChunkGroupGlobals), rwID_CHUNKGROUPMODULE, _rwChunkGroupOpen, _rwChunkGroupClose)
    # #if 0
    state |=
    rwGetCorePipeInterface().pipeAttach()
    # #endif /* 0/1 */
    state |=
    _rwPipeAttach()
    state |=
    RwEngineRegisterPlugin(len(rwImmediGlobals), rwID_IMMEDIATEMODULE, _rwIm3DOpen, _rwIm3DClose)
    state |=
    RwEngineRegisterPlugin(len(rwResourcesGlobals), rwID_RESOURCESMODULE, _rwResourcesOpen, _rwResourcesClose)
    # #ifdef RWMETRICS
    state |=
    RwEngineRegisterPlugin(len(RwMetrics), rwID_METRICSMODULE, MetricsOpen, MetricsClose)
    # #endif /* RWMETRICS */

    # If all are positive, we've succeeded
    if state >= 0:
        RWRETURN(True)

    RWRETURN(False)

static void *
def MallocWrapper(fl, hint):
    RWFUNCTION(RWSTRING("MallocWrapper"))

    RWRETURN(RwMalloc(fl.entrySize, hint))

static RwFreeList *
def FreeWrapper(fl, pData):
    RWFUNCTION(RWSTRING("FreeWrapper"))

    RwFree(pData)

    RWRETURN(fl)

RwBool: "static" = None
def EngineOpen(device, initParams):
    RWFUNCTION(RWSTRING("EngineOpen"))

    # Allocate some memory
    # - we need to do this first because
    # the device grabs references to the memory
    # - the device is not re-entrant/thread safe currently.

    # #ifndef RWGLOBALSIZE
    RwEngineInstance = RwMalloc(engineTKList.sizeOfStruct, rwMEMHINTDUR_GLOBAL)

    if RwEngineInstance:
        pass  # TODO(snake): port the rest of this
        # #endif /* RWGLOBALSIZE */
    if True:  # scoped block (python does not have those, so here is an if)
        # #ifndef RWGLOBALSIZE
        instance = RwEngineInstance

        # Copy across the staticGlobals
        # so we don't screw up the debug stuff
        memcpy(RwEngineInstance, staticGlobals, len(RwGlobals))
        # #endif /* RWGLOBALSIZE */

        # Register it first - this pulls the device block back from the
        # device for fast access, and also pushes down a reference to the
        # memory interface.
        _rwDeviceSystemRequest(device, rwDEVICESYSTEMREGISTER, RWSRCGLOBAL(dOpenDevice), RWSRCGLOBAL(memoryFuncs), 0)

        # Try and start it up - this gets enough info set up in the driver that
        # the user can make a decision regarding rendering sub system and modes
        if _rwDeviceSystemRequest(device, rwDEVICESYSTEMOPEN, None, initParams, 0):
            # Set up the standard functions
            _rwDeviceSystemRequest(device, rwDEVICESYSTEMSTANDARDS, RWSRCGLOBAL(stdFunc), None, len(RWSRCGLOBAL(stdFunc)) / len(RwStandardFunc))

            # One more instance opened
            engineInstancesOpened += 1

            # All done
            RWRETURN(True)

        # #ifndef RWGLOBALSIZE
        # Point back at the static instance
        # so we can blow away the RwEngineInstance
        RwEngineInstance = (staticGlobals)

        # Copy across the staticGlobals
        # so we don't screw up the debug stuff
        memcpy(RwEngineInstance, instance, len(RwGlobals))

        # Blow away the global variables
        RwFree(instance)
        instance = None
        # #endif /* RWGLOBALSIZE */

        # Failed to open the device
        RWRETURN(False)
    # #ifndef RWGLOBALSIZE
    else:
        # Failed to allocate new globals memory so reset the
        # RwEngineInstance pointer back to the staticGlobals
        # so that the error handling works
        RwEngineInstance = (staticGlobals)
    # #endif /* RWGLOBALSIZE */

    # Failed to allocate some memory for the globals
    RWERROR((E_RW_NOMEM, engineTKList.sizeOfStruct))
    RWRETURN(False)

#
# _rwDeviceSystemRequest
#
# On entry   : device pointer, request ID, rqeuest specific parameters
# On exit    : device pointer on success

RwBool
_rwDeviceSystemRequest(RwDevice * device, RwInt32 requestID, void *pOut, void *pInOut, RwInt32 numIn)
    result: "RwBool" = None

    RWFUNCTION(RWSTRING("_rwDeviceSystemRequest"))
    RWASSERT(device)

    result = (device.fpSystem) (requestID, pOut, pInOut, numIn)

    if not result:
        # Catch the cases that we can provide default implementations for
        match requestID:
            case rwDEVICESYSTEMFINALIZESTART:
                case rwDEVICESYSTEMINITIATESTOP:
                    # It ain't the end of the world if these
                    # don't exist in the driver, so catch the error.
                    result = True
            break

            case rwDEVICESYSTEMGETNUMSUBSYSTEMS:
                # Default to 1 sub system
                *pOut = 1
            result = True
            break

            case rwDEVICESYSTEMGETSUBSYSTEMINFO:
                # Fill info in as only sub system
                result = (numIn == 0)
            if result:
                RwSubSystemInfo *subSystemInfo =
                pOut

                rwstrcpy(subSystemInfo.name, RWSTRING("Only rendering sub system"))
            break

            case rwDEVICESYSTEMGETCURRENTSUBSYSTEM:
                # Fill in default as number 0
                *pOut = 0
            result = True
            break

            case rwDEVICESYSTEMSETSUBSYSTEM:
                # If it's sub system 0, everything's cool
                result = (numIn == 0)
            break

            # #if (0)
            case _:
                break
            # #endif /* (0) */

    if not result:
        # Failure
        RWERROR((E_RW_SYSTEMREQUEST, requestID))

    RWRETURN(result)

#
# _rwGetNumEngineInstances
#
# On entry   : None
# On exit    : Number of engine instances
RwUInt32
_rwGetNumEngineInstances(void)
    RWFUNCTION(RWSTRING("_rwGetNumEngineInstances"))
    RWRETURN(engineInstancesOpened)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Getting library version
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwengine
# \ref RwEngineGetVersion returns the version of the RenderWare engine.
# This should be treated as a 5 digit hex number where the first three digits
# correspond to the RenderWare SDK release number, and the last two are a
# binary stream format revision number. For example, the version
# 0x31001 corresponds to 3.1.0.1 (SDK 3.1.0, binary revision 1).
#
# Note that the engine must be initialized before using this function.
#
# \return Returns a value containing the version number.
#
# \see RwEngineGetNumSubSystems
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentSubSystem
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetSubSystemInfo
# \see RwEngineGetVideoModeInfo
# \see RwEngineInit
#
RwUInt32
def RwEngineGetVersion():
    RWAPIFUNCTION(RWSTRING("RwEngineGetVersion"))
    RWRETURN(rwLIBRARYCURRENTVERSION)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Adding modules
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwengine
# The function\ref RwEngineRegisterPlugin registers a plugin and reserves
# some space within the global engine space. This must happen after the
# engine has been initialized but before the engine is opened and is the
# mechanism for adding plugins to RenderWare Graphics. The global data is
# initialized using the specified object constructor when \ref RwEngineStart
# is called.
# Note that a NULL return value from the constructor will cause
# \ref RwEngineStart to fail.
#
# \param size  An \ref RwInt32 value equal to the size of the memory block
# to reserve.
# \param pluginID  An \ref RwInt32 value equal to the plugin ID (must be
# unique - used to identify binary chunks).
# \param initCB  A constructor for the plugin data block.
# \param termCB  A destructor for the plugin data block.
#
# \return Returns an \ref RwInt32 value equal to the byte offset within the
# engine global variables of memory reserved for this plugin or -1 if there
# is an error.
#
# \see RwEngineGetPluginOffset
# \see RwEngineInit
#
RwInt32
def RwEngineRegisterPlugin(size, pluginID, initCB, termCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwEngineRegisterPlugin"))
    RWASSERT(engineInstancesOpened == 0)
    RWASSERT(size >= 0)

    # Everything's cool, so pass it on (no stream or copy constructor)
    plug = _rwPluginRegistryAddPlugin(engineTKList, size, pluginID, initCB, termCB, None)


    RWRETURN(plug)

#
# \ingroup rwengine
# \ref RwEngineGetPluginOffset gets the offset of a previously
# registered RenderWare Graphics engine plugin.
#
# \param pluginID  An \ref RwUInt32 value equal to the plugin ID.
#
# \return Returns an \ref RwInt32 value equal to the data block offset if successful
# or -1 if the plugin is not registered.
#
# \see RwEngineRegisterPlugin
#
RwInt32
def RwEngineGetPluginOffset(pluginID):
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwEngineGetPluginOffset"))

    offset = _rwPluginRegistryGetPluginOffset(engineTKList, pluginID)

    RWRETURN(offset)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Starting and stoping
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwengine
# \ref RwEngineGetNumSubSystems determines the number of
# rendering subsystems (graphics devices) currently available on the
# platform the RenderWare Graphics engine is running. This function should
# only be called after the engine has been opened.
#
# \return Returns an \ref RwInt32 value equal to the number of rendering subsystems
# if successful or -1 if there is an error.
#
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentSubSystem
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetSubSystemInfo
# \see RwEngineGetVideoModeInfo
# \see RwEngineOpen
#
RwInt32
def RwEngineGetNumSubSystems():
    status: "RwBool" = None
    numSubSystems = 1

    RWAPIFUNCTION(RWSTRING("RwEngineGetNumSubSystems"))
    RWASSERT((RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED) or (RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED))

    status = _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETNUMSUBSYSTEMS, numSubSystems, None, 0)
    if not status:
        #
        # Device does not know about rendering sub systems,
        # not even the default implementation ?!

        RWMESSAGE(("Device does not know about rendering sub systems"))

    RWRETURN(numSubSystems)

#
# \ingroup rwengine
# \ref RwEngineGetSubSystemInfo retrieves information about
# the rendering subsystem (graphics device) corresponding to the specified
# index. This function should only be called after the engine has been opened.
#
# \param subSystemInfo  Pointer to an \ref RwSubSystemInfo value that will receive the information.
# \param subSystemIndex  An \ref RwInt32 value equal to the index of the subsystem.
#
# \return Returns pointer to the \ref RwSubSystemInfo value if successful or
# NULL if there is an error.
#
# \see RwEngineGetNumSubSystems
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentSubSystem
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetVideoModeInfo
# \see RwEngineOpen
#
# \verbatim
# The sequence to print out the identifying names of all graphics devices
# on a particular platform is as follows:
#
# RwInt32 numSubSystems, i;
# RwSubSystemInfo ssInfo;
#
# numSubSystems = RwEngineGetNumSubSystems();
#
# for(i=0; i<numSubSystems; i++)
# {
# RwSubSystemInfo ssInfo;
#
# if( RwEngineGetSubSystemInfo(&ssInfo, i) )
# {
# printf("SubSystem %d: %s\n", i, ssInfo.name );
# }
# }
# \endverbatim
#
RwSubSystemInfo *
def RwEngineGetSubSystemInfo(subSystemInfo, subSystemIndex):
    RWAPIFUNCTION(RWSTRING("RwEngineGetSubSystemInfo"))
    RWASSERT(subSystemInfo)
    RWASSERT(subSystemIndex >= 0)
    RWASSERT((RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED) or (RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED))

    if not _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETSUBSYSTEMINFO, subSystemInfo, None, subSystemIndex):
        # Device doesn't know about rendering sub systems,
        # not even the default implementation ?!

        subSystemInfo = None

    RWRETURN(subSystemInfo)


#
# \ingroup rwengine
# \ref RwEngineGetCurrentSubSystem retrieves the index
# of the currently selected rendering subsystem (graphics device). This
# function should only be called after the engine has been opened.
#
# \return Returns an \ref RwInt32 value equal to the current rendering subsystem if
# successful or -1 if there is an error.
#
# \see RwEngineGetNumSubSystems
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetSubSystemInfo
# \see RwEngineGetVideoModeInfo
# \see RwEngineOpen
#
RwInt32
def RwEngineGetCurrentSubSystem():
    subSystemNumber: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwEngineGetCurrentSubSystem"))
    RWASSERT((RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED) or (RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED))

    if _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETCURRENTSUBSYSTEM, subSystemNumber, None, 0):
        RWRETURN(subSystemNumber)

    # Device doesn't know about rendering sub systems,
    # not even the default implementation ?!
    RWRETURN(-1)

#
# \ingroup rwengine
# \ref RwEngineSetSubSystem is used to set the current rendering
# subsystem (graphic device) to the subsystem with the specified index.
# The rendering subsystem can only be set after the RenderWare Graphics
# engine has been opened.
#
# \param subSystemIndex  An \ref RwInt32 value equal to the subsystem's index
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineGetNumSubSystems
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentSubSystem
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetSubSystemInfo
# \see RwEngineGetVideoModeInfo
# \see RwEngineOpen
#
RwBool
def RwEngineSetSubSystem(subSystemIndex):
    RWAPIFUNCTION(RWSTRING("RwEngineSetSubSystem"))
    RWASSERT(subSystemIndex >= 0)
    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED)

    if _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMSETSUBSYSTEM, None, None, subSystemIndex):
        RWRETURN(True)

    # Device doesn't know about rendering sub systems,
    # not even the default implementation ?!
    RWRETURN(False)

#
# \ingroup rwengine
# \ref RwEngineGetNumVideoModes determines the number of
# video modes available in the currently selected rendering subsystem
# (graphics device). This function should only be called after the engine
# has been opened.
#
# \return Returns an \ref RwInt32 value equal to the number of video modes
# if successful or -1 if there is an error.
#
# \see RwEngineGetNumSubSystems
# \see RwEngineGetCurrentSubSystem
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetSubSystemInfo
# \see RwEngineOpen
#
RwInt32
def RwEngineGetNumVideoModes():
    numModes: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwEngineGetNumVideoModes"))
    RWASSERT((RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED) or (RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED))

    if _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETNUMMODES, numModes, None, 0):
        RWRETURN(numModes)

    # Device doesn't know about modes
    RWRETURN(-1)

#
# \ingroup rwengine
# \ref RwEngineGetVideoModeInfo retrieves information about
# the video mode in the current rendering subsystem (graphics device)
# corresponding to the specified index. This function should
# only be called after the engine has been opened.
#
# \param modeinfo  Pointer to an \ref RwVideoMode value that will receive the
# information.
# \param modeIndex  An \ref RwInt32 value equal to the index of the video mode.
#
# \return Returns a pointer to the \ref RwVideoMode value if successful or
# NULL if there is an error.
#
# \see RwEngineGetNumSubSystems
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentSubSystem
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetSubSystemInfo
# \see RwEngineOpen
#
# \verbatim
# The sequence to print out all the video modes for the current graphics
# device is as follows:
#
# RwInt32 numVideoModes, j;
# RwVideoMode vmodeInfo;
#
# numVideoModes = RwEngineGetNumVideoModes();
#
# for(j=0; j<numVideoModes; j++)
# {
# if( RwEngineGetVideoModeInfo(&vmodeInfo, j) )
# {
# printf("Video Mode %d: %dx%dx%d %s\n", j, vmodeInfo.width, vmodeInfo.height, vmodeInfo.depth, (vmodeInfo.flags & rwVIDEOMODEEXCLUSIVE ? "(EXCLUSIVE)" : "") );
# }
# }
# \endverbatim
#
RwVideoMode *
def RwEngineGetVideoModeInfo(modeinfo, modeIndex):
    RWAPIFUNCTION(RWSTRING("RwEngineGetVideoModeInfo"))
    RWASSERT(modeinfo)
    RWASSERT((RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED) or (RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED))

    if not _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETMODEINFO, modeinfo, None, modeIndex):
        # Device doesn't know about modes
        modeinfo = None

    RWRETURN(modeinfo)


#
# \ingroup rwengine
# \ref RwEngineGetCurrentVideoMode retrieves the index of the
# currently selected video mode. This function should only be called after
# the engine has been opened.
#
# \return Returns an \ref RwInt32 value equal to the current video mode if
# successful or -1 if there is an error.
#
# \see RwEngineGetNumSubSystems
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentSubSystem
# \see RwEngineGetSubSystemInfo
# \see RwEngineGetVideoModeInfo
# \see RwEngineOpen
#
RwInt32
def RwEngineGetCurrentVideoMode():
    curMode: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwEngineGetCurrentVideoMode"))
    RWASSERT((RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED) or (RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED))

    if _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETMODE, curMode, None, 0):
        RWRETURN(curMode)

    # Device doesn't know about modes
    RWRETURN(-1)

#
# \ingroup rwengine
# \ref RwEngineSetVideoMode sets the current video mode
# to the video mode with the specified index. The video mode can only be set
# after the RenderWare Graphics engine has been opened.
#
# \param modeIndex  An \ref RwInt32 value equal to the video mode's index
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineGetNumSubSystems
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentSubSystem
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetSubSystemInfo
# \see RwEngineGetVideoModeInfo
# \see RwEngineOpen
#
RwBool
def RwEngineSetVideoMode(modeIndex):
    RWAPIFUNCTION(RWSTRING("RwEngineSetVideoMode"))
    RWASSERT(modeIndex >= 0)
    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED)

    if _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMUSEMODE, None, None, modeIndex):
        RWRETURN(True)

    # Device failed to set mode
    RWRETURN(False)

#
# \ingroup rwengine
# \ref RwEngineGetTextureMemorySize determines the amount of
# available texture memory.
#
# \return Returns an \ref RwInt32 value giving the number of bytes available for
# allocation to textures.  Returns -1 if the query failed.
#
# \see RwEngineGetMaxTextureSize
#
RwInt32
def RwEngineGetTextureMemorySize():
    texMem: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwEngineGetTextureMemorySize"))
    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED)

    if _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETTEXMEMSIZE, texMem, None, 0):
        RWRETURN(texMem)

    # We don't know how to do this
    RWRETURN(-1)

#
# \ingroup rwengine
# \ref RwEngineGetMaxTextureSize determines the maximum
# dimensions of textures allocatable with this device.
#
# \return Returns an \ref RwInt32 value giving the maximum dimension (in
# texels) of textures that may be allocated.  Returns -1 if the query failed.
#
# \see RwEngineGetTextureMemorySize
#
RwInt32
def RwEngineGetMaxTextureSize():
    maxTexSize: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwEngineGetMaxTextureSize"))
    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED)

    if _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMGETMAXTEXTURESIZE, maxTexSize, None, 0):
        RWRETURN(maxTexSize)

    # We don't know how to do this
    RWRETURN(-1)

#
# \ingroup rwengine
# \ref RwEngineSetFocus changes the focus properties of the
# currently selected rendering subsystem (graphics device). Use this
# function to grab or release the current device focus. This function is
# especially useful for full screen applications.
#
# \param enable  An \ref RwBool value equal to the focus action:
# \li TRUE  - Grab focus.
# \li FALSE - Release focus.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineSetVideoMode
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetNumVideoModes
# \see RwEngineGetVideoModeInfo
#
RwBool
def RwEngineSetFocus(enable):
    RWAPIFUNCTION(RWSTRING("RwEngineSetFocus"))
    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED)

    if _rwDeviceSystemRequest(RWSRCGLOBAL(dOpenDevice), rwDEVICESYSTEMFOCUS, None, None, enable):
        RWRETURN(True)

    # Device failed
    RWRETURN(False)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Open/Close devices
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwengine
# \ref RwEngineGetMetrics gets metrics from RenderWare Graphics
# to evaluate the performance of the system.  Information such as
# current polygon and vertex throughput, and cache swapping occurring in the
# resource arena and texture cache (if applicable) is available.  Metrics are
# only available on a metrics build.
#
# Note: The metrics structure is an accumulated value since the last
# \ref RwCameraShowRaster or \ref RwRasterShowRaster, and is most useful
# when examined immediately before calls to these functions.
#
# \return Returns a pointer to the metrics data block, or NULL on failure.
#
RwMetrics *
def RwEngineGetMetrics():
    RWAPIFUNCTION(RWSTRING("RwEngineGetMetrics"))
    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED)

    RWRETURN(RWSRCGLOBAL(metrics))

#
# \ingroup rwengine
# \ref RwEngineStop stops the RenderWare Graphics engine. This
# function must be called before any attempt is made to close (and then
# terminate, if required) the rendering engine.
#
# Note the sequence of function calls used to run-up and run-down the
# RenderWare Graphics engine is as follows: \ref RwEngineInit,
# \ref RwEngineOpen, \ref RwEngineStart to run-up and \ref RwEngineStop,
# \ref RwEngineClose, \ref RwEngineTerm to run-down.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineInit
# \see RwEngineOpen
# \see RwEngineStart
# \see RwEngineClose
# \see RwEngineTerm
#
RwBool
def RwEngineStop():
    result: "RwBool" = None
    RwDevice *const device = RWSRCGLOBAL(dOpenDevice)

    RWAPIFUNCTION(RWSTRING("RwEngineStop"))
    RWNOTIFY("RwEngineStop"," .. called")

    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED)
    RWCRTCHECKMEMORY()

    # Get the device to remove it's overloads
    _rwDeviceSystemRequest(device, rwDEVICESYSTEMINITIATESTOP, None, None, 0)
    RWNOTIFY("RwEngineStop", " .. got here")

    # De-initialize the plugin memory
    _rwPluginRegistryDeInitObject(engineTKList, RwEngineInstance)
    RWNOTIFY("RwEngineStop", " .. got here")

    result =
    _rwDeviceSystemRequest(device, rwDEVICESYSTEMSTOP, None, None, 0)

    if result:
        RWSRCGLOBAL(engineStatus) = rwENGINESTATUSOPENED

    # Device failed to stop
    RWRETURN(result)

#
# \ingroup rwengine
# \ref RwEngineStart starts the RenderWare Graphics engine. This
# function must only be called after the rendering engine has been
# initialized and opened (in that order). This function also initializes
# the memory requested by all registered plugins.
#
# Note the sequence of function calls used to run-up and run-down the RenderWare
# Graphics engine is as follows: \ref RwEngineInit, \ref RwEngineOpen,
# \ref RwEngineStart to run-up and \ref RwEngineStop, \ref RwEngineClose,
# \ref RwEngineTerm to run-down.
#
# A NULL return value from any of the registered plugin object constructors
# will cause this function to fail.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineInit
# \see RwEngineOpen
# \see RwEngineStop
# \see RwEngineClose
# \see RwEngineTerm
#
RwBool
def RwEngineStart():
    RwDevice *const device = RWSRCGLOBAL(dOpenDevice)
    RWAPIFUNCTION(RWSTRING("RwEngineStart"))

    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED)

    RWNOTIFY("RwEngineStart"," .. called")

    if _rwDeviceSystemRequest(device, rwDEVICESYSTEMSTART, None, None, 0):
        # Initialize the plugin memory
        if _rwPluginRegistryInitObject(engineTKList, RwEngineInstance):
            # Now we can set up the gamma correction - we have an open image module!!!
            RwImageSetGamma(RWSRCGLOBAL(dOpenDevice).gammaCorrection)

            # Get the device to finalise it's objects (device specific overload time)
            _rwDeviceSystemRequest(device, rwDEVICESYSTEMFINALIZESTART, None, None, 0)

            # All done
            RWSRCGLOBAL(engineStatus) = rwENGINESTATUSSTARTED

            RWCRTCHECKMEMORY()

            RWRETURN(True)

        _rwDeviceSystemRequest(device, rwDEVICESYSTEMSTOP, None, None, 0)

    RWRETURN(False)

#
# \ingroup rwengine
# \ref RwEngineClose closes the RenderWare Graphics engine by
# releasing the currently selected rendering subsystem (graphics device).
# This function must only be called after the rendering engine has been
# stopped.
#
# Note the sequence of function calls used to run-up and run-down the
# RenderWare Graphics engine is as follows: \ref RwEngineInit,
# \ref RwEngineOpen, \ref RwEngineStart to run-up and \ref RwEngineStop,
# \ref RwEngineClose, \ref RwEngineTerm to run-down.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineInit
# \see RwEngineOpen
# \see RwEngineStart
# \see RwEngineStop
# \see RwEngineTerm
#
RwBool
def RwEngineClose():
    result = False
    target = None


    RWAPIFUNCTION(RWSTRING("RwEngineClose"))
    RWNOTIFY("RwEngineClose", " .. called")

    RWASSERT(RWSRCGLOBAL(engineStatus) == rwENGINESTATUSOPENED)
    RWCRTCHECKMEMORY()
    target = RWSRCGLOBAL(dOpenDevice)

    result = _rwDeviceSystemRequest(target, rwDEVICESYSTEMCLOSE, None, None, 0)
    if result:
        # #ifndef RWGLOBALSIZE
        instance = None
        #
        # Point back at the static instance
        # so we can blow away the RwEngineInstance
        instance = RwEngineInstance
        RwEngineInstance = (staticGlobals)

        # Copy across the staticGlobals
        # so we don't screw up the debug stuff
        memcpy(RwEngineInstance, instance, len(RwGlobals))

        # Blow away the global variables
        RwFree(instance)
        instance = None
        # #endif /* RWGLOBALSIZE */

        # One less instance to worry about
        engineInstancesOpened -= 1
        RWSRCGLOBAL(engineStatus) = rwENGINESTATUSINITED

    RWRETURN(result)

#
# \ingroup rwengine
# \ref RwEngineOpen initializes the default rendering subsystem
# (graphics device) and video mode. The device is opened on the specified
# display. Once the device has been opened use the API functions
# \ref RwEngineSetSubSystem and \ref RwEngineSetVideoMode to set the display
# device, as appropriate.
#
# This function must only be called after the rendering engine has been
# initialized.
#
# Note the sequence of function calls used to run-up and run-down the
# RenderWare Graphics engine is as follows: \ref RwEngineInit,
# \ref RwEngineOpen, \ref RwEngineStart to run-up and \ref RwEngineStop,
# \ref RwEngineClose, \ref RwEngineTerm to run-down.
#
# \param initParams  A pointer to the \ref RwEngineOpenParams value describing a
# device-dependent parameter (see example below)
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineInit
# \see RwEngineStart
# \see RwEngineStop
# \see RwEngineClose
# \see RwEngineTerm
# \see RwEngineSetSubSystem
# \see RwEngineSetVideoMode
#
# \verbatim
# To open the RenderWare Graphics engine from a Windows application. The variable
# hwnd is a Windows device handle returned from CreateWindow (type HWND).
# Assume the engine has been initialized:
#
# RwEngineOpenParams openParams;
#
# openParams.displayID = hwnd;
# if( !RwEngineOpen(&openParams) )
# {
# RwEngineTerm();
# fprintf(stderr, "RwEngineOpen failed\n");
# ...
# }
# \endverbatim
#
RwBool
def RwEngineOpen(initParams):
    result: "RwBool" = None
    RWAPIFUNCTION(RWSTRING("RwEngineOpen"))

    RWNOTIFY("RwEngineOpen", " .. called")

    # #if (!defined(RWGLOBALSIZE))
    if not RwEngineInstance:
        # Bootstrap the library by giving it some static globals
        # - this happens on subsequent instance generation,
        # not the first
        RwEngineInstance = staticGlobals
    # #endif /* (!defined(RWGLOBALSIZE)) */

    result = ( (RWSRCGLOBAL(engineStatus) == rwENGINESTATUSINITED) )

    if result:
        result = (None != initParams)

        if result:
            # Attempt to get the device block
            RwDevice *const device = _rwDeviceGetHandle()

            result = (None != device)

            if result:
                result = EngineOpen(device, initParams)
                if result:
                    RWSRCGLOBAL(engineStatus) = rwENGINESTATUSOPENED

            # else: Failed to get device handle
        else:
            RWERROR((E_RW_NULLP))
    else:
        RWERROR((E_RW_BADENGINESTATE))

    RWCRTCHECKMEMORY()

    RWRETURN(result)

#
# \ingroup rwengine
# \ref RwEngineTerm terminates the RenderWare Graphics engine.
# Before termination, the engine must first be stopped and then
# closed (in that order).
# This function should be called before the application closes down.
#
# Note the sequence of function calls used to run-up and run-down
# the RenderWare Graphics engine is as follows:
# \ref RwEngineInit, \ref RwEngineOpen, \ref RwEngineStart to run-up and
# \ref RwEngineStop, \ref RwEngineClose, \ref RwEngineTerm to run-down.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineInit
# \see RwEngineOpen
# \see RwEngineStart
# \see RwEngineStop
# \see RwEngineClose
#
RwBool
def RwEngineTerm():
    result: "RwBool" = None

    # #if (0)
    RWAPIFUNCTION(RWSTRING("RwEngineTerm"))
    # #endif /* (0) */

    # Can't shut down whilst there are instances opened

    result = (0 == engineInstancesOpened)

    if result:
        _rwPluginRegistryClose()
        _rwMemoryClose()
        # #ifdef RWDEBUG
        _rwDebugClose()
        # #endif /* RWDEBUG */

        # The processor fast divide mode stuff is done in
        # RwCameraBeginUpdate and RwCameraEndUpdate.

        # Mark the engine as terminated
        RWSRCGLOBAL(engineStatus) = rwENGINESTATUSIDLE

        RWCRTCHECKMEMORY()

        RWCRTHEAPDIFFERENCESINCE(_InitialMemState)


    return (result)

#
# \ingroup rwengine
# \ref RwEngineInit initializes the core of the RenderWare
# Graphics rendering engine.
#
# This function must be called before any other RenderWare function except
# functions listed in \ref rwfreelistoverview.
#
# This function may also be used to specify an alternative interface that
# RenderWare Graphics will use for memory management. If specified, RenderWare
# Graphics will use the supplied memory allocation routines rather than the
# default standard library ones. Specifying NULL for this parameter forces the
# default ones to be used.
#
# \if gcn
# On GameCube specifying NULL will cause RwEngineInit to fail as
# there are no default memory allocation routines.
# \endif
#
# Similarly, a default file system interface is initialized by
# \ref RwEngineInit.
#
# Note the sequence of function calls used to run-up and run-down the
# RenderWare Graphics engine is as follows: \ref RwEngineInit,
# \ref RwEngineOpen, \ref RwEngineStart to run-up and \ref RwEngineStop,
# \ref RwEngineClose, \ref RwEngineTerm to run-down.
#
# Note that the purpose of FreeLists is to improve memory management
# performance. It is recommended that developers benchmark their applications
# with and without the use of FreeLists. FreeLists should be used if
# possible.
#
# Note too that ultimately RenderWare Graphics FreeLists make use of the
# memory functions supplied as the first parameter. Most customers will
# want to use FreeLists as they increase performance.
#
# Running RenderWare Graphics without Freelists is allowed purely to help
# developers observe memory usage since calls to RwMalloc are easily hooked.
#
# \param memFuncs  Pointer to an \ref RwMemoryFunctions value specifying the
# memory management interface (specify NULL to use the default interface).
#
# \param openFlags  Additional parameters for the Initialization of
# RenderWare Graphics. Currently the only flag is whether to use Freelists or
# not. A value of rwENGINEINITNOFREELISTS can be used to tell RenderWare
# Graphics to use \ref RwMalloc and \ref RwFree in place of
# \ref RwFreeListAlloc and
# \ref RwFreeListFree.
#
# \param resArenaSize    An \ref RwUInt32 specifying the size of the memory
# block (in bytes) reserved for the resources instancing arena. Can be set to
# zero if no instance data will be used
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineOpen
# \see RwEngineStart
# \see RwEngineStop
# \see RwEngineClose
# \see RwEngineTerm
# \see RwOsGetMemoryInterface
#
#@{ 20050513 DDonSS : Threadsafe 처리.. 외부 Lock함수 지정 가능하도록 인자 추가
RwBool
def RwEngineInit(memFuncs, lockFuncs, openFlags, resArenaSize):
    #@} DDonSS
    result = False

    # #ifndef RWGLOBALSIZE
    # Bootstrap the library by giving it some static globals
    RwEngineInstance = staticGlobals
    # #endif /* RWGLOBALSIZE */

    #@{ Jaewon 20050603
    # ;)
    RWSRCGLOBAL(debugLogFunc) = None
    #@} Jaewon

    if openFlags & rwENGINEINITNOFREELISTS:
        RWSRCGLOBAL(memoryAlloc) = MallocWrapper
        RWSRCGLOBAL(memoryFree) = FreeWrapper
        _rwFreeListEnable(False)
    else:
        RWSRCGLOBAL(memoryAlloc) = _rwFreeListAllocReal
        RWSRCGLOBAL(memoryFree) = _rwFreeListFreeReal
        _rwFreeListEnable(True)

    #@{ 20050513 DDonSS : Threadsafe
    # #if ( defined WIN32 ) && ( ( defined USE_EXTERNAL_LOCK_FUNCTION ) || ( defined USE_EXTERNAL_LOCK_FUNCTION_WITH_FILEINFO ) )
    # 외부 Lock 함수 지정
    if None != lockFuncs:
        RWSRCGLOBAL( CsInitLock ) = lockFuncs.CsInitLock
        RWSRCGLOBAL( CsLock ) = lockFuncs.CsLock
        RWSRCGLOBAL( CsUnlock ) = lockFuncs.CsUnlock
        RWSRCGLOBAL( CsDelLock ) = lockFuncs.CsDelLock
    # #endif // ( defined WIN32 ) && ( ( defined USE_EXTERNAL_LOCK_FUNCTION ) || ( defined USE_EXTERNAL_LOCK_FUNCTION_WITH_FILEINFO ) )

    # #if ( defined RWDEBUG )
    RWSRCGLOBAL( debugMessage ) = 0
    RWSRCGLOBAL( debugMainThreadId ) = 0
    # #endif
    #@}

    RWSRCGLOBAL(resArenaInitSize) = resArenaSize

    # We mustn't have initted the engine previously
    # We can't use RWASSERTs yet - the library isn't initted
    if RWSRCGLOBAL(engineStatus) == rwENGINESTATUSIDLE:
        RWCRTCHECKMEMORY()
        RWCRTMEMCHECKPOINT(_InitialMemState)

        #
        # The first thing we need is the string operations,
        # so that the debug stuff stands a chance
        result = _rwStringOpen()

        if result:
            # The first thing that must be done is to initialise the
            # debug reporting mechanism
            # #ifdef RWDEBUG
            result = _rwDebugOpen()
            if result:
                pass  # TODO(snake): port the rest of this
                # #endif /* RWDEBUG */
            if True:  # scoped block (python does not have those, so here is an if)
                result = _rwMemoryOpen(memFuncs)
                if result:
                        result = _rwPluginRegistryOpen()
                        if result:
                            result = CorePluginAttach()
                            if result:
                                # Give the drivers a chance to register plugins
                                result = _rwDeviceRegisterPlugin()
                                if result:
                                    # RWREGSETDEBUGTRACE(_T("RWDEBUGTRACE"));
                                    if True:  # scoped block (python does not have those, so here is an if)
                                        RWAPIFUNCTION(RWSTRING("RwEngineInit"))

                                        # We've succeeded
                                        RWSRCGLOBAL(engineStatus) =
                                        rwENGINESTATUSINITED


                                        RWCRTCHECKMEMORY()

                                        RWRETURN(result)
                            _rwPluginRegistryClose()
                    _rwMemoryClose()
                # #ifdef RWDEBUG
                _rwDebugClose()
                # #endif /* RWDEBUG */
            _rwStringClose()

    # We don't have debug macro capability yet
    return result
