# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/drvmodel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/opengl/drvmodel.h` (680 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : drvmodel.h (OpenGL)                                           *
# *
# Purpose : Driver model description (device specific vertices/polys)     *
# *

# RWPUBLIC
# #ifndef OPENGL_DRVMODEL_H  (preprocessor? i barely know her)
OPENGL_DRVMODEL_H = True

# #if (defined(__ICL))
# Avoid voluminous
# 'warning #344: typedef name has already been declared (with same type)'
# warnings from MS include files
# #pragma warning( disable : 344 )
# #endif /* (defined(__ICL)) */

# RWPUBLICEND

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)

# RWPUBLIC
#
# Defines

# Set true depth information (for fogging, eg)
RwIm2DVertexSetCameraX = lambda vert, camx: /* Nothing */
RwIm2DVertexSetCameraY = lambda vert, camy: /* Nothing */
RwIm2DVertexSetCameraZ = lambda vert, camz: /* Nothing */
RwIm2DVertexSetRecipCameraZ = lambda vert, recipz: ((vert).recpz = (recipz))

RwIm2DVertexGetCameraX = lambda vert: (cause an error)
RwIm2DVertexGetCameraY = lambda vert: (cause an error)
RwIm2DVertexGetCameraZ = lambda vert: (cause an error)
RwIm2DVertexGetRecipCameraZ = lambda vert: ((vert).recpz)

# Set screen space coordinates in a device vertex
RwIm2DVertexSetScreenX = lambda vert, scrnx: ((vert).x = (scrnx))
RwIm2DVertexSetScreenY = lambda vert, scrny: ((vert).y = (scrny))
RwIm2DVertexSetScreenZ = lambda vert, scrnz: ((vert).z = (scrnz))
RwIm2DVertexGetScreenX = lambda vert: ((vert).x)
RwIm2DVertexGetScreenY = lambda vert: ((vert).y)
RwIm2DVertexGetScreenZ = lambda vert: ((vert).z)

