# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/bawinogl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/opengl/bawinogl.c` (1859 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bawinogl.c                                                    *
# *
# Purpose : OpenGL device layer                                           *
# *

#
# Includes

# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI

from barwtyp import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)

from cpuext import *  # noqa: F403 (it is fine)
# #if !defined( NOASM )
from x86matml import *  # noqa: F403 (it is fine)
from x86matvc import *  # noqa: F403 (it is fine)
from baprocfp import *  # noqa: F403 (it is fine)
# #endif /* !defined( NOASM ) */

from baogl import *  # noqa: F403 (it is fine)
from bastdogl import *  # noqa: F403 (it is fine)
from drvfns import *  # noqa: F403 (it is fine)

from barastgl import *  # noqa: F403 (it is fine)
from baim2dgl import *  # noqa: F403 (it is fine)
from baintogl import *  # noqa: F403 (it is fine)
from bavagl import *  # noqa: F403 (it is fine)
from barstate import *  # noqa: F403 (it is fine)


# #if 0
OFFEREXTENSION = lambda extension: None
(MessageBox(Window, \ TEXT(extension), \ TEXT("OpenGL Extensions"), \ MB_YESNO | MB_ICONQUESTION | MB_APPLMODAL) == IDYES)
# #else
OFFEREXTENSION = lambda extension: 1
# #endif

IssueDebugString = lambda _str: OutputDebugString((_str));

# #if (!defined(ENUM_CURRENT_SETTINGS))
# C.f
# Program Files/Microsoft Visual Studio/VC98/Include/WINUSER.H
ENUM_CURRENT_SETTINGS = (~0)
# #endif /* (!defined(ENUM_CURRENT_SETTINGS)) */

#
# Local (Static) Prototypes

#
# Globals (across program)

_rwOpenGLExt: "RwOpenGLExtensions" = None

PIXELFORMATDESCRIPTOR _rwOpenGLPixelFormatDesc =
    len(PIXELFORMATDESCRIPTOR), /* size of self pfd */
    1, /* version number */
    PFD_DRAW_TO_WINDOW | /* support window */
    PFD_SUPPORT_OPENGL | /* support OpenGL */
    PFD_DOUBLEBUFFER, /* double buffered */
    PFD_TYPE_RGBA, /* RGBA type */
    16, /* 16-bit color depth */
    0, 0, 0, 0, 0, 0, /* color bits ignored */
    0, /* no alpha buffer */
    0, /* shift bit ignored */
    0, /* no accumulation buffer */
    0, 0, 0, 0, /* accum bits ignored */
    16, /* 16-bit z-buffer */
    8, /* 8-bit stencil buffer */
    0, /* no auxiliary buffer */
    PFD_MAIN_PLANE, /* main layer */
    0, /* reserved */
    0, 0, 0 /* layer masks ignored */


#
# Local (static) Globals

RenderContext: "HGLRC" = None
Window: "HWND" = None
DeviceContext: "HDC" = None

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    fullScreen: "RwBool" = None
    vidMode: "DEVMODE" = None
rwOglVideoMode

VideoModes = None

NumVideoModes = 0
CurrentVideoMode = 0

SSEsupported = False

cachedWinStyle = 0
cachedWinRect = [ 0, 0, 0, 0 ]
engineStarted = False


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# System handler
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


__cdecl: "int" = None
def OpenGLCompareVideoModes(elem1, elem2):
    const rwOglVideoMode *mode1 =
    elem1
    const rwOglVideoMode *mode2 =
    elem2

    RWFUNCTION(RWSTRING("OpenGLCompareVideoModes"))
    RWASSERT(elem1)
    RWASSERT(elem2)

    if (mode1.vidMode.dmBitsPerPel == mode2.vidMode.dmBitsPerPel) and (mode1.vidMode.dmPelsWidth == mode2.vidMode.dmPelsWidth) and (mode1.vidMode.dmPelsHeight == mode2.vidMode.dmPelsHeight):
        RWRETURN(0)

    if (mode1.vidMode.dmBitsPerPel == mode2.vidMode.dmBitsPerPel) and (mode1.vidMode.dmPelsWidth == mode2.vidMode.dmPelsWidth) and (mode1.vidMode.dmPelsHeight < mode2.vidMode.dmPelsHeight):
        RWRETURN(-1)

    if (mode1.vidMode.dmBitsPerPel == mode2.vidMode.dmBitsPerPel) and (mode1.vidMode.dmPelsWidth < mode2.vidMode.dmPelsWidth):
        RWRETURN(-1)

    if mode1.vidMode.dmBitsPerPel < mode2.vidMode.dmBitsPerPel:
        RWRETURN(-1)

    RWRETURN(1)


RwBool: "static" = None
def OpenGLEnumerateVideoModes():
    devmode: "DEVMODE" = None
    /* dummy device mode settings */
    count = 0

    RWFUNCTION(RWSTRING("OpenGLEnumerateVideoModes"))

    #
    # Get the total number of modes so we can allocate memory for all
    # of them.
    NumVideoModes = 0
    while EnumDisplaySettings(None, NumVideoModes, devmode):
        NumVideoModes += 1

    #
    # Fill an array with all the devmodes so we don't have to keep
    # grabbing them.
    VideoModes =
    RwDriverMalloc(len(rwOglVideoMode) * NumVideoModes, rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL)

    if VideoModes == None:
        RWRETURN(False)

    EnumDisplaySettings(None, ENUM_CURRENT_SETTINGS, VideoModes[0].vidMode)
    VideoModes[0].fullScreen = False

    NumVideoModes = 1
    while EnumDisplaySettings(None, count += 1, devmode):
        currModeTotal = NumVideoModes - 1
        modeNotFound = True

        while currModeTotal:
            if ((devmode.dmPelsWidth == VideoModes[currModeTotal].vidMode.dmPelsWidth) and (devmode.dmPelsHeight == VideoModes[currModeTotal].vidMode.dmPelsHeight) and (devmode.dmBitsPerPel == VideoModes[currModeTotal].vidMode.dmBitsPerPel)):
                modeNotFound = False

            currModeTotal -= 1

        # We've found a new mode!  And let's make sure it has a usable depth
        if modeNotFound and (devmode.dmBitsPerPel >= 16):
            VideoModes[NumVideoModes].vidMode = devmode
            VideoModes[NumVideoModes].fullScreen = True

            NumVideoModes += 1

    # Finally, sort our video mode list into some nice order
    qsort(VideoModes + 1, NumVideoModes-1, len(rwOglVideoMode), OpenGLCompareVideoModes)

    RWRETURN(True)

