# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/gfl/libgfl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/gfl/libgfl.h` (597 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Graphics File Library
#
# For Windows & Un*x
#
# GFL library Copyright (c) 1991-2002 Pierre-e Gougelet
# All rights reserved
#
#
# Commercial use is not authorized without agreement
#
# URL:     http://www.xnview.com
# E-Mail : webmaster@xnview.com

# #ifndef __GRAPHIC_FILE_LIBRARY_H__  (preprocessor? i barely know her)
__GRAPHIC_FILE_LIBRARY_H__ = True

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # #ifdef WIN32
    # #ifdef __BORLANDC__
    # #pragma option -a8  /* switch to 8-bytes alignment */
    # #else
    # #pragma pack (push, before_push)
    # #pragma pack (8)
    # #endif
    # #else
    # #endif

    # #ifdef WIN32
    GFLEXTERN = /*__declspec(dllexport)*/
    GFLAPI = __stdcall
    # #else
    GFLEXTERN = True
    GFLAPI = True
    # #endif

    GFL_VERSION = "1.90"

    GFL_FALSE = 0
    GFL_TRUE = 1

    GFL_INT8 = signed char
    GFL_UINT8 = unsigned char
    GFL_INT16 = signed short
    GFL_UINT16 = unsigned short
    GFL_INT32 = signed long
    GFL_UINT32 = unsigned long

    GFL_BOOL = unsigned char

    #
    # ERROR
    GFL_NO_ERROR = 0

    GFL_ERROR_FILE_OPEN = 1
    GFL_ERROR_FILE_READ = 2
    GFL_ERROR_FILE_CREATE = 3
    GFL_ERROR_FILE_WRITE = 4
    GFL_ERROR_NO_MEMORY = 5
    GFL_ERROR_UNKNOWN_FORMAT = 6
    GFL_ERROR_BAD_BITMAP = 7
    GFL_ERROR_BAD_FORMAT_INDEX = 10
    GFL_ERROR_BAD_PARAMETERS = 50

    GFL_UNKNOWN_ERROR = 255

    GFL_ERROR = GFL_INT16

    #
    # ORIGIN type
    GFL_LEFT = 0x00
    GFL_RIGHT = 0x01
    GFL_TOP = 0x00
    GFL_BOTTOM = 0x10
    GFL_TOP_LEFT = (GFL_TOP | GFL_LEFT)
    GFL_BOTTOM_LEFT = (GFL_BOTTOM | GFL_LEFT)
    GFL_TOP_RIGHT = (GFL_TOP | GFL_RIGHT)
    GFL_BOTTOM_RIGHT = (GFL_BOTTOM | GFL_RIGHT)

    GFL_ORIGIN = GFL_UINT16

    #
    # COMPRESSION type
    GFL_NO_COMPRESSION = 0
    GFL_RLE = 1
    GFL_LZW = 2
    GFL_JPEG = 3
    GFL_ZIP = 4
    GFL_SGI_RLE = 5
    GFL_CCITT_RLE = 6
    GFL_CCITT_FAX3 = 7
    GFL_CCITT_FAX3_2D = 8
    GFL_CCITT_FAX4 = 9
    GFL_WAVELET = 10
    GFL_LZW_PREDICTOR = 11
    GFL_UNKNOWN_COMPRESSION = 255

    GFL_COMPRESSION = GFL_UINT16

    #
    # BITMAP type
    GFL_BINARY = 0x0001
    GFL_GREY = 0x0002
    GFL_COLORS = 0x0004
    GFL_RGB = 0x0010
    GFL_RGBA = 0x0020
    GFL_BGR = 0x0040
    GFL_ABGR = 0x0080
    GFL_BGRA = 0x0100
    GFL_ARGB = 0x0200
    GFL_CMYK = 0x0400

    GFL_24BITS = (GFL_RGB | GFL_BGR)
    GFL_32BITS = (GFL_RGBA | GFL_ABGR | GFL_BGRA | GFL_ARGB | GFL_CMYK)
    GFL_TRUECOLORS = (GFL_24BITS | GFL_32BITS)

    GFL_IS24BITS = lambda _a: ((_a) & GFL_24BITS)
    GFL_IS32BITS = lambda _a: ((_a) & GFL_32BITS)
    GFL_ISTRUECOLORS = lambda _a: ((_a) & GFL_TRUECOLORS)

    GFL_BITMAP_TYPE = GFL_UINT16

    #
    # BITMAP struct
    # typedef struct  (no idea what this block is)
    if True:
        Red = [None] * 256  # was GFL_UINT8[256]
        Green = [None] * 256  # was GFL_UINT8[256]
        Blue = [None] * 256  # was GFL_UINT8[256]

    # typedef struct  (no idea what this block is)
    if True:
        GFL_UINT8 Red, Green, Blue, Alpha

    #
    # BITMAP struct
    # typedef struct  (no idea what this block is)
    if True:
        Type: "GFL_BITMAP_TYPE" = None
        Origin: "GFL_ORIGIN" = None
        Width: "GFL_INT32" = None
        Height: "GFL_INT32" = None
        BytesPerLine: "GFL_UINT32" = None
        LinePadding: "GFL_INT16" = None
        Reserved: "GFL_INT16" = None
        BytesPerPixel: "GFL_UINT8" = None
        BitsPerComponent: "GFL_UINT8" = None
        /* Always 8 */
        Xdpi: "GFL_UINT16" = None
        Ydpi: "GFL_UINT16" = None
        TransparentIndex: "GFL_INT16" = None
        /* -1 if not used */
        ColorUsed: "GFL_INT32" = None
        ColorMap: "GFL_COLORMAP" = None
        Data: "GFL_UINT8" = None

    #
    # Channels Order
    GFL_CORDER_INTERLEAVED = 0
    GFL_CORDER_SEQUENTIAL = 1
    GFL_CORDER_SEPARATE = 2

    GFL_CORDER = GFL_UINT16

    #
    # Channels Type
    GFL_CTYPE_GREYSCALE = 0
    GFL_CTYPE_RGB = 1
    GFL_CTYPE_BGR = 2
    GFL_CTYPE_RGBA = 3
    GFL_CTYPE_ABGR = 4
    GFL_CTYPE_CMY = 5
    GFL_CTYPE_CMYK = 6

    GFL_CTYPE = GFL_UINT16

    #
    # Callbacks
    # typedef void *(GFLAPI *GFL_ALLOC_CALLBACK)(GFL_UINT32 size, void *param)
    # typedef void (GFLAPI *GFL_FREE_CALLBACK)(void *buffer, void *param)

    GFL_HANDLE = void

    # typedef GFL_UINT32 (GFLAPI *GFL_READ_CALLBACK)(GFL_HANDLE handle, void *buffer, GFL_UINT32 size)
    # typedef GFL_UINT32 (GFLAPI *GFL_TELL_CALLBACK)(GFL_HANDLE handle)
    # typedef GFL_UINT32 (GFLAPI *GFL_SEEK_CALLBACK)(GFL_HANDLE handle, GFL_INT32 offset, GFL_INT32 origin)
    # typedef GFL_UINT32 (GFLAPI *GFL_WRITE_CALLBACK)(GFL_HANDLE handle, void *buffer, GFL_UINT32 size)

    #
    # LOAD_PARAMS Flags
    GFL_LOAD_SKIP_ALPHA = 0x0001 /* If the bitmap is 32 bits, then alpha is not loaded */
    GFL_LOAD_IGNORE_READ_ERROR = 0x0002
    GFL_LOAD_BY_EXTENSION_ONLY = 0x0004 /* Use only extension to recognize format. Faster */
    GFL_LOAD_READ_ALL_COMMENT = 0x0008 /* Read Comment in GFL_FILE_DESCRIPTION */
    GFL_LOAD_FORCE_COLOR_MODEL = 0x0010 /* Force to load picture in the ColorModel */
    GFL_LOAD_PREVIEW_NO_CANVAS_RESIZE = 0x0020 /* With gflLoadPreview, width & height are the maximum box */
    GFL_LOAD_BINARY_AS_GREY = 0x0040 /* Load Black&White file in greyscale */
    GFL_LOAD_ORIGINAL_COLORMODEL = 0x0080 /* If the colormodel is CMYK, keep it */
    GFL_LOAD_ONLY_FIRST_FRAME = 0x0100 /* No search to check if file is multi-frame */

    #
    # LOAD_PARAMS struct
    # typedef struct  (no idea what this block is)
    if True:
        Flags: "GFL_UINT32" = None
        FormatIndex: "GFL_INT32" = None
        /* -1 for automatic recognition */
        ImageWanted: "GFL_INT32" = None
        /* for multi-page or animated file */
        Origin: "GFL_ORIGIN" = None
        /* default: GFL_TOP_LEFT */
        GFL_BITMAP_TYPE ColorModel; /* Only for 24/32 bits picture, GFL_RGB/GFL_RGBA (default), GFL_BGR/GFL_ABGR, GFL_BGRA, GFL_ARGB */
        GFL_UINT32 LinePadding; /* 1 (default), 2, 4, .... */

        DefaultAlpha: "GFL_UINT8" = None
        /* Used if alpha doesn't exist in original file & ColorModel=RGBA/BGRA/ABGR/ARGB */
        Reserved1: "GFL_UINT8" = None
        Reserved2: "GFL_UINT16" = None

        #
        # RAW/YUV only
        Width: "GFL_INT32" = None
        Height: "GFL_INT32" = None
        Offset: "GFL_UINT32" = None

        #
        # RAW only
        ChannelOrder: "GFL_CORDER" = None
        ChannelType: "GFL_CTYPE" = None

        #
        # PCD only
        PcdBase: "GFL_UINT16" = None
        /* PCD . 2:768x576, 1:384x288, 0:192x144 */

        #
        # EPS/PS/AI/PDF only
        EpsDpi: "GFL_UINT16" = None
        EpsWidth: "GFL_INT32" = None
        EpsHeight: "GFL_INT32" = None

        # struct  (no idea what this block is)
        if True:
            Read: "GFL_READ_CALLBACK" = None
            Tell: "GFL_TELL_CALLBACK" = None
            Seek: "GFL_SEEK_CALLBACK" = None

            Alloc: "GFL_ALLOC_CALLBACK" = None
            /* Not yet implemented */
            Free: "GFL_FREE_CALLBACK" = None
            /* Not yet implemented */
            AllocParam: "void" = None


    #
    # SAVE_PARAMS Flags
    GFL_SAVE_REPLACE_EXTENSION = 0x0001
    GFL_SAVE_WANT_FILENAME = 0x0002

    #
    # SAVE_PARAMS struct
    # typedef struct  (no idea what this block is)
    if True:
        Flags: "GFL_UINT32" = None
        FormatIndex: "GFL_INT32" = None

        Compression: "GFL_COMPRESSION" = None
        Quality: "GFL_INT16" = None
        /* Jpeg/Wic/Fpx */
        CompressionLevel: "GFL_INT16" = None
        /* Png */
        Interlaced: "GFL_BOOL" = None
        /* Gif */
        Progressive: "GFL_BOOL" = None
        /* Jpeg */

        #
        # For RAW/YUV
        Offset: "GFL_UINT32" = None
        ChannelOrder: "GFL_CORDER" = None
        ChannelType: "GFL_CTYPE" = None

        # struct  (no idea what this block is)
        if True:
            Write: "GFL_WRITE_CALLBACK" = None
            /* Not yet implemented */
            Tell: "GFL_TELL_CALLBACK" = None
            /* Not yet implemented */
            Seek: "GFL_SEEK_CALLBACK" = None
            /* Not yet implemented */

            Alloc: "GFL_ALLOC_CALLBACK" = None
            /* Not yet implemented */
            Free: "GFL_FREE_CALLBACK" = None
            /* Not yet implemented */
            AllocParam: "void" = None


    #
    # Color model
    GFL_CM_RGB = 0
    GFL_CM_GREY = 1
    GFL_CM_CMY = 2
    GFL_CM_CMYK = 3
    GFL_CM_YCBCR = 4
    GFL_CM_YUV16 = 5
    GFL_CM_LAB = 6
    GFL_CM_LOGLUV = 7
    GFL_CM_LOGL = 8

    GFL_COLORMODEL = GFL_UINT16

    #
    # FILE_INFORMATION struct
    # typedef struct  (no idea what this block is)
    if True:
        Type: "GFL_BITMAP_TYPE" = None
        Origin: "GFL_ORIGIN" = None
        Width: "GFL_INT32" = None
        Height: "GFL_INT32" = None
        FormatIndex: "GFL_INT32" = None
        FormatName = [None] * 8  # was char[8]
        Description = [None] * 64  # was char[64]
        Xdpi: "GFL_UINT16" = None
        Ydpi: "GFL_UINT16" = None
        BitsPerPlane: "GFL_UINT16" = None
        NumberOfPlanes: "GFL_UINT16" = None
        BytesPerPlane: "GFL_UINT32" = None
        NumberOfImages: "GFL_INT32" = None
        FileSize: "GFL_UINT32" = None
        ColorModel: "GFL_COLORMODEL" = None
        Compression: "GFL_COMPRESSION" = None
        CompressionDescription = [None] * 64  # was char[64]
        NumberOfComment: "GFL_UINT16" = None
        Reserved2: "GFL_UINT16" = None
        Comment: "char" = None

    GFL_READ = 0x01
    GFL_WRITE = 0x02

    #
    # FORMAT_INFORMATION struct
    # typedef struct  (no idea what this block is)
    if True:
        Index: "GFL_INT32" = None
        Name = [None] * 8  # was char[8]
        Description = [None] * 64  # was char[64]
        Status: "GFL_UINT32" = None
        NumberOfExtension: "GFL_UINT32" = None
        char Extension[16][8]

    #
    # Functions

    extern GFLEXTERN void * GFLAPI gflMemoryAlloc( GFL_UINT32 size )

    extern GFLEXTERN void * GFLAPI gflMemoryRealloc( void *ptr, GFL_UINT32 size )

    extern GFLEXTERN void GFLAPI gflMemoryFree( void *ptr )

    #
    # ~~

    extern GFLEXTERN const char * GFLAPI gflGetVersion( void )

    extern GFLEXTERN const char * GFLAPI gflGetVersionOfLibformat( void )

    #
    # ~~

    extern GFLEXTERN GFL_ERROR GFLAPI gflLibraryInit( void )

    extern GFLEXTERN void GFLAPI gflLibraryExit( void )

    extern GFLEXTERN void GFLAPI gflEnableLZW( GFL_BOOL ); /* If you have the Unisys license */

    extern GFLEXTERN void GFLAPI gflSetPluginsPathname( const char * )

    #
    # ~~

    extern GFLEXTERN GFL_INT32 GFLAPI gflGetNumberOfFormat( void )

    extern GFLEXTERN GFL_INT32 GFLAPI gflGetFormatIndexByName( const char *name )

    extern GFLEXTERN const char * GFLAPI gflGetFormatNameByIndex( GFL_INT32 index )

    extern GFLEXTERN GFL_BOOL GFLAPI gflFormatIsSupported( const char *name )

    extern GFLEXTERN GFL_BOOL GFLAPI gflFormatIsWritableByIndex( GFL_INT32 index )

    extern GFLEXTERN GFL_BOOL GFLAPI gflFormatIsWritableByName( const char *name )

    extern GFLEXTERN GFL_BOOL GFLAPI gflFormatIsReadableByIndex( GFL_INT32 index )

    extern GFLEXTERN GFL_BOOL GFLAPI gflFormatIsReadableByName( const char *name )

    extern GFLEXTERN const char * GFLAPI gflGetDefaultFormatSuffixByIndex( GFL_INT32 index )

    extern GFLEXTERN const char * GFLAPI gflGetDefaultFormatSuffixByName( const char *name )

    extern GFLEXTERN const char * GFLAPI gflGetFormatDescriptionByIndex( GFL_INT32 index )

    extern GFLEXTERN const char * GFLAPI gflGetFormatDescriptionByName( const char *name )

    extern GFLEXTERN GFL_ERROR GFLAPI gflGetFormatInformationByIndex( GFL_INT32 index, GFL_FORMAT_INFORMATION *info )

    extern GFLEXTERN GFL_ERROR GFLAPI gflGetFormatInformationByName( const char *name, GFL_FORMAT_INFORMATION *info )

    #
    # ~~

    extern GFLEXTERN const char * GFLAPI gflGetErrorString( GFL_ERROR error )

    extern GFLEXTERN const char * GFLAPI gflGetLabelForColorModel( GFL_COLORMODEL color_model )

    extern GFLEXTERN GFL_ERROR GFLAPI gflGetFileInformation( const char *filename, GFL_INT32 index, GFL_FILE_INFORMATION *info )

    extern GFLEXTERN void GFLAPI gflFreeFileInformation( GFL_FILE_INFORMATION *info )

    extern GFLEXTERN void GFLAPI gflGetDefaultLoadParams( GFL_LOAD_PARAMS *params )

    extern GFLEXTERN GFL_ERROR GFLAPI gflLoadBitmap( const char *filename, GFL_BITMAP **bitmap, GFL_LOAD_PARAMS *params, GFL_FILE_INFORMATION *info )

    extern GFLEXTERN GFL_ERROR GFLAPI gflLoadBitmapFromHandle( GFL_HANDLE handle, GFL_BITMAP **bitmap, GFL_LOAD_PARAMS *params, GFL_FILE_INFORMATION *info )

    extern GFLEXTERN void GFLAPI gflGetDefaultPreviewParams( GFL_LOAD_PARAMS *params )

    extern GFLEXTERN GFL_ERROR GFLAPI gflLoadPreview( const char *filename, GFL_INT32 width, GFL_INT32 height, GFL_BITMAP **bitmap, GFL_LOAD_PARAMS *params, GFL_FILE_INFORMATION *info )

    extern GFLEXTERN GFL_ERROR GFLAPI gflLoadPreviewFromHandle( GFL_HANDLE handle, GFL_INT32 width, GFL_INT32 height, GFL_BITMAP **bitmap, GFL_LOAD_PARAMS *params, GFL_FILE_INFORMATION *info )

    extern GFLEXTERN void GFLAPI gflGetDefaultSaveParams( GFL_SAVE_PARAMS *params )

    extern GFLEXTERN GFL_ERROR GFLAPI gflSaveBitmap( char *filename, const GFL_BITMAP *bitmap, GFL_SAVE_PARAMS *params )

    extern GFLEXTERN GFL_ERROR GFLAPI gflSaveBitmapIntoHandle( GFL_HANDLE handle, const GFL_BITMAP *bitmap, GFL_SAVE_PARAMS *params )

    #
    # ~~

    GFL_FILE_HANDLE = void

    extern GFLEXTERN GFL_ERROR GFLAPI gflFileCreate ( GFL_FILE_HANDLE *handle, const char *filename, GFL_UINT32 image_count, GFL_SAVE_PARAMS *params )

    extern GFLEXTERN GFL_ERROR GFLAPI gflFileAddPicture ( GFL_FILE_HANDLE handle, const GFL_BITMAP *bitmap )

    extern GFLEXTERN void GFLAPI gflFileClose ( GFL_FILE_HANDLE handle )

    #
    # ~~

    extern GFLEXTERN GFL_BITMAP * GFLAPI gflAllockBitmap( GFL_BITMAP_TYPE type, GFL_INT32 width, GFL_INT32 height, GFL_UINT32 line_padding, const GFL_COLOR * color )

    extern GFLEXTERN void GFLAPI gflFreeBitmap( GFL_BITMAP *bitmap )

    extern GFLEXTERN void GFLAPI gflFreeBitmapData( GFL_BITMAP *bitmap ); /* bitmap is not freed */

    extern GFLEXTERN GFL_BITMAP * GFLAPI gflCloneBitmap( const GFL_BITMAP *bitmap )

    #
    # ~~

    GFL_RESIZE_QUICK = 0
    GFL_RESIZE_BILINEAR = 1

    extern GFLEXTERN GFL_ERROR GFLAPI gflResize( GFL_BITMAP *src, GFL_BITMAP **dst, GFL_INT32 width, GFL_INT32 height, GFL_UINT32 method, GFL_UINT32 flags )

    GFL_MODE_TO_BINARY = 1
    GFL_MODE_TO_4GREY = 2
    GFL_MODE_TO_8GREY = 3
    GFL_MODE_TO_16GREY = 4
    GFL_MODE_TO_32GREY = 5
    GFL_MODE_TO_64GREY = 6
    GFL_MODE_TO_128GREY = 7
    GFL_MODE_TO_216GREY = 8
    GFL_MODE_TO_256GREY = 9
    GFL_MODE_TO_8COLORS = 12
    GFL_MODE_TO_16COLORS = 13
    GFL_MODE_TO_32COLORS = 14
    GFL_MODE_TO_64COLORS = 15
    GFL_MODE_TO_128COLORS = 16
    GFL_MODE_TO_216COLORS = 17
    GFL_MODE_TO_256COLORS = 18
    GFL_MODE_TO_RGB = 19
    GFL_MODE_TO_RGBA = 20
    GFL_MODE_TO_BGR = 21
    GFL_MODE_TO_ABGR = 22
    GFL_MODE_TO_BGRA = 23
    GFL_MODE_TO_ARGB = 24

    GFL_MODE_TO_TRUE_COLORS = GFL_MODE_TO_RGB

    GFL_MODE = GFL_UINT16

    GFL_MODE_NO_DITHER = 0
    GFL_MODE_PATTERN_DITHER = 1
    GFL_MODE_HALTONE45_DITHER = 2 /* Only with GFL_MODE_TO_BINARY */
    GFL_MODE_HALTONE90_DITHER = 3 /* Only with GFL_MODE_TO_BINARY */
    GFL_MODE_ADAPTIVE = 4
    GFL_MODE_FLOYD_STEINBERG = 5 /* Only with GFL_MODE_TO_BINARY */

    GFL_MODE_PARAMS = GFL_UINT16

    extern GFLEXTERN GFL_ERROR GFLAPI gflChangeColorDepth( GFL_BITMAP *src, GFL_BITMAP **dst, GFL_MODE mode, GFL_MODE_PARAMS params )

    #
    # ~~

    gflGetBitmapPtr = lambda  _bitmap, _y : None
    ((_bitmap).Data + (_y) * (_bitmap).BytesPerLine)

    extern GFLEXTERN GFL_ERROR GFLAPI gflGetColorAt( const GFL_BITMAP *src, GFL_INT32 x, GFL_INT32 y, GFL_COLOR *color )
    extern GFLEXTERN GFL_ERROR GFLAPI gflSetColorAt( GFL_BITMAP *src, GFL_INT32 x, GFL_INT32 y, const GFL_COLOR *color )

    #
    # ~~

    # typedef struct  (no idea what this block is)
    if True:
        GFL_INT32 x, y, w, h

    # typedef struct  (no idea what this block is)
    if True:
        GFL_INT32 x, y

    extern GFLEXTERN GFL_ERROR GFLAPI gflFlipVertical ( GFL_BITMAP *src, GFL_BITMAP **dst )
    extern GFLEXTERN GFL_ERROR GFLAPI gflFlipHorizontal ( GFL_BITMAP *src, GFL_BITMAP **dst )
    extern GFLEXTERN GFL_ERROR GFLAPI gflCrop ( GFL_BITMAP *src, GFL_BITMAP **dst, const GFL_RECT *rect )
    extern GFLEXTERN GFL_ERROR GFLAPI gflAutoCrop ( GFL_BITMAP *src, GFL_BITMAP **dst, const GFL_COLOR *color, GFL_INT32 tolerance )

    #
    # ~~

    GFL_CANVASRESIZE_CENTER = 0
    GFL_CANVASRESIZE_TOPLEFT = 1
    GFL_CANVASRESIZE_TOPRIGHT = 2
    GFL_CANVASRESIZE_BOTTOMLEFT = 3
    GFL_CANVASRESIZE_BOTTOMRIGHT = 4
    GFL_CANVASRESIZE_TOP = 5
    GFL_CANVASRESIZE_BOTTOM = 6
    GFL_CANVASRESIZE_LEFT = 7
    GFL_CANVASRESIZE_RIGHT = 8

    GFL_CANVASRESIZE = GFL_UINT32

    extern GFLEXTERN GFL_ERROR GFLAPI gflResizeCanvas ( GFL_BITMAP *src, GFL_BITMAP **dst, GFL_INT32 width, GFL_INT32 height, GFL_CANVASRESIZE mode, const GFL_COLOR *color )

    #
    # ~~

    extern GFLEXTERN GFL_ERROR GFLAPI gflRotate ( GFL_BITMAP *src, GFL_BITMAP **dst, GFL_INT32 angle, const GFL_COLOR *background_color )
    extern GFLEXTERN GFL_ERROR GFLAPI gflRotateFine ( GFL_BITMAP *src, GFL_BITMAP **dst, double angle, const GFL_COLOR *background_color )

    extern GFLEXTERN GFL_ERROR GFLAPI gflReplaceColor ( GFL_BITMAP *src, GFL_BITMAP **dst, const GFL_COLOR *color, const GFL_COLOR *new_color, GFL_INT32 tolerance )

    extern GFLEXTERN GFL_ERROR GFLAPI gflBitblt ( const GFL_BITMAP *src, const GFL_RECT *rect, GFL_BITMAP *dst, GFL_INT32 x_dest, GFL_INT32 y_dest )
    extern GFLEXTERN GFL_ERROR GFLAPI gflMerge ( const GFL_BITMAP *src[], const GFL_POINT origin[], const GFL_UINT32 opacity[], GFL_INT32 num_bitmap, GFL_BITMAP **dst )

    # #ifdef WIN32
    # #ifdef __BORLANDC__
    # #pragma option -a.
    # #else
    # #pragma pack (pop, before_push)
    # #endif
    # #else
    # #endif

    # #ifdef __cplusplus
# #endif

# #endif