# Set texture coordinates in a device vertex
RwIm2DVertexSetU = lambda vert, u, recipz: None
MACRO_START \
{ ((vert).oow = (recipz)); \
((vert).row = (0)); \
((vert).sow = ((u) * (recipz))); \
\
MACRO_STOP
RwIm2DVertexSetV = lambda vert, v, recipz: ((vert).tow = ((v) * (recipz)))
RwIm2DVertexGetU = lambda vert: ((vert).sow / ((vert).oow))
RwIm2DVertexGetV = lambda vert: ((vert).tow / ((vert).oow))

# Modify the luminance stuff
RwIm2DVertexSetRealRGBA = lambda vert, red, green, blue, alpha: None
MACRO_START \
{ \
((vert).r = (RwFastRealToUInt32(red))); \
((vert).g = (RwFastRealToUInt32(green))); \
((vert).b = (RwFastRealToUInt32(blue))); \
((vert).a = (RwFastRealToUInt32(alpha))); \
\
MACRO_STOP

RwIm2DVertexSetIntRGBA = lambda vert, red, green, blue, alpha: None
MACRO_START \
{ \
((vert).r = ((red) )); \
((vert).g = ((green))); \
((vert).b = ((blue) )); \
((vert).a = ((alpha))); \
\
MACRO_STOP

RwIm2DVertexGetRed = lambda vert: ((vert).r)
RwIm2DVertexGetGreen = lambda vert: ((vert).g)
RwIm2DVertexGetBlue = lambda vert: ((vert).b)
RwIm2DVertexGetAlpha = lambda vert: ((vert).a)

RwIm2DVertexCopyRGBA = lambda dst, src: None
MACRO_START \
{ \
((dst).r = (src).r); \
((dst).g = (src).g); \
((dst).b = (src).b); \
((dst).a = (src).a); \
\
MACRO_STOP

# Clipper stuff
RwIm2DVertexClipRGBA = lambda out, interp, near, far: None
MACRO_START \
{ \
(out).r = RwFastRealToUInt32( \ RWSHADCLIP((interp), (near).r, (far).r)); \
(out).g = RwFastRealToUInt32( \ RWSHADCLIP((interp), (near).g, (far).g)); \
(out).b = RwFastRealToUInt32( \ RWSHADCLIP((interp), (near).b, (far).b)); \
(out).a = RwFastRealToUInt32( \ RWSHADCLIP((interp), (near).a, (far).a)); \
\
MACRO_STOP

#
# Global Types

# We use RwOpenGLVertex to drive the hardware
# The polygon index structure is 32 bit - see above

RwOpenGLVertex = struct RwOpenGLVertex
#
# \ingroup rwim3dopengl
# \struct RwOpenGLVertex
#
# Structure describing a vertex in OpenGL
@dataclass  # was a struct
class RwOpenGLVertex:
    self.x: "float" = None
    /**< X positional component */

    self.y: "float" = None
    /**< Y positional component */

    self.z: "float" = None
    /**< Z positional component */

    self.r: "char" = None
    /**< 8-bit red color component */

    self.g: "char" = None
    /**< 8-bit green color component */

    self.b: "char" = None
    /**< 8-bit blue color component */

    self.a: "char" = None
    /**< 8-bit alpha component */

    self.sow: "float" = None
    /**< Perspective-correct U texture coordinate */

    self.tow: "float" = None
    /**< Perspective-correct V texture coordinate */

    self.row: "float" = None
    /**< Internal use only */

    self.oow: "float" = None
    /**< Texture perspective correction */

    self.recpz: "float" = None
    /**< Reciprocal Z component */

# Define types used

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertex
# Typedef for a RenderWare Graphics Immediate Mode 2D Vertex

RwIm2DVertex = RwOpenGLVertex

#
# \ingroup rwcoregeneric
# \ref RxVertexIndex
# Typedef for a RenderWare Graphics PowerPipe
# Immediate Mode Vertex
RxVertexIndex = RwUInt32

#
# \ingroup rwcoregeneric
# \ref RwImVertexIndex
# Typedef for a RenderWare Graphics Immediate Mode Vertex

RwImVertexIndex = RxVertexIndex


# OpenGL extension data and types - as defined in glext.h

# #ifdef WIN32
# #ifndef APIENTRY
WIN32_LEAN_AND_MEAN = 1
import windows  # surely this is on PyPI
import gl.gl  # surely this is on PyPI
# #endif
# #else
APIENTRY = True
from gl.gl import *  # noqa: F403 (it is fine)
from gl.glext import *  # noqa: F403 (it is fine)
# #endif

# #if !defined(GL_EXT_packed_pixels)
GL_UNSIGNED_BYTE_3_3_2_EXT = 0x8032
GL_UNSIGNED_SHORT_4_4_4_4_EXT = 0x8033
GL_UNSIGNED_SHORT_5_5_5_1_EXT = 0x8034
GL_UNSIGNED_INT_8_8_8_8_EXT = 0x8035
GL_UNSIGNED_INT_10_10_10_2_EXT = 0x8036
# #endif /* !defined(GL_EXT_packed_pixels) */

# #if !defined(GL_EXT_compiled_vertex_array)
# typedef void (APIENTRY * PFNGLLOCKARRAYSEXTPROC) (int first, int count)
# typedef void (APIENTRY * PFNGLUNLOCKARRAYSEXTPROC) (void)
# #endif /* !defined(GL_EXT_compiled_vertex_array) */

# #if !defined(GL_NV_vertex_array_range)
GL_VERTEX_ARRAY_RANGE_NV = 0x851D
GL_VERTEX_ARRAY_RANGE_LENGTH_NV = 0x851E
GL_VERTEX_ARRAY_RANGE_VALID_NV = 0x851F
GL_MAX_VERTEX_ARRAY_RANGE_ELEMENT_NV = 0x8520
GL_VERTEX_ARRAY_RANGE_POINTER_NV = 0x8521

# typedef void (APIENTRY * PFNGLFLUSHVERTEXARRAYRANGENVPROC) (void)
# typedef void (APIENTRY * PFNGLVERTEXARRAYRANGENVPROC) (int size, const void *pointer)
# typedef void* (APIENTRY * PFNWGLALLOCATEMEMORYNVPROC) (int size, float readfreq, float writefreq, float priority)
# typedef void (APIENTRY * PFNWGLFREEMEMORYNVPROC) (void *pointer)
# #endif /* !defined(GL_NV_vertex_array_range) */

# #if !defined(GL_NV_vertex_array_range2)
GL_VERTEX_ARRAY_RANGE_WITHOUT_FLUSH_NV = 0x8533
# #endif /* !defined(GL_NV_vertex_array_range2) */

# #if !defined(GL_NV_fence)
GL_ALL_COMPLETED_NV = 0x84F2

# typedef void (APIENTRY * PFNGLDELETEFENCESNVPROC) (int n, const void *fences)
# typedef void (APIENTRY * PFNGLGENFENCESNVPROC) (int n, int *fences)
# typedef void (APIENTRY * PFNGLSETFENCENVPROC) (int fence, int condition)
# typedef void (APIENTRY * PFNGLFINISHFENCENVPROC) (int fence)
# typedef int (APIENTRY * PFNGLISFENCENVPROC) (int fence)
# typedef int (APIENTRY * PFNGLTESTFENCENVPROC) (int fence)
# #endif /* !defined(GL_NV_fence) */

# #if !defined(GL_EXT_paletted_texture)
GL_COLOR_INDEX1_EXT = 0x80E2
GL_COLOR_INDEX2_EXT = 0x80E3
GL_COLOR_INDEX4_EXT = 0x80E4
GL_COLOR_INDEX8_EXT = 0x80E5
GL_COLOR_INDEX12_EXT = 0x80E6
GL_COLOR_INDEX16_EXT = 0x80E7

# typedef void
(APIENTRY * PFNGLCOLORTABLEEXTPROC) (unsigned int target, unsigned int internalformat, int width, unsigned int format, unsigned int type, const void *table)
# typedef void
(APIENTRY * PFNGLGETCOLORTABLEEXTPROC) (unsigned int target, unsigned int format, unsigned int type, void *data)
# #endif /* !defined(GL_EXT_paletted_texture) */

# #if !defined(GL_ARB_multitexture)
GL_TEXTURE0_ARB = 0x84C0
GL_TEXTURE1_ARB = 0x84C1
GL_TEXTURE2_ARB = 0x84C2
GL_TEXTURE3_ARB = 0x84C3
GL_TEXTURE4_ARB = 0x84C4
GL_TEXTURE5_ARB = 0x84C5
GL_TEXTURE6_ARB = 0x84C6
GL_TEXTURE7_ARB = 0x84C7
GL_TEXTURE8_ARB = 0x84C8
GL_TEXTURE9_ARB = 0x84C9
GL_TEXTURE10_ARB = 0x84CA
GL_TEXTURE11_ARB = 0x84CB
GL_TEXTURE12_ARB = 0x84CC
GL_TEXTURE13_ARB = 0x84CD
GL_TEXTURE14_ARB = 0x84CE
GL_TEXTURE15_ARB = 0x84CF
GL_TEXTURE16_ARB = 0x84D0
GL_TEXTURE17_ARB = 0x84D1
GL_TEXTURE18_ARB = 0x84D2
GL_TEXTURE19_ARB = 0x84D3
GL_TEXTURE20_ARB = 0x84D4
GL_TEXTURE21_ARB = 0x84D5
GL_TEXTURE22_ARB = 0x84D6
GL_TEXTURE23_ARB = 0x84D7
GL_TEXTURE24_ARB = 0x84D8
GL_TEXTURE25_ARB = 0x84D9
GL_TEXTURE26_ARB = 0x84DA
GL_TEXTURE27_ARB = 0x84DB
GL_TEXTURE28_ARB = 0x84DC
GL_TEXTURE29_ARB = 0x84DD
GL_TEXTURE30_ARB = 0x84DE
GL_TEXTURE31_ARB = 0x84DF
GL_ACTIVE_TEXTURE_ARB = 0x84E0
GL_CLIENT_ACTIVE_TEXTURE_ARB = 0x84E1
GL_MAX_TEXTURE_UNITS_ARB = 0x84E2

# typedef void (APIENTRY * PFNGLACTIVETEXTUREARBPROC) (unsigned int texture)
# typedef void (APIENTRY * PFNGLCLIENTACTIVETEXTUREARBPROC) (unsigned int texture)
# typedef void (APIENTRY * PFNGLMULTITEXCOORD2FVARBPROC) (unsigned int target, const float *v)
# #endif /* !defined(GL_ARB_multitexture) */

# #if !defined(GL_ARB_texture_env_combine)
GL_COMBINE_ARB = 0x8570
GL_COMBINE_RGB_ARB = 0x8571
GL_COMBINE_ALPHA_ARB = 0x8572
GL_RGB_SCALE_ARB = 0x8573
GL_ADD_SIGNED_ARB = 0x8574
GL_INTERPOLATE_ARB = 0x8575
GL_CONSTANT_ARB = 0x8576
GL_PRIMARY_COLOR_ARB = 0x8577
GL_PREVIOUS_ARB = 0x8578
GL_SOURCE0_RGB_ARB = 0x8580
GL_SOURCE1_RGB_ARB = 0x8581
GL_SOURCE2_RGB_ARB = 0x8582
GL_SOURCE0_ALPHA_ARB = 0x8588
GL_SOURCE1_ALPHA_ARB = 0x8589
GL_SOURCE2_ALPHA_ARB = 0x858A
GL_OPERAND0_RGB_ARB = 0x8590
GL_OPERAND1_RGB_ARB = 0x8591
GL_OPERAND2_RGB_ARB = 0x8592
GL_OPERAND0_ALPHA_ARB = 0x8598
GL_OPERAND1_ALPHA_ARB = 0x8599
GL_OPERAND2_ALPHA_ARB = 0x859A
GL_SUBTRACT_ARB = 0x84E7
# #endif /* !defined(GL_ARB_texture_env_combine) */

# #if !defined(GL_ARB_texture_cube_map)
GL_NORMAL_MAP_ARB = 0x8511
GL_REFLECTION_MAP_ARB = 0x8512
GL_TEXTURE_CUBE_MAP_ARB = 0x8513
GL_TEXTURE_BINDING_CUBE_MAP_ARB = 0x8514
GL_TEXTURE_CUBE_MAP_POSITIVE_X_ARB = 0x8515
GL_TEXTURE_CUBE_MAP_NEGATIVE_X_ARB = 0x8516
GL_TEXTURE_CUBE_MAP_POSITIVE_Y_ARB = 0x8517
GL_TEXTURE_CUBE_MAP_NEGATIVE_Y_ARB = 0x8518
GL_TEXTURE_CUBE_MAP_POSITIVE_Z_ARB = 0x8519
GL_TEXTURE_CUBE_MAP_NEGATIVE_Z_ARB = 0x851A
GL_PROXY_TEXTURE_CUBE_MAP_ARB = 0x851B
GL_MAX_CUBE_MAP_TEXTURE_SIZE_ARB = 0x851C
# #endif /* !defined(GL_ARB_texture_cube_map) */

# #if !defined(GL_EXT_texture_filter_anisotropic)
GL_TEXTURE_MAX_ANISOTROPY_EXT = 0x84FE
GL_MAX_TEXTURE_MAX_ANISOTROPY_EXT = 0x84FF
# #endif /* !defined(GL_EXT_texture_filter_anisotropic) */

# #if !defined(GL_ATI_vertex_array_object)
GL_STATIC_ATI = 0x8760
GL_DYNAMIC_ATI = 0x8761
GL_PRESERVE_ATI = 0x8762
GL_DISCARD_ATI = 0x8763

GL_OBJECT_BUFFER_SIZE_ATI = 0x8764
GL_OBJECT_BUFFER_USAGE_ATI = 0x8765
GL_ARRAY_OBJECT_BUFFER_ATI = 0x8766
GL_ARRAY_OBJECT_OFFSET_ATI = 0x8767

# typedef unsigned int (APIENTRY * PFNGLNEWOBJECTBUFFERATIPROC)(int size, const void *pointer, unsigned int usage)
# typedef unsigned char (APIENTRY * PFNGLISOBJECTBUFFERATIPROC)(unsigned int buffer)
# typedef void (APIENTRY * PFNGLUPDATEOBJECTBUFFERATIPROC)(unsigned int buffer, unsigned int offset, int size, const void *pointer, unsigned int preserve)
# typedef void (APIENTRY * PFNGLFREEOBJECTBUFFERATIPROC)(unsigned int buffer)
# typedef void (APIENTRY * PFNGLARRAYOBJECTATIPROC)(unsigned int array, int size, unsigned int type, int stride, unsigned int buffer, unsigned int offset)
# #endif /* !defined(GL_ATI_vertex_array_object) */

# #if !defined(GL_ARB_texture_compression)

GL_COMPRESSED_ALPHA_ARB = 0x84E9
GL_COMPRESSED_LUMINANCE_ARB = 0x84EA
GL_COMPRESSED_LUMINANCE_ALPHA_ARB = 0x84EB
GL_COMPRESSED_INTENSITY_ARB = 0x84EC
GL_COMPRESSED_RGB_ARB = 0x84ED
GL_COMPRESSED_RGBA_ARB = 0x84EE
GL_TEXTURE_COMPRESSION_HINT_ARB = 0x84EF
GL_TEXTURE_COMPRESSED_IMAGE_SIZE_ARB = 0x86A0
GL_TEXTURE_COMPRESSED_ARB = 0x86A1
GL_NUM_COMPRESSED_TEXTURE_FORMATS_ARB = 0x86A2
GL_COMPRESSED_TEXTURE_FORMATS_ARB = 0x86A3

# typedef void (APIENTRY * PFNGLCOMPRESSEDTEXIMAGE3DARB)( unsigned int target, int level, unsigned int internalformat, int width, int height, int depth, int border, int imageSize, const void *data )

# typedef void (APIENTRY * PFNGLCOMPRESSEDTEXIMAGE2DARB)( unsigned int target, int level, unsigned int internalformat, int width, int height, int border, int imageSize, const void *data )

# typedef void (APIENTRY * PFNGLCOMPRESSEDTEXIMAGE1DARB)( unsigned int target, int level, unsigned int internalformat, int width, int border, int imageSize, const void *data )

# typedef void (APIENTRY * PFNGLCOMPRESSEDTEXSUBIMAGE3DARB)( unsigned int target, int level, int xoffset, int yoffset, int zoffset, int width, int height, int depth, unsigned int format, int imageSize, const void *data )

# typedef void (APIENTRY * PFNGLCOMPRESSEDTEXSUBIMAGE2DARB)( unsigned int target, int level, int xoffset, int yoffset, int width, int height, unsigned int format, int imageSize, const void *data )

# typedef void (APIENTRY * PFNGLCOMPRESSEDTEXSUBIMAGE1DARB)( unsigned int target, int level, int xoffset, int width, unsigned int format, int imageSize, const void *data )

# typedef void (APIENTRY * PFNGLGETCOMPRESSEDTEXIMAGEARB)( unsigned int target, int lod, void *img )

# #endif /* !defined(GL_ARB_texture_compression) */

# #if !defined(GL_EXT_texture_compression_s3tc)
GL_COMPRESSED_RGB_S3TC_DXT1_EXT = 0x83F0
GL_COMPRESSED_RGBA_S3TC_DXT1_EXT = 0x83F1
GL_COMPRESSED_RGBA_S3TC_DXT3_EXT = 0x83F2
GL_COMPRESSED_RGBA_S3TC_DXT5_EXT = 0x83F3
# #endif /* !defined(GL_EXT_texture_compression_s3tc) */

# #if !defined(GL_ARB_texture_mirrored_repeat)
GL_MIRRORED_REPEAT_ARB = 0x8370
# #endif /* !defined(GL_ARB_texture_mirrored_repeat) */

# #if !defined(GL_SGIS_generate_mipmap)
GL_GENERATE_MIPMAP_SGIS = 0x8191
GL_GENERATE_MIPMAP_HINT_SGIS = 0x8192
# #endif /* !defined(GL_SGIS_generate_mipmap) */

# #if !defined(GL_EXT_texture_edge_clamp)
GL_CLAMP_TO_EDGE_EXT = 0x812F
# #endif /* !defined(GL_EXT_texture_edge_clamp) */

RwOpenGLExtensions = struct RwOpenGLExtensions
#
# \ingroup rwengineopengl
# \struct RwOpenGLExtensions
#
# This type contains the necessary information to query whether
# an OpenGL extension (and the functions they provide) that RenderWare
# Graphics requires is supported by the video card drivers on
# the host computer, and any additional extension-centric data.
#
# Function pointers are NULL if the function is not supported.
# \ref RwBool values are FALSE if the extension is not supported.
# Other values are dependent on the extension that they refer to.
@dataclass  # was a struct
class RwOpenGLExtensions:
    self.LockArrays: "PFNGLLOCKARRAYSEXTPROC" = None
    # < Function pointer to glLockArraysEXT (or glLockArraysSGI).
    # (Extension \e GL_EXT_compiled_vertex_array
    # (or \e GL_SGI_compiled_vertex_array).)

    self.UnlockArrays: "PFNGLUNLOCKARRAYSEXTPROC" = None
    # < Function pointer to glUnlockArraysEXT (or glUnlockArraysSGI).
    # (Extension \e GL_EXT_compiled_vertex_array
    # (or \e GL_SGI_compiled_vertex_array).)

    self.FlushVertexArrayRangeNV: "PFNGLFLUSHVERTEXARRAYRANGENVPROC" = None
    # < Function pointer to glFlushVertexArrayRangeNV.
    # (Extension \e GL_NV_vertex_array_range.)

    self.VertexArrayRangeNV: "PFNGLVERTEXARRAYRANGENVPROC" = None
    # < Function pointer to glVertexArrayRangeNV.
    # (Extension \e GL_NV_vertex_array_range.)

    self.AllocateMemoryNV: "PFNWGLALLOCATEMEMORYNVPROC" = None
    # < Function pointer to wglAllocateMemoryNV.
    # (Extension \e GL_NV_vertex_array_range.)

    self.FreeMemoryNV: "PFNWGLFREEMEMORYNVPROC" = None
    # < Function pointer to wglFreeMemoryNV.
    # (Extension \e GL_NV_vertex_array_range.)

    self.GenFencesNV: "PFNGLGENFENCESNVPROC" = None
    # < Function pointer to glGenFencesNV.
    # (Extension \e GL_NV_fence.)

    self.DeleteFencesNV: "PFNGLDELETEFENCESNVPROC" = None
    # < Function pointer to glDeleteFencesNV.
    # (Extension \e GL_NV_fence.)

    self.SetFenceNV: "PFNGLSETFENCENVPROC" = None
    # < Function pointer to glSetFenceNV.
    # (Extension \e GL_NV_fence.)

    self.FinishFenceNV: "PFNGLFINISHFENCENVPROC" = None
    # < Function pointer to glFinishFenceNV.
    # (Extension \e GL_NV_fence.)

    self.IsFenceNV: "PFNGLISFENCENVPROC" = None
    # < Function pointer to glIsFenceNV.
    # (Extension \e GL_NV_fence.)

    self.TestFenceNV: "PFNGLTESTFENCENVPROC" = None
    # < Function pointer to glTestFenceNV.
    # (Extension \e GL_NV_fence.)

    self.MaxTextureUnits: "RwUInt32" = None
    # < \ref RwUInt32 containing the value of \c GL_MAX_TEXTURE_UNITS_ARB.
    # (Extension \e GL_ARB_multitexture.)

    self.ActiveTextureARB: "PFNGLACTIVETEXTUREARBPROC" = None
    # < Function pointer to glActiveTextureARB.
    # (Extension \e GL_ARB_multitexture.)

    self.ClientActiveTextureARB: "PFNGLCLIENTACTIVETEXTUREARBPROC" = None
    # < Function pointer to glClientActiveTextureARB.
    # (Extension \e GL_ARB_multitexture.)

    self.MultiTexCoord2fvARB: "PFNGLMULTITEXCOORD2FVARBPROC" = None
    # < Function pointer to glMultiTexCoord2fvARB.
    # (Extension \e GL_ARB_multitexture.)

    self.TextureEnvCombineARB: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_ARB_texture_env_combine
    # extension is supported, FALSE if not.

    self.TextureEnvAddARB: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_ARB_texture_env_add
    # extension is supported, FALSE if not.

    self.TextureCubeMapARB: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_ARB_texture_cube_map
    # extension is supported, FALSE if not.

    self.MaxCubeMapSize: "RwUInt32" = None
    # < \ref RwUInt32 containing the maximum cube map size allowed.
    # The width and height of the cube map must be the same.

    self.VertexArrayRange2NV: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_NV_vertex_array_range2
    # extension is supported, FALSE if not.

    self.MaxTextureAnisotropy: "RwInt8" = None
    # < \ref RwInt8 containing the maximum texture anisotropy, or 0
    # if the \e GL_EXT_texture_filter_anisotropic is not supported.

    self.NewObjectBufferATI: "PFNGLNEWOBJECTBUFFERATIPROC" = None
    # < Function pointer to glNewObjectBufferATI.
    # (Extension \e GL_ATI_vertex_array_object.)

    self.IsObjectBufferATI: "PFNGLISOBJECTBUFFERATIPROC" = None
    # < Function pointer to glIsObjectBufferATI.
    # (Extension \e GL_ATI_vertex_array_object.)

    self.UpdateObjectBufferATI: "PFNGLUPDATEOBJECTBUFFERATIPROC" = None
    # < Function pointer to glUpdateObjectBufferATI.
    # (Extension \e GL_ATI_vertex_array_object.)


    self.FreeObjectBufferATI: "PFNGLFREEOBJECTBUFFERATIPROC" = None
    # < Function pointer to glFreeObjectBufferATI.
    # (Extension \e GL_ATI_vertex_array_object.)

    self.ArrayObjectATI: "PFNGLARRAYOBJECTATIPROC" = None
    # < Function pointer to glArrayObjectATI.
    # (Extension \e GL_ATI_vertex_array_object.)

    self.CompressedTexImage3DARB: "PFNGLCOMPRESSEDTEXIMAGE3DARB" = None
    # < Function pointer to glCompressedTexImage3DARB.
    # (Extension \e GL_ARB_texture_compression.)

    self.CompressedTexImage2DARB: "PFNGLCOMPRESSEDTEXIMAGE2DARB" = None
    # < Function pointer to glCompressedTexImage2DARB.
    # (Extension \e GL_ARB_texture_compression.)

    self.CompressedTexImage1DARB: "PFNGLCOMPRESSEDTEXIMAGE1DARB" = None
    # < Function pointer to glCompressedTexImage1DARB.
    # (Extension \e GL_ARB_texture_compression.)

    self.CompressedTexSubImage3DARB: "PFNGLCOMPRESSEDTEXSUBIMAGE3DARB" = None
    # < Function pointer to glCompressedTexSubImage3DARB.
    # (Extension \e GL_ARB_texture_compression.)

    self.CompressedTexSubImage2DARB: "PFNGLCOMPRESSEDTEXSUBIMAGE2DARB" = None
    # < Function pointer to glCompressedTexSubImage2DARB.
    # (Extension \e GL_ARB_texture_compression.)

    self.CompressedTexSubImage1DARB: "PFNGLCOMPRESSEDTEXSUBIMAGE1DARB" = None
    # < Function pointer to glCompressedTexSubImage1DARB.
    # (Extension \e GL_ARB_texture_compression.)

    self.GetCompressedTexImageARB: "PFNGLGETCOMPRESSEDTEXIMAGEARB" = None
    # < Function pointer to glGetCompressedTexImageARB.
    # (Extension \e GL_ARB_texture_compression.)

    self.TextureCompressionS3TCEXT: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_EXT_texture_compression_s3tc
    # extension is supported, FALSE if not.

    self.TextureMirroredRepeatARB: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_ARB_texture_mirrored_repeat
    # extension is supported, FALSE if not.

    self.GenerateMipmapSGIS: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_SGIS_generate_mipmap
    # extension is supported, FALSE if not.

    self.TextureEdgeClampEXT: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_EXT_texture_edge_clamp
    # extension is supported, FALSE if not.

    self.BlendSquareNV: "RwBool" = None
    # < \ref RwBool, TRUE if the \e GL_NV_blend_square
    # extension is supported, FALSE if not.


RwXWindowInfo = struct RwXWindowInfo
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwXWindowInfo:
    self.display: "void" = None
    self.window: "void" = None
    self.visualInfo: "void" = None
# #endif /* (!defined(DOXYGEN)) */

# make the Win32 OpenGL pixel format descriptor accessible
# #if defined( _WIN32 )

_rwOpenGLPixelFormatDesc: "PIXELFORMATDESCRIPTOR" = None

# #endif /* defined( _WIN32 ) */


# #endif /* OPENGL_DRVMODEL_H */
# RWPUBLICEND