RwBool: "static" = None
def OpenGLLoadExtensions():
    _glActiveTextureARB = RWSTRING( "glActiveTextureARB" )
    _glClientActiveTextureARB = RWSTRING( "glClientActiveTextureARB" )
    _glMultiTexCoord2fvARB = RWSTRING( "glMultiTexCoord2fvARB" )
    _glFlushVertexArrayRangeNV = RWSTRING( "glFlushVertexArrayRangeNV" )
    _glLockArraysEXT = RWSTRING( "glLockArraysEXT" )
    _glLockArraysSGI = RWSTRING( "glLockArraysSGI" )
    _glUnlockArraysEXT = RWSTRING( "glUnlockArraysEXT" )
    _glUnlockArraysSGI = RWSTRING( "glUnlockArraysSGI" )
    _glVertexArrayRangeNV = RWSTRING( "glVertexArrayRangeNV" )
    _wglAllocateMemoryNV = RWSTRING( "wglAllocateMemoryNV" )
    _wglFreeMemoryNV = RWSTRING( "wglFreeMemoryNV" )
    _glGenFencesNV = RWSTRING( "glGenFencesNV" )
    _glDeleteFencesNV = RWSTRING( "glDeleteFencesNV" )
    _glSetFenceNV = RWSTRING( "glSetFenceNV" )
    _glFinishFenceNV = RWSTRING( "glFinishFenceNV" )
    _glIsFenceNV = RWSTRING( "glIsFenceNV" )
    _glTestFenceNV = RWSTRING( "glTestFenceNV" )
    _glNewObjectBufferATI = RWSTRING( "glNewObjectBufferATI" )
    _glIsObjectBufferATI = RWSTRING( "glIsObjectBufferATI" )
    _glFreeObjectBufferATI = RWSTRING( "glFreeObjectBufferATI" )
    _glUpdateObjectBufferATI = RWSTRING( "glUpdateObjectBufferATI" )
    _glArrayObjectATI = RWSTRING( "glArrayObjectATI" )
    _glCompressedTexImage3DARB = RWSTRING( "glCompressedTexImage3DARB" )
    _glCompressedTexImage2DARB = RWSTRING( "glCompressedTexImage2DARB" )
    _glCompressedTexImage1DARB = RWSTRING( "glCompressedTexImage1DARB" )
    _glCompressedTexSubImage3DARB = RWSTRING( "glCompressedTexSubImage3DARB" )
    _glCompressedTexSubImage2DARB = RWSTRING( "glCompressedTexSubImage2DARB" )
    _glCompressedTexSubImage1DARB = RWSTRING( "glCompressedTexSubImage1DARB" )
    _glGetCompressedTexImageARB = RWSTRING( "glGetCompressedTexImageARB" )

    _GL_ARB_multitexture = RWSTRING( "GL_ARB_multitexture" )
    _GL_EXT_compiled_vertex_array = RWSTRING( "GL_EXT_compiled_vertex_array" )
    _GL_NV_vertex_array_range = RWSTRING( "GL_NV_vertex_array_range" )
    _GL_NV_fence = RWSTRING( "GL_NV_fence" )
    _GL_SGI_compiled_vertex_array = RWSTRING( "GL_SGI_compiled_vertex_array" )
    _GL_ARB_texture_env_combine = RWSTRING( "GL_ARB_texture_env_combine" )
    _GL_ARB_texture_env_add = RWSTRING( "GL_ARB_texture_env_add" )
    _GL_ARB_texture_cube_map = RWSTRING( "GL_ARB_texture_cube_map" )
    _GL_NV_vertex_array_range2 = RWSTRING( "GL_NV_vertex_array_range2" )
    _GL_EXT_texture_filter_anisotropic = RWSTRING( "GL_EXT_texture_filter_anisotropic" )
    _GL_ATI_vertex_array_object = RWSTRING( "GL_ATI_vertex_array_object" )
    _GL_ARB_texture_compression = RWSTRING( "GL_ARB_texture_compression" )
    _GL_EXT_texture_compression_s3tc = RWSTRING( "GL_EXT_texture_compression_s3tc" )
    _GL_ARB_texture_mirrored_repeat = RWSTRING( "GL_ARB_texture_mirrored_repeat" )
    _GL_SGIS_generate_mipmap = RWSTRING( "GL_SGIS_generate_mipmap" )
    _GL_EXT_texture_edge_clamp = RWSTRING( "GL_EXT_texture_edge_clamp" )
    _GL_NV_blend_square = RWSTRING( "GL_NV_blend_square" )


    RWFUNCTION( RWSTRING( "OpenGLLoadExtensions" ) )

    # Set up extensions
    if False != RwOpenGLIsExtensionSupported( _GL_EXT_compiled_vertex_array ):
        if OFFEREXTENSION(_GL_EXT_compiled_vertex_array):
            _rwOpenGLExt.LockArrays =
            wglGetProcAddress(_glLockArraysEXT)
            RWASSERT( None != _rwOpenGLExt.LockArrays )

            _rwOpenGLExt.UnlockArrays =
            wglGetProcAddress(_glUnlockArraysEXT)
            RWASSERT( None != _rwOpenGLExt.UnlockArrays )
    elif False != RwOpenGLIsExtensionSupported( _GL_SGI_compiled_vertex_array ):
        # Maybe we're using SGI's implementation rather than M$'s
        if OFFEREXTENSION(_GL_SGI_compiled_vertex_array):
            _rwOpenGLExt.LockArrays =
            wglGetProcAddress(_glLockArraysSGI)
            RWASSERT( None != _rwOpenGLExt.LockArrays )

            _rwOpenGLExt.UnlockArrays =
            wglGetProcAddress(_glUnlockArraysSGI)
            RWASSERT( None != _rwOpenGLExt.UnlockArrays )

    if False != RwOpenGLIsExtensionSupported( _GL_NV_fence ):
        if OFFEREXTENSION(_GL_NV_fence):
            _rwOpenGLExt.GenFencesNV =
            wglGetProcAddress( _glGenFencesNV )
            RWASSERT( None != _rwOpenGLExt.GenFencesNV )

            _rwOpenGLExt.DeleteFencesNV =
            wglGetProcAddress( _glDeleteFencesNV )
            RWASSERT( None != _rwOpenGLExt.DeleteFencesNV )

            _rwOpenGLExt.SetFenceNV =
            wglGetProcAddress( _glSetFenceNV )
            RWASSERT( None != _rwOpenGLExt.SetFenceNV )

            _rwOpenGLExt.FinishFenceNV =
            wglGetProcAddress( _glFinishFenceNV )
            RWASSERT( None != _rwOpenGLExt.FinishFenceNV )

            _rwOpenGLExt.IsFenceNV =
            wglGetProcAddress( _glIsFenceNV )
            RWASSERT( None != _rwOpenGLExt.IsFenceNV )

            _rwOpenGLExt.TestFenceNV =
            wglGetProcAddress( _glTestFenceNV )
            RWASSERT( None != _rwOpenGLExt.TestFenceNV )

    if False != RwOpenGLIsExtensionSupported( _GL_NV_vertex_array_range ):
        if OFFEREXTENSION(_GL_NV_vertex_array_range):
            _rwOpenGLExt.FlushVertexArrayRangeNV =
            wglGetProcAddress( _glFlushVertexArrayRangeNV )
            RWASSERT( None != _rwOpenGLExt.FlushVertexArrayRangeNV )

            _rwOpenGLExt.VertexArrayRangeNV =
            wglGetProcAddress( _glVertexArrayRangeNV )
            RWASSERT( None != _rwOpenGLExt.VertexArrayRangeNV )

            _rwOpenGLExt.AllocateMemoryNV =
            wglGetProcAddress( _wglAllocateMemoryNV )
            RWASSERT( None != _rwOpenGLExt.AllocateMemoryNV )

            _rwOpenGLExt.FreeMemoryNV =
            wglGetProcAddress( _wglFreeMemoryNV )
            RWASSERT( None != _rwOpenGLExt.FreeMemoryNV )

            # assumes support for GL_NV_vertex_array_range
            if False != RwOpenGLIsExtensionSupported( _GL_NV_vertex_array_range2 ):
                if OFFEREXTENSION( _GL_NV_vertex_array_range2 ):
                    _rwOpenGLExt.VertexArrayRange2NV = True

            # allocate video memory for vertex storage
            if False == _rwOpenGLVertexHeapCreate():
                _rwOpenGLExt.FlushVertexArrayRangeNV = None
                _rwOpenGLExt.VertexArrayRangeNV = None
                _rwOpenGLExt.AllocateMemoryNV = None
                _rwOpenGLExt.FreeMemoryNV = None

                _rwOpenGLExt.GenFencesNV = None
                _rwOpenGLExt.DeleteFencesNV = None
                _rwOpenGLExt.SetFenceNV = None
                _rwOpenGLExt.FinishFenceNV = None
                _rwOpenGLExt.IsFenceNV = None
                _rwOpenGLExt.TestFenceNV = None

                _rwOpenGLExt.VertexArrayRange2NV = False

    if False != RwOpenGLIsExtensionSupported( _GL_ARB_texture_env_add ):
        if OFFEREXTENSION( _GL_ARB_texture_env_add ):
            _rwOpenGLExt.TextureEnvAddARB = True

    if False != RwOpenGLIsExtensionSupported( _GL_ARB_texture_cube_map ):
        if OFFEREXTENSION( _GL_ARB_texture_cube_map ):
            _rwOpenGLExt.TextureCubeMapARB = True
            glGetIntegerv( GL_MAX_CUBE_MAP_TEXTURE_SIZE_ARB, (GLint *)&(_rwOpenGLExt.MaxCubeMapSize) )

    if False != RwOpenGLIsExtensionSupported( _GL_EXT_texture_filter_anisotropic ):
        if OFFEREXTENSION( _GL_EXT_texture_filter_anisotropic ):
            glGetIntegerv( GL_MAX_TEXTURE_MAX_ANISOTROPY_EXT, (GLint *)&(_rwOpenGLExt.MaxTextureAnisotropy) )

    if False != RwOpenGLIsExtensionSupported( _GL_ARB_texture_mirrored_repeat ):
        if OFFEREXTENSION( _GL_ARB_texture_mirrored_repeat ):
            _rwOpenGLExt.TextureMirroredRepeatARB = True

    if False != RwOpenGLIsExtensionSupported( _GL_SGIS_generate_mipmap ):
        if OFFEREXTENSION( _GL_SGIS_generate_mipmap ):
            _rwOpenGLExt.GenerateMipmapSGIS = True

    if False != RwOpenGLIsExtensionSupported( _GL_NV_blend_square ):
        if OFFEREXTENSION( _GL_NV_blend_square ):
            _rwOpenGLExt.BlendSquareNV = True

    # OpenGL 1.1 and above required from hereon
    if rwstrcmp( glGetString( GL_VERSION ), RWSTRING("1.1") ) < 0:
        RWRETURN( True )

    if False != RwOpenGLIsExtensionSupported( _GL_ATI_vertex_array_object ):
        if OFFEREXTENSION( _GL_ATI_vertex_array_object ):
            _rwOpenGLExt.NewObjectBufferATI =
            wglGetProcAddress(_glNewObjectBufferATI)
            RWASSERT( None != _rwOpenGLExt.NewObjectBufferATI )

            _rwOpenGLExt.IsObjectBufferATI =
            wglGetProcAddress(_glIsObjectBufferATI)
            RWASSERT( None != _rwOpenGLExt.IsObjectBufferATI )

            _rwOpenGLExt.FreeObjectBufferATI =
            wglGetProcAddress(_glFreeObjectBufferATI)
            RWASSERT( None != _rwOpenGLExt.FreeObjectBufferATI )

            _rwOpenGLExt.UpdateObjectBufferATI =
            wglGetProcAddress(_glUpdateObjectBufferATI)
            RWASSERT( None != _rwOpenGLExt.UpdateObjectBufferATI )

            _rwOpenGLExt.ArrayObjectATI =
            wglGetProcAddress(_glArrayObjectATI)
            RWASSERT( None != _rwOpenGLExt.ArrayObjectATI )

    if False != _rwOpenGLExt.TextureCubeMapARB:
        # texture compression depends on cube map as cube maps may be stored in compressed form
        if False != RwOpenGLIsExtensionSupported( _GL_ARB_texture_compression ):
            if OFFEREXTENSION( _GL_ARB_texture_compression ):
                _rwOpenGLExt.CompressedTexImage3DARB =
                wglGetProcAddress(_glCompressedTexImage3DARB)
                RWASSERT( None != _rwOpenGLExt.CompressedTexImage3DARB )

                _rwOpenGLExt.CompressedTexImage2DARB =
                wglGetProcAddress(_glCompressedTexImage2DARB)
                RWASSERT( None != _rwOpenGLExt.CompressedTexImage2DARB )

                _rwOpenGLExt.CompressedTexImage1DARB =
                wglGetProcAddress(_glCompressedTexImage1DARB)
                RWASSERT( None != _rwOpenGLExt.CompressedTexImage1DARB )

                _rwOpenGLExt.CompressedTexSubImage3DARB =
                wglGetProcAddress(_glCompressedTexSubImage3DARB)
                RWASSERT( None != _rwOpenGLExt.CompressedTexSubImage3DARB )

                _rwOpenGLExt.CompressedTexSubImage2DARB =
                wglGetProcAddress(_glCompressedTexSubImage2DARB)
                RWASSERT( None != _rwOpenGLExt.CompressedTexSubImage2DARB )

                _rwOpenGLExt.CompressedTexSubImage1DARB =
                wglGetProcAddress(_glCompressedTexSubImage1DARB)
                RWASSERT( None != _rwOpenGLExt.CompressedTexSubImage1DARB )

                _rwOpenGLExt.GetCompressedTexImageARB =
                wglGetProcAddress(_glGetCompressedTexImageARB)
                RWASSERT( None != _rwOpenGLExt.GetCompressedTexImageARB )

    if None != _rwOpenGLExt.CompressedTexImage1DARB:
        # S3TC texture compression is built upon ARB texture compression
        if False != RwOpenGLIsExtensionSupported( _GL_EXT_texture_compression_s3tc ):
            if OFFEREXTENSION( _GL_EXT_texture_compression_s3tc ):
                _rwOpenGLExt.TextureCompressionS3TCEXT = True

    # OpenGL 1.2 and above required from hereon
    if rwstrcmp( glGetString( GL_VERSION ), RWSTRING("1.2") ) < 0:
        RWRETURN( True )

    if False != RwOpenGLIsExtensionSupported( _GL_ARB_multitexture ):
        if OFFEREXTENSION( _GL_ARB_multitexture ):
            _rwOpenGLExt.ActiveTextureARB =
            wglGetProcAddress(_glActiveTextureARB)
            RWASSERT( None != _rwOpenGLExt.ActiveTextureARB )

            _rwOpenGLExt.ClientActiveTextureARB =
            wglGetProcAddress(_glClientActiveTextureARB)
            RWASSERT( None != _rwOpenGLExt.ClientActiveTextureARB )

            _rwOpenGLExt.MultiTexCoord2fvARB =
            wglGetProcAddress(_glMultiTexCoord2fvARB)
            RWASSERT( None != _rwOpenGLExt.MultiTexCoord2fvARB )

            glGetIntegerv( GL_MAX_TEXTURE_UNITS_ARB, (GLint *)&(_rwOpenGLExt.MaxTextureUnits) )

            # GL_ARB_texture_env_combine requires multitexturing
            if False != RwOpenGLIsExtensionSupported( _GL_ARB_texture_env_combine ):
                if OFFEREXTENSION( _GL_ARB_texture_env_combine ):
                    _rwOpenGLExt.TextureEnvCombineARB = True

    if False != RwOpenGLIsExtensionSupported( _GL_EXT_texture_edge_clamp ):
        if OFFEREXTENSION( GL_EXT_texture_edge_clamp ):
            _rwOpenGLExt.TextureEdgeClampEXT = True

    RWRETURN( True )

