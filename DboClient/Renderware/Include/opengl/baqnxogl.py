# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/baqnxogl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/opengl/baqnxogl.c` (599 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baqnxogl.c                                                    *
# *
# Purpose : QNX Photon OpenGL device layer                                *
# *

#
# Includes

# Photon libraries
import pt  # surely this is on PyPI
##include <Ph.h>

# OpenGL libraries
import photon.pdgl  # surely this is on PyPI

# RW type definitions
from badevice import *  # noqa: F403 (it is fine)

# Common driver includes
from barwtyp import *  # noqa: F403 (it is fine)

# Modules needed
from baintogl import *  # noqa: F403 (it is fine)
from bastdogl import *  # noqa: F403 (it is fine)

# This files header
from baogl import *  # noqa: F403 (it is fine)

#
# Local (Static) Prototypes

#
# Globals (across program)
_rwOpenGLExt: "RwOpenGLExtensions" = None


#
# Local (static) Globals
pd_context = None

NumVideoModes = -1
CurrentVideoMode = 0
VideoModes = None
DisplayWindow = None
modeList: "PgVideoModes_t" = None
OriginalDisplaySettings: "PgDisplaySettings_t" = None


QNXTRY = lambda _op: if(-1 == (_op)) { fprintf(stderr, "QNX_FAIL:%s:%d: %s\n", __FILE__, __LINE__, #_op); return False; }

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# System handler
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


RwBool
_rwOpenGLSelectStencilBufferDepth(RwUInt8 depth __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rwOpenGLSelectStencilBufferDepth"))

    RWRETURN(True)

RwBool
_rwOpenGLGetStencilBufferDepth(RwUInt8 *depth)
    RWFUNCTION(RWSTRING("_rwOpenGLGetStencilBufferDepth"))
    RWASSERT(depth)

    if RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED:
        *depth = 0
        RWRETURN(True)
    RWRETURN(False)


RwBool: "static" = None
def OpenGLEnumerateVideoModes():
    int numModes, i

    RWFUNCTION(RWSTRING("OpenGLEnumerateVideoModes"))

    # Query for video modes
    if True:  # scoped block (python does not have those, so here is an if)
        modeInfo = None

        PgGetVideoModeList(modeList)

        if modeList.num_modes == 0:
            # no modes :(
            RWRETURN(False)

        # Allocate space for mode info and retrieve
        numModes = modeList.num_modes + 1
        modeInfo = RwDriverMalloc(len(PgVideoModeInfo_t) * numModes, rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL)
        VideoModes = RwDriverMalloc(len(RwVideoMode) * numModes, rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL)

        # Get first device and set as target
        # BROKEN. For some nice reason these aren't actually defined anywhere but the documentation
        # This causes the PgGetVideoMode call to fail. bastards.  This is because QNX forgot
        # to put them in QNX6 patch B libs!
        # This means we cannot enumerate any devices apart from the main display

        # PdGetDevices(&device, 1);
        # PdSetTargetDevice(NULL, &device);

        # Get video mode information
        # First is desktop windowed mode
        #
        # HACK.  Due to broken libs again we have to call this multiple times to (hopefully) get the
        # correct result. You also have to call PgGetVideoModeInfo each time otherwise it still
        # don't work right.
        for i in range(0, 5):
            PgGetVideoMode(OriginalDisplaySettings)
            PgGetVideoModeInfo(OriginalDisplaySettings.mode, modeInfo[0])

        PgGetVideoModeInfo(OriginalDisplaySettings.mode, modeInfo[0])

        for i in range(1, numModes):
            QNXTRY(PgGetVideoModeInfo(modeList.modes[i-1], modeInfo[i]))

        # Set the renderware versions
        for i in range(0, numModes):
            VideoModes[i].width = modeInfo[i].width
            VideoModes[i].height = modeInfo[i].height
            VideoModes[i].depth = modeInfo[i].bits_per_pixel
            VideoModes[i].flags = (i == 0) ? 0 : rwVIDEOMODEEXCLUSIVE
            # #if (0)  (preprocessor? i barely know her)
            fprintf(stderr, "Mode %d: %dx%d : %d bit\n", i, modeInfo[i].width, modeInfo[i].height, modeInfo[i].bits_per_pixel)
            # #endif /* (0) */

    # Set global data now we're done
    NumVideoModes = numModes

    RWRETURN(True)


#
# _rwDeviceRegisterPlugin
#
# On entry   :
# On exit    : TRUE on success
RwBool
_rwDeviceRegisterPlugin(void)
    RWFUNCTION(RWSTRING("_rwDeviceRegisterPlugin"))

    #
    # Gives the device a change to register it's plugins.

    # Reserve some memory inside raster structures
    # for storing data that the OpenGL library needs
    # to make a new texture current in the render state
    RasterExtOffset = RwRasterRegisterPlugin(len(_rwGlRasterExt), rwID_DEVICEMODULE, None, None, None)

    if 0 > RasterExtOffset:
        RWRETURN(False)

    RWRETURN(True)


#
# _rwOpenGLSystem
#
# On entry   : Request
# : Data out
# : Data in/out
# : Number in
# On exit    : TRUE on success

RwBool
_rwOpenGLSystem(RwInt32 nRequest, void *pOut,void *pInOut,RwInt32 nIn)
    RWFUNCTION(RWSTRING("_rwOpenGLSystem"))

    match nRequest:
        # Dos Controls

        case rwDEVICESYSTEMUSEMODE:
            if (nIn >= 0) and (nIn < NumVideoModes):
                CurrentVideoMode = nIn
                RWRETURN(True)
            RWRETURN(False)

        case rwDEVICESYSTEMGETNUMMODES:
            npOut = pOut

            (*npOut) = NumVideoModes

            RWRETURN(True)

        case rwDEVICESYSTEMGETMODEINFO:
            mode = pOut

            *mode = VideoModes[nIn]

            RWRETURN(True)

        case rwDEVICESYSTEMGETMODE:
            npOut = pOut

            if CurrentVideoMode >= 0:
                (*npOut) = CurrentVideoMode
                RWRETURN(True)

            # It's a bad time
            RWRETURN(False)

        case rwDEVICESYSTEMFOCUS:
            RWRETURN(True)

        # Opening/Closing

        # Gives the device access to the libraries device block

        case rwDEVICESYSTEMREGISTER:
            device = pOut
            memFuncs = pInOut

            # Set up the fast device access..
            (*device) = (*_rwDeviceGetHandle())


            _rwOpenGLIm2DOpen(device)
            dgGGlobals.memFuncs = memFuncs

            RWRETURN(True)

        # Opening/Closing

        # The purpose of Open is to put the hardware in a state where
        # it can be queried (about its capabilities). This function also
        # tests if it is a candidate at all (like it can be started at all). NOTE this includes setting up a minimal set of standard
        # handlers that can be used for querying the device.

        case rwDEVICESYSTEMOPEN:
            DisplayWindow = ((pInOut).displayID)

            if not OpenGLEnumerateVideoModes():
                RWRETURN(False)

            # Open the OpenGL module
            if not _rwOpenGLOpen():
                RWRETURN(False)

            RWRETURN(True)

        # The purpose of Close is to remove any set up that was performed
        # by Open

        case rwDEVICESYSTEMCLOSE:
            # Shut down OpenGL
            _rwOpenGLClose()

            # No mode selected
            CurrentVideoMode = -1

            RwDriverFree(VideoModes)

            RWRETURN(True)

        # Starting stopping

        # Start means that this bit of hardware has been selected for
        # rendering - so get it into a state ready for rendering

        case rwDEVICESYSTEMSTART:
            uint64_t glAttribs[32], ngl = 0
            winArgs = [None] * 32  # was PtArg_t[32]
            numWinArgs = 0
            dim: "PhDim_t" = None
            windowPos = [ 0, 0]

            # Force hardware
            #      glAttribs[ngl++] = PHOGL_ATTRIB_FORCE_SW;

            dim.w = VideoModes[CurrentVideoMode].width
            dim.h = VideoModes[CurrentVideoMode].height

            # Setup attributes
            if VideoModes[CurrentVideoMode].flags & rwVIDEOMODEEXCLUSIVE:
                glAttribs[ngl += 1] = PHOGL_ATTRIB_FULLSCREEN
                glAttribs[ngl += 1] = PHOGL_ATTRIB_DIRECT
                glAttribs[ngl += 1] = PHOGL_ATTRIB_FULLSCREEN_BEST
                glAttribs[ngl += 1] = PHOGL_ATTRIB_FULLSCREEN_CENTER

                # Resize window
                PtSetArg(winArgs[numWinArgs += 1], Pt_ARG_DIM, dim, 0)

                # Change video mode
                if True:  # scoped block (python does not have those, so here is an if)
                    settings: "PgDisplaySettings_t" = None

                    settings.mode = modeList.modes[CurrentVideoMode]
                    settings.refresh = 0
                    settings.flags = 0
                    QNXTRY(PgSetVideoMode(settings))
                # Setup window for full screen
                if True:  # scoped block (python does not have those, so here is an if)
                    PtSetArg(winArgs[numWinArgs += 1], Pt_ARG_WINDOW_STATE, Pt_TRUE, Ph_WM_STATE_ISFRONT | Ph_WM_STATE_ISFOCUS)

                    PtSetArg(winArgs[numWinArgs += 1], Pt_ARG_WINDOW_MANAGED_FLAGS, Pt_TRUE, Ph_WM_FFRONT | Ph_WM_CLOSE | Ph_WM_TOFRONT | Ph_WM_CONSWITCH)

                    PtSetArg(winArgs[numWinArgs += 1], Pt_ARG_POS, windowPos, 0)

                    PtSetArg(winArgs[numWinArgs += 1], Pt_ARG_WINDOW_RENDER_FLAGS, Pt_FALSE, ~0)

            if VideoModes[CurrentVideoMode].depth > 0:
                glAttribs[ngl += 1] = PHOGL_ATTRIB_DEPTH_BITS
                glAttribs[ngl += 1] = 16

            # End of attributes
            glAttribs[ngl] = PHOGL_ATTRIB_NONE

            # Update window resources
            if numWinArgs:
                PtSetResources(DisplayWindow, numWinArgs, winArgs)

            # Create a rendering context
            pd_context = PdCreateOpenGLContext(2, /* Number of buffers */ dim, /* Screen dimensions */ 0, /* Screen bit depth */ glAttribs);/* Create attributes */

            if None == pd_context:
                fprintf(stderr, "Unable to make create render context\n")

                RWRETURN(False)

            # Bind the rendering context to the window and force update
            if None == PhDCSetCurrent(pd_context):
                fprintf(stderr, "QNX FAIL: Unable to set rendering context\n")

                RWRETURN(False)

            QNXTRY(PtReRealizeWidget(DisplayWindow))
            QNXTRY(PtWindowFocus(DisplayWindow))

            # Set up the rendering state
            _rwOpenGLSetInitialRenderState()

            # All done
            RWRETURN(True)

        # Puts back the hardware into the state it was in immediately
        # after being opened

        case rwDEVICESYSTEMSTOP:

            # close the renderstate module
            _rwOpenGLRenderStateClose()

            # Shut down OpenGL
            if pd_context:
                PhDCSetCurrent(None)
                PhDCRelease(pd_context)
                pd_context = None

            # Reset video mode if it has changed
            if OriginalDisplaySettings.mode != modeList.modes[CurrentVideoMode]:
                QNXTRY(PgSetVideoMode(OriginalDisplaySettings))

            # All done
            RWRETURN(True)

        # pipeline initialisation
        case rwDEVICESYSTEMINITPIPELINE:
            RWRETURN(True)


        # standard device functions

        case rwDEVICESYSTEMSTANDARDS:
            _rwOpenGLSetStandards(pOut, nIn)

            RWRETURN(True)

        case rwDEVICESYSTEMGETID:
            *pOut = rwDEVICE_OPENGL

            RWRETURN(True)

        case _:
            break

    # Ah ha, something that's not supported in the device

    RWRETURN(False)



#
# _rwOpenGLRasterShowRaster
#
# On entry   : Camera
# : Device specific parameter (HWND)
# On exit    : TRUE on success

RwBool
_rwOpenGLRasterShowRaster(void *pInOut __RWUNUSED__, void *pIn __RWUNUSED__, RwInt32 nIn __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rwOpenGLRasterShowRaster"))

    QNXTRY(PdOpenGLContextSwapBuffers(pd_context))

    RWRETURN(True)


RwBool
_rwOpenGLMakeCurrent()
    RWFUNCTION(RWSTRING("_rwOpenGLMakeCurrent"))

    RWRETURN(True)

#
# _rwOpenGLGetEngineWindowHeight
#
# On entry   : void
# On exit    : TRUE on success

RwInt32
_rwOpenGLGetEngineWindowHeight()
    RWFUNCTION(RWSTRING("_rwOpenGLGetEngineWindowHeight"))


    RWRETURN(VideoModes[CurrentVideoMode].height)

#
# _rwOpenGLGetEngineZBufferDepth
#
# On entry   : void
# On exit    : TRUE on success

RwInt32
_rwOpenGLGetEngineZBufferDepth()
    RWFUNCTION(RWSTRING("_rwOpenGLGetEngineZBufferDepth"))

    RWRETURN(32)



# #ifdef RWDEBUG

# Do a check that our render state has not thrown up any errors
void
_rwOpenGLErrorCheck( const RwChar filename[], const RwUInt32 lineNumber )
    errorFlag = glGetError()

    RWFUNCTION(RWSTRING("_rwOpenGLErrorCheck"))

    if errorFlag != GL_NO_ERROR:
        print("Warning: OpenGL error flag set ("); switch (errorFlag)

    RWRETURNVOID()

# #endif