#
# _rwOpenGLWinRasterContextCtor
#
# On entry   : Object, offset, size
# On exit    : Object pointer on success

static void *
_rwOpenGLWinRasterContextCtor( void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    rasterExt: "_rwOpenGLRasterExt" = None

    RWFUNCTION( RWSTRING( "_rwOpenGLWinRasterContextCtor" ) )

    RWASSERT( None != object )

    rasterExt = RASTEREXTFROMRASTER(object)

    # these are used to detect when we are using a camera for the first time
    rasterExt.window = None
    rasterExt.context = None

    RWRETURN( object )


#
# _rwOpenGLWinRasterContextDtor
#
# On entry   : Object, offset, size
# On exit    : Object pointer on success

static void *
_rwOpenGLWinRasterContextDtor( void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    rasterExt: "_rwOpenGLRasterExt" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLWinRasterContextDtor" ) )

    RWASSERT( None != object )

    rasterExt = RASTEREXTFROMRASTER(object)

    if None != rasterExt.context:
        ReleaseDC( rasterExt.window, rasterExt.context )
        rasterExt.context = None

    RWRETURN( object )


#
# _rwOpenGLCameraAttachWindow
#
# On entry   : camera and window handle
# On exit    : TRUE on success
RwBool
_rwOpenGLCameraAttachWindow(void *camera, void *window)
    rv = False
    rasterExt: "_rwOpenGLRasterExt" = None
    pf: "int" = None
    rect: "RECT" = None
    raster: "RwRaster" = None
    zRaster: "RwRaster" = None
    deviceContext: "HDC" = None
    rwCamera: "RwCamera" = None

    RWFUNCTION(RWSTRING("_rwOpenGLCameraAttachWindow"))
    RWASSERT(camera)
    RWASSERT(window)

    if False == VideoModes[CurrentVideoMode].fullScreen:
        if Window != window:
            #
            # Set the correct Pixel format of the new window
            deviceContext = GetDC(window)

            pf = ChoosePixelFormat(deviceContext, _rwOpenGLPixelFormatDesc)
            if pf == 0:
                ReleaseDC(window, deviceContext)
                RWRETURN( rv )

            if SetPixelFormat(deviceContext, pf, _rwOpenGLPixelFormatDesc) == False:
                ReleaseDC(window, deviceContext)
                RWRETURN( rv )

            # Ah, but what did OpenGL actually give us?
            DescribePixelFormat(deviceContext, pf, len(PIXELFORMATDESCRIPTOR), _rwOpenGLPixelFormatDesc)

            GetClientRect(window, rect)


            rwCamera = camera
            #
            # Create the rasters for the new window
            raster = RwCameraGetRaster(rwCamera)
            if None != raster:
                RwRasterDestroy(raster)

            raster = RwRasterCreate(rect.right, rect.bottom, 0, rwRASTERTYPECAMERA)
            if None != raster:
                RwCameraSetRaster(rwCamera, raster)

            zRaster = RwCameraGetZRaster(rwCamera)
            if None != zRaster:
                RwRasterDestroy(zRaster)

            zRaster = RwRasterCreate(rect.right, rect.bottom, 0, rwRASTERTYPEZBUFFER)
            if None != zRaster:
                RwCameraSetZRaster(rwCamera, zRaster)

            rasterExt = RASTEREXTFROMRASTER(raster)
            if None != rasterExt:
                rasterExt.window = window
                rasterExt.context = deviceContext

                rv = True
        # #if defined(RWDEBUG)
        else:
            RwDebugSendMessage( rwDEBUGMESSAGE, "_rwOpenGLCameraAttachWindow", "This function should not be called for the main window!" )
        # #endif

    RWRETURN(rv)


#
# _rwDeviceRegisterPlugin
#
# On entry   :
# On exit    : TRUE on success
RwBool
_rwDeviceRegisterPlugin( void )
    RWFUNCTION( RWSTRING( "_rwDeviceRegisterPlugin" ) )

    #
    # Gives the device a change to register it's plugins.

    # Reserve some memory inside RwRaster structures
    # for storing data that the OpenGL library needs
    # to make a new texture current in the render state
    _rwOpenGLRasterExtOffset =
    RwRasterRegisterPlugin( len(_rwOpenGLRasterExt), rwID_DEVICEMODULE, _rwOpenGLWinRasterContextCtor, _rwOpenGLWinRasterContextDtor, None )

    if 0 > _rwOpenGLRasterExtOffset:
        RWRETURN( False )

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
_rwOpenGLSystem(RwInt32 request, void *pOut, void *pInOut, RwInt32 nIn)
    RWFUNCTION(RWSTRING("_rwOpenGLSystem"))

    match request:

        # Video mode functions

        case rwDEVICESYSTEMUSEMODE:
            if (nIn >= 0) and (nIn < NumVideoModes):
                CurrentVideoMode = nIn

                RWRETURN(True)

            # Mode out of range or mode switch not possible
            RWRETURN(False)

        case rwDEVICESYSTEMGETNUMMODES:
            npOut = pOut

            (*npOut) = NumVideoModes

            RWRETURN(True)

        case rwDEVICESYSTEMGETMODEINFO:
            mode = pOut

            if (nIn >= 0) and (nIn < NumVideoModes):
                mode.width = VideoModes[nIn].vidMode.dmPelsWidth
                mode.height = VideoModes[nIn].vidMode.dmPelsHeight
                mode.depth = VideoModes[nIn].vidMode.dmBitsPerPel
                mode.flags = VideoModes[nIn].fullScreen ?
                rwVIDEOMODEEXCLUSIVE : 0

                RWRETURN(True)

            # It's a bad time
            RWRETURN(False)

        case rwDEVICESYSTEMGETMODE:
            npOut = pOut

            (*npOut) = CurrentVideoMode

            RWRETURN(True)

        case rwDEVICESYSTEMFOCUS:
            RWRETURN(True)

        # Initialising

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
        # tests if it is a candidate at all (like it can be started at
        # all). NOTE this includes setting up a minimal set of standard
        # handlers that can be used for querying the device.

        case rwDEVICESYSTEMOPEN:
            Window = ((pInOut).displayID)


            # get the window rect
            GetWindowRect( Window, cachedWinRect )

            if not OpenGLEnumerateVideoModes():
                RWRETURN(False)

            # assume the first video mode is selected
            CurrentVideoMode = 0

            # Open the OpenGL module
            if not _rwOpenGLOpen():
                RWRETURN(False)

            # #if defined(RWDEBUG)
            if RWSRCGLOBAL(debugFunction):
                buffer = [None] * 256  # was RwChar[256]
                len: "RwInt32" = None
                memstats: "MEMORYSTATUSEX" = None

                # OS info
                len = rwsprintf(buffer, "\nOS Info: ")
                _rwCPUGetOSName(buffer + len)
                RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

                RWSRCGLOBAL(rwDEBUGMESSAGE, "------------------------------------------------------------------------------")

                memstats.dwLength = len(MEMORYSTATUSEX)
                GlobalMemoryStatusEx(memstats)
                len = (memstats.ullTotalPhys / (1024 * 1024))
                len = ((len + 1) & 0xfffffffe); /* Round up to a multiple of 2 */
                rwsprintf(buffer, "   RAM:    %d MB", len)
                RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

                # CPU info
                len = rwsprintf(buffer, "\nCPU Info: ")
                _rwCPUGetCPUName(buffer + len)
                RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

                RWSRCGLOBAL(rwDEBUGMESSAGE, "------------------------------------------------------------------------------")

                rwsprintf(buffer, "   MMX:    %s", (_rwCPUHaveMMX() ? "Available" : "Not available"))
                RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

                rwsprintf(buffer, "   SSE:    %s", (_rwCPUHaveSSE() ? "Available" : "Not available"))
                RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

                rwsprintf(buffer, "   SSE2:   %s", (_rwCPUHaveSSE2() ? "Available" : "Not available"))
                RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

                rwsprintf(buffer, "   3DNow!: %s\n", (_rwCPUHave3DNow() ? "Available" : "Not available"))
                RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)
            # #endif /* defined(RWDEBUG) */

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
            pf: "int" = None

            if VideoModes[CurrentVideoMode].fullScreen:
                # test first, then change, just in case.
                if ChangeDisplaySettings (VideoModes[CurrentVideoMode].vidMode, CDS_TEST) == DISP_CHANGE_SUCCESSFUL:
                    ChangeDisplaySettings(VideoModes [CurrentVideoMode].vidMode, CDS_FULLSCREEN)

                    cachedWinStyle = GetWindowLong( Window, GWL_STYLE )

                    # I'm not sure if this is dangerous or not but it's necessary to get rid of the window frame
                    SetWindowLong(Window, GWL_STYLE, WS_POPUP | WS_MAXIMIZE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN)

                    SetWindowPos(Window, HWND_TOPMOST, 0, 0, VideoModes[CurrentVideoMode]. vidMode.dmPelsWidth, VideoModes[CurrentVideoMode]. vidMode.dmPelsHeight, 0)
                else:
                    # Something went wrong, the test failed!
                    RWRETURN(False)

            # select the specified colour depth
            _rwOpenGLPixelFormatDesc.cColorBits = VideoModes[CurrentVideoMode].vidMode.dmBitsPerPel

            DeviceContext = GetDC(Window)

            pf = ChoosePixelFormat(DeviceContext, _rwOpenGLPixelFormatDesc)
            if pf == 0:
                ReleaseDC(Window, DeviceContext)
                RWRETURN(False)

            if SetPixelFormat(DeviceContext, pf, _rwOpenGLPixelFormatDesc) == False:
                ReleaseDC(Window, DeviceContext)
                RWRETURN(False)

            # Ah, but what did OpenGL actually give us?
            DescribePixelFormat(DeviceContext, pf, len(PIXELFORMATDESCRIPTOR), _rwOpenGLPixelFormatDesc)

            RenderContext = wglCreateContext(DeviceContext)

            # Set up the display
            wglMakeCurrent(DeviceContext, RenderContext)

            # #if defined( RWDEBUG )
            if None != RWSRCGLOBAL( debugFunction ):
                buffer = [None] * 256  # was RwChar[256]

                genericFormat = _rwOpenGLPixelFormatDesc.dwFlags & PFD_GENERIC_FORMAT

                genericAccelerated = _rwOpenGLPixelFormatDesc.dwFlags & PFD_GENERIC_ACCELERATED


                RWSRCGLOBAL( rwDEBUGMESSAGE, "OpenGL driver information" )
                RWSRCGLOBAL( rwDEBUGMESSAGE, "-------------------------" )

                if (PFD_GENERIC_FORMAT == genericFormat) and (0 == genericAccelerated):
                    rwsprintf( buffer, "GL_VENDOR:\t\t\t\t%s (Software)", glGetString( GL_VENDOR ) )
                    RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )
                elif (PFD_GENERIC_FORMAT == genericFormat) and (PFD_GENERIC_ACCELERATED == genericAccelerated):
                    rwsprintf( buffer, "GL_VENDOR:\t\t\t\t%s (Hardware MCD)", glGetString( GL_VENDOR ) )
                    RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )
                    OutputDebugString( "Hardware MCD" )
                elif (0 == genericFormat) and (0 == genericAccelerated):
                    rwsprintf( buffer, "GL_VENDOR:\t\t\t\t%s (Hardware ICD)", glGetString( GL_VENDOR ) )
                    RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "GL_RENDERER:\t\t\t%s", glGetString( GL_RENDERER ) )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "GL_VERSION:\t\t\t\t%s", glGetString( GL_VERSION ) )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "GL_EXTENSIONS:" )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )
                _rwOpenGLEnumExtensions( _rwOpenGLDebugOutputExtensionsCB, None, None )

                RWSRCGLOBAL( rwDEBUGMESSAGE, "\n" )

                RWSRCGLOBAL( rwDEBUGMESSAGE, "Pixel format information" )
                RWSRCGLOBAL( rwDEBUGMESSAGE, "------------------------" )

                # pixel format index
                rwsprintf( buffer, "Index: %d", pf )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                # flags
                rwsprintf( buffer, "Flags:" )
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_DRAW_TO_WINDOW:
                    rwstrcat(buffer," PFD_DRAW_TO_WINDOW")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_DRAW_TO_BITMAP:
                    rwstrcat(buffer," PFD_DRAW_TO_BITMAP")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_SWAP_COPY:
                    rwstrcat(buffer," PFD_SWAP_COPY")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_SWAP_EXCHANGE:
                    rwstrcat(buffer," PFD_SWAP_EXCHANGE")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_SUPPORT_OPENGL:
                    rwstrcat(buffer," PFD_SUPPORT_OPENGL")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_SUPPORT_GDI:
                    rwstrcat(buffer," PFD_SUPPORT_GDI")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_DOUBLEBUFFER:
                    rwstrcat(buffer," PFD_DOUBLEBUFFER")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_STEREO:
                    rwstrcat(buffer," PFD_STEREO")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_GENERIC_FORMAT:
                    rwstrcat(buffer," PFD_GENERIC_FORMAT")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_NEED_PALETTE:
                    rwstrcat(buffer," PFD_NEED_PALETTE")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_NEED_SYSTEM_PALETTE:
                    rwstrcat(buffer," PFD_NEED_SYSTEM_PALETTE")
                if _rwOpenGLPixelFormatDesc.dwFlags & PFD_GENERIC_ACCELERATED:
                    rwstrcat(buffer," PFD_GENERIC_ACCELERATED")
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                # color buffer
                rwsprintf( buffer, "Color depth\t\t\t\t\t\t%d bits", _rwOpenGLPixelFormatDesc.cColorBits )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\t\t\t\t\t\t\t\tBit size\tShift offset" )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\tRed component\t:\t\t\t%d\t\t\t%d", _rwOpenGLPixelFormatDesc.cRedBits, _rwOpenGLPixelFormatDesc.cRedShift )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\tGreen component\t:\t\t\t%d\t\t\t%d", _rwOpenGLPixelFormatDesc.cGreenBits, _rwOpenGLPixelFormatDesc.cGreenShift )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\tBlue component\t:\t\t\t%d\t\t\t%d", _rwOpenGLPixelFormatDesc.cBlueBits, _rwOpenGLPixelFormatDesc.cBlueShift )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\tAlpha component\t:\t\t\t%d\t\t\t%d", _rwOpenGLPixelFormatDesc.cAlphaBits, _rwOpenGLPixelFormatDesc.cAlphaShift )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                # accumulation buffer
                rwsprintf( buffer, "Accumulation buffer depth\t\t%d bits", _rwOpenGLPixelFormatDesc.cAccumBits )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\t\t\t\t\t\t\t\tBit size" )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\tRed component\t:\t\t\t%d", _rwOpenGLPixelFormatDesc.cAccumRedBits )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\tGreen component\t:\t\t\t%d", _rwOpenGLPixelFormatDesc.cAccumGreenBits )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\tBlue component\t:\t\t\t%d", _rwOpenGLPixelFormatDesc.cAccumBlueBits )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                rwsprintf( buffer, "\tAlpha component\t:\t\t\t%d", _rwOpenGLPixelFormatDesc.cAccumAlphaBits )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                # z-buffer
                rwsprintf( buffer, "Z-buffer depth\t\t\t\t\t%d bits", _rwOpenGLPixelFormatDesc.cDepthBits )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                # stencil buffer
                rwsprintf( buffer, "Stencil buffer depth\t\t\t%d bits", _rwOpenGLPixelFormatDesc.cStencilBits )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                # auxiliary buffers
                rwsprintf( buffer, "Number of auxiliary buffers\t\t%d", _rwOpenGLPixelFormatDesc.cAuxBuffers )
                RWSRCGLOBAL( rwDEBUGMESSAGE, buffer )

                RWSRCGLOBAL( rwDEBUGMESSAGE, "\n" )
            # #endif /* defined( RWDEBUG ) */

            # load OpenGL extensions
            if False == OpenGLLoadExtensions():
                RWRETURN( False )

            # open the raster module
            if False == _rwOpenGLRasterOpen():
                RWRETURN( False )

            # open the vertex array module
            if False == _rwOpenGLVAOpen():
                RWRETURN( False )

            # Set up the rendering state
            _rwOpenGLRenderStateOpen()

            # we've started
            engineStarted = True

            # All done
            RWRETURN(True)

        # Puts back the hardware into the state it was in immediately
        # after being opened


        case rwDEVICESYSTEMSTOP:
            RWASSERT( False != engineStarted )

            # close the renderstate module
            _rwOpenGLRenderStateClose()

            # close the vertex array module
            _rwOpenGLVAClose()

            # close the raster module
            _rwOpenGLRasterClose()

            # #if !defined( NOASM )

            # Restore the saved floating point control register
            _rwProcessorRelease()

            # Disable SSE flush-to-zero
            # #if !defined( NOSSEASM )
            # #if (!defined(__GNUC__))
            if True == SSEsupported:
                temp: "RwUInt32" = None


                __asm
                    temp: "stmxcsr" = None
                    mov eax, temp
                    and eax, not 0x8000
                    mov temp, eax
                    temp: "ldmxcsr" = None
            # #endif /* (!defined(__GNUC__)) */
            # #endif /*!defined( NOSSEASM )*/

            # #endif /* !defined( NOASM ) */

            _rwOpenGLVertexHeapDestroy()

            # destroy the extensions string
            _rwOpenGLDestroyExtensionsString()

            # De-reference the current rendering context
            wglMakeCurrent(None, None)

            # Delete the rendering context associated with this engine instance
            wglDeleteContext(RenderContext)

            # Release the device context used with this rendering context
            ReleaseDC(Window, DeviceContext)

            if VideoModes[CurrentVideoMode].fullScreen:
                # Change back to the default display settings as stored in the system registry
                ChangeDisplaySettings(None, 0)

            engineStarted = False

            # All done
            RWRETURN(True)

        case rwDEVICESYSTEMFINALIZESTART:
            SSEsupported = _rwCPUHaveSSE()

            # #if !defined( NOASM )

            # save a copy of the FP control register and force to single precision
            _rwProcessorInitialize()

            # #if !defined( NOSSEASM )
            # #if (!defined(__GNUC__))
            # enable SSE flush-to-zero
            if True == SSEsupported:
                temp: "RwUInt32" = None


                __asm
                    temp: "stmxcsr" = None
                    mov eax, temp
                    or eax, 0x8000
                    mov temp, eax
                    temp: "ldmxcsr" = None
            # #endif /* (!defined(__GNUC__)) */
            # #endif /* !defined( NOSSEASM ) */

            # set the matrix multiplication routine to the new assembler code
            # this method allows future overloading
            _rwMatrixSetMultFn( _rwIntelx86AsmMatrixMultiply )

            # set the matrix-vector products to the new assembler code
            _rwVectorSetMultFn(_rwIntelx86AsmV3dTransformPoint, _rwIntelx86AsmV3dTransformPoints, _rwIntelx86AsmV3dTransformVector, _rwIntelx86AsmV3dTransformVectors)

            # #endif /* !defined( NOASM ) */
        break


        case rwDEVICESYSTEMGETMAXTEXTURESIZE:
            *pOut = _rwOpenGLGetMaxSupportedTextureSize()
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
_rwOpenGLRasterShowRaster(void *raster, void *dev __RWUNUSED__, RwInt32 in __RWUNUSED__)
    topRaster: "RwRaster" = None
    topRasterExt: "_rwOpenGLRasterExt" = None

    success: "RwBool" = None

    RWFUNCTION(RWSTRING("_rwOpenGLRasterShowRaster"))

    #
    # Got to get the top level raster as this is the only one with a
    # texture surface
    topRaster = RwRasterGetParent(raster)

    topRasterExt = RASTEREXTFROMRASTER(topRaster)

    #
    # Check if the current camera has its own device context
    if topRasterExt.context:
        success = SwapBuffers(topRasterExt.context)
    else:
        success = SwapBuffers(DeviceContext)

    # if using the NVIDIA vertex array range extension, check whether
    # a resize is required, and perform it when necessary
    if False != _rwOpenGLVertexHeapAvailable():
        _rwOpenGLVertexHeapTestAndPerformResize()

    RWRETURN( success )

#
# _rwOpenGLMakeCurrent
#
# On entry   : void
# On exit    : TRUE on success

RwBool
_rwOpenGLMakeCurrent()
    currDC = wglGetCurrentDC()
    currRC = wglGetCurrentContext()
    topRasterExt: "_rwOpenGLRasterExt" = None

    RWFUNCTION(RWSTRING("_rwOpenGLMakeCurrent"))

    if dgGGlobals.curCamera:
        raster: "RwRaster" = None
        topRaster: "RwRaster" = None

        raster = RwCameraGetRaster(dgGGlobals.curCamera)

        #
        # Got to get the top level raster as this is the only one with a
        # texture surface
        topRaster = RwRasterGetParent(raster)

        topRasterExt = RASTEREXTFROMRASTER(topRaster)
    else:
        topRasterExt = None

    #
    # Check if the current camera has its own device context
    if topRasterExt and topRasterExt.context:
        if (topRasterExt.context == currDC) and (RenderContext == currRC):
            RWRETURN(True)

        RWRETURN(wglMakeCurrent(topRasterExt.context, RenderContext))
    else:
        if (DeviceContext == currDC) and (RenderContext == currRC):
            RWRETURN(True)

        RWRETURN(wglMakeCurrent(DeviceContext, RenderContext))

#
# _rwOpenGLGetEngineWindowHeight
#
# On entry   : void
# On exit    : TRUE on success

RwInt32
_rwOpenGLGetEngineWindowHeight()
    rect: "RECT" = None
    rasterExt: "_rwOpenGLRasterExt" = None

    RWFUNCTION(RWSTRING("_rwOpenGLGetEngineWindowHeight"))

    if dgGGlobals.curCamera:
        parent: "RwRaster" = None


        parent = RwRasterGetParent( RwCameraGetRaster(dgGGlobals.curCamera) )

        rasterExt = RASTEREXTFROMRASTER(parent)
    else:
        rasterExt = None

    #
    # Check if the current camera has its own window
    if rasterExt and rasterExt.context:
        GetClientRect(rasterExt.window, rect)
    else:
        GetClientRect(Window, rect)

    RWRETURN(rect.bottom)


# -------------------------------------------------------------------------
# Function: _rwOpenGLGetEngineColorDepth
#
# Purpose : Get the engine's current color depth.
#
# On entry: Nothing.
#
# On exit : RwInt32 containing the number of bits colour depth.
# -------------------------------------------------------------------------
RwInt32
_rwOpenGLGetEngineColorDepth( void )
    RWFUNCTION( RWSTRING( "_rwOpenGLGetEngineColorDepth" ) )

    RWRETURN( (_rwOpenGLPixelFormatDesc.cColorBits) )


#
# _rwOpenGLGetEngineZBufferDepth
#
# On entry   : void
# On exit    : TRUE on success

RwInt32
_rwOpenGLGetEngineZBufferDepth()
    RWFUNCTION(RWSTRING("_rwOpenGLGetEngineZBufferDepth"))

    RWRETURN((_rwOpenGLPixelFormatDesc.cDepthBits))

#
# _rwOpenGLSelectStencilBufferDepth
#
# On entry   : void
# On exit    : TRUE on success

RwBool
_rwOpenGLSelectStencilBufferDepth(RwUInt8 depth)
    RWFUNCTION(RWSTRING("_rwOpenGLSelectStencilBufferDepth"))

    if RWSRCGLOBAL(engineStatus) != rwENGINESTATUSSTARTED:
        _rwOpenGLPixelFormatDesc.cStencilBits = depth
        RWRETURN(True)
    RWRETURN(False)

#
# _rwOpenGLGetStencilBufferDepth
#
# On entry   : void
# On exit    : TRUE on success

RwBool
_rwOpenGLGetStencilBufferDepth(RwUInt8 *depth)
    RWFUNCTION(RWSTRING("_rwOpenGLGetStencilBufferDepth"))
    RWASSERT(depth)

    if RWSRCGLOBAL(engineStatus) == rwENGINESTATUSSTARTED:
        *depth = _rwOpenGLPixelFormatDesc.cStencilBits
        RWRETURN(True)
    RWRETURN(False)


# #ifdef RWDEBUG

# Do a check that our render state has not thrown up any errors
void
_rwOpenGLErrorCheck( const RwChar filename[], const RwUInt32 lineNumber )
    errorFlag = glGetError()

    RWFUNCTION(RWSTRING("_rwOpenGLErrorCheck"))

    if errorFlag != GL_NO_ERROR:
        buffer = [None] * 256  # was RwChar[256]


        def IssueDebugString(errorFlag):
            case GL_INVALID_ENUM: IssueDebugString("invalid enumerant")
            break
            case GL_INVALID_VALUE: IssueDebugString("invalid value")
            break
            case GL_INVALID_OPERATION: IssueDebugString("invalid operation")
            break
            case GL_STACK_OVERFLOW: IssueDebugString("stack overflow")
            break
            case GL_STACK_UNDERFLOW: IssueDebugString("stack underflow")
            break
            case GL_OUT_OF_MEMORY: IssueDebugString("out of memory")
            break
            default: IssueDebugString("unknown error")
            break
        IssueDebugString( buffer )

    RWRETURNVOID()

# #endif

#
# _rwIntelSSEsupported
#
# return TRUE if the CPU supports SSE instructions
RwBool
_rwIntelSSEsupported( void )
    RWFUNCTION( RWSTRING( "_rwIntelSSEsupported" ) )

    RWRETURN( SSEsupported )


#
# \ingroup rwenginevideomodeopengl
# \ref RwOpenGLChangeVideoMode is used to force an immediate change of video
# mode.
#
# This function should be called before any graphics are rendered or
# immediately after \ref RwRasterShowRaster or \ref RwCameraShowRaster and
# before the next frame is submitted.
#
# Supported mode changes are
# \li fullscreen to fullscreen
# \li fullscreen to windowed
# \li windowed to fullscreen
#
# Changes to display resolution or color depth while remaining in windowed
# mode should be performed through the desktop interface.
#
# \note This function can not be called before \ref RwEngineStart.
#
# \note This function is supported under Win32 OpenGL only.
#
# \param modeIndex An \ref RwInt32 value equal to the video mode's index,
# as provided by RenderWare Graphic's video mode enumeration
# functions.
#
# \return Returns TRUE if successful, FALSE otherwise.
#
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetVideoModeInfo
RwBool
def RwOpenGLChangeVideoMode(modeIndex):
    RWAPIFUNCTION( RWSTRING( "RwOpenGLChangeVideoMode" ) )

    # RwEngineStart must have been called already
    RWASSERT( False != engineStarted )
    if False == engineStarted:
        RWRETURN( False )

    # has the video mode array been set up yet?
    if None == VideoModes:
        RWRETURN( False )

    # is it a valid mode index?
    if (modeIndex < 0) or (modeIndex >= NumVideoModes):
        RWRETURN( False )

    # already in this mode?
    if modeIndex == CurrentVideoMode:
        RWRETURN( True )

    if False != VideoModes[CurrentVideoMode].fullScreen:
        if False != VideoModes[modeIndex].fullScreen:
            # Fullscreen to fullscreen

            # test first, then change, just in case.
            if DISP_CHANGE_SUCCESSFUL == ChangeDisplaySettings( VideoModes[modeIndex].vidMode, CDS_TEST ):
                CurrentVideoMode = modeIndex

                ChangeDisplaySettings( VideoModes[CurrentVideoMode].vidMode, CDS_FULLSCREEN)

                SetWindowPos( Window, None, 0, 0, VideoModes[CurrentVideoMode].vidMode.dmPelsWidth, VideoModes[CurrentVideoMode].vidMode.dmPelsHeight, SWP_NOMOVE | SWP_NOOWNERZORDER | SWP_NOZORDER | SWP_SHOWWINDOW )

                wglMakeCurrent(DeviceContext, RenderContext)
                GL_ERROR_CHECK()

                RWRETURN( True )
        else:
            # Fullscreen to windowed

            # this is the only windowed mode - period
            RWASSERT( 0 == modeIndex )

            # test first, then change, just in case.
            if DISP_CHANGE_SUCCESSFUL == ChangeDisplaySettings( None, CDS_TEST ):
                CurrentVideoMode = modeIndex

                ChangeDisplaySettings( None, CDS_FULLSCREEN )

                SetWindowLong( Window, GWL_STYLE, cachedWinStyle | WS_OVERLAPPEDWINDOW )

                SetWindowPos( Window, None, cachedWinRect.left, cachedWinRect.top, cachedWinRect.right - cachedWinRect.left, cachedWinRect.bottom - cachedWinRect.top, SWP_FRAMECHANGED | SWP_NOOWNERZORDER | SWP_NOZORDER | SWP_SHOWWINDOW )

                wglMakeCurrent(DeviceContext, RenderContext)
                GL_ERROR_CHECK()

                RWRETURN( True )
    else:
        if False == VideoModes[modeIndex].fullScreen:
            # Windowed to windowed - use Explorer
            RWRETURN( False )
        else:
            # Windowed to Fullscreen

            # test first, then change, just in case.
            if DISP_CHANGE_SUCCESSFUL == ChangeDisplaySettings( VideoModes[modeIndex].vidMode, CDS_TEST ):
                # get the window rect
                GetWindowRect( Window, cachedWinRect )

                CurrentVideoMode = modeIndex

                ChangeDisplaySettings( VideoModes[CurrentVideoMode].vidMode, CDS_FULLSCREEN)

                SetWindowLong( Window, GWL_STYLE, WS_POPUP | WS_MAXIMIZE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN )

                SetWindowPos( Window, HWND_TOPMOST, 0, 0, VideoModes[CurrentVideoMode].vidMode.dmPelsWidth, VideoModes[CurrentVideoMode].vidMode.dmPelsHeight, SWP_FRAMECHANGED | SWP_SHOWWINDOW )

                wglMakeCurrent(DeviceContext, RenderContext)
                GL_ERROR_CHECK()

                RWRETURN( True )

    RWRETURN( False )
