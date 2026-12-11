# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rt2d.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rt2d.h` (1048 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Data structures for 2d toolkit
#
# Copyright (c) Criterion Software Limited

#
# *
# Module  : rt2d.h                                                        *
# *
# Purpose :                                                               *
# *

# #ifndef RT2D_H  (preprocessor? i barely know her)
RT2D_H = True

#
# \defgroup rt2d Rt2d
# \ingroup 2dtools
#
# 2D Rendering Toolkit for RenderWare.

#
# \defgroup rt2ddatatypes Data Types
# \ingroup rt2d
#
# Basic Data Types

#
# \defgroup rt2dsub Rt2d
# \ingroup rt2d
#
# Rt2d functions

#
# \defgroup rt2dbrush Rt2dBrush
# \ingroup rt2d
#
# Brush functions

#
# \defgroup rt2dctm Rt2dCTM
# \ingroup rt2d
#
# Current Transformation Matrix (CTM)

#
# \defgroup rt2ddevice Rt2dDevice
# \ingroup rt2d
#
# Camera device functions

#
# \defgroup rt2dfont Rt2dFont
# \ingroup rt2d
#
# Font functions

#
# \defgroup rt2dobject Rt2dObject
# \ingroup rt2d
#
# Objects

#
# \defgroup rt2dobjectstring Rt2dObjectString
# \ingroup rt2d
#
# String functions

#
# \defgroup rt2dpath Rt2dPath
# \ingroup rt2d
#
# Path functions

#
# \defgroup rt2dpickregion Rt2dPickRegion
# \ingroup rt2d
#
# Pick regions

#
# \defgroup rt2dscene Rt2dScene
# \ingroup rt2d
#
# Scenes

#
# \defgroup rt2dshape Rt2dShape
# \ingroup rt2d
#
# Shapes

#
# \defgroup rt2drwv2d RwV2d
# \ingroup rt2d
#
# Rt2d plugin directly extends the Core Library's RwV2d API functions.

#
# Includes

from rpworld import *  # noqa: F403 (it is fine)
from rt2d.rpe____________.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Defines

Rt2dBrushSetWidthMacro = lambda _brush, _width: None
( ( (_brush).halfwidth = ((_width) * 0.5) ), (_brush) )

Rt2dBrushGetWidthMacro = lambda _brush: None
( (_brush).halfwidth * 2.0 )

Rt2dCTMReadMacro = lambda _result: None
(RwMatrixCopy((_result), _rt2dCTMGet()), (_result))

# #if defined (GCN_DRVMODEL_H)
VERTEXCACHESIZE = 64
# #else
VERTEXCACHESIZE = 256
# #endif


#
# Global Types

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    #
    # rt2dShadeParameters
    # typedef for a structure describing Shade Parameters
    rt2dShadeParameters = struct rt2dShadeParameters

    #
    #
    # rt2dShadeParameters
    # describes Shade Parameters

    # #if (!defined(DOXYGEN))
    @dataclass  # was a struct
    class rt2dShadeParameters:
        self.col: "RwRGBAReal" = None
        /* col */
        self.uv: "RwV2d" = None
        /* uv */
    # #endif /* (!defined(DOXYGEN)) */

    #
    # \ingroup rt2ddatatypes
    # \struct Rt2dBrush
    # Brush object.
    # This should be considered an opaque type.
    # Use Rt2dBrush API functions to access.
    Rt2dBrush = struct Rt2dBrush

    #
    # Rt2dBrush
    # structure describing a Brush
    # #if (!defined(DOXYGEN))
    @dataclass  # was a struct
    class Rt2dBrush:
        self.top: "rt2dShadeParameters" = None
        self.dtop: "rt2dShadeParameters" = None
        self.bottom: "rt2dShadeParameters" = None
        self.dbottom: "rt2dShadeParameters" = None
        self.colorCache: "RwRGBA" = None
        self.flag: "RwInt32" = None
        self.texture: "RwTexture" = None
        self.material: "RpMaterial" = None
        self.halfwidth: "RwReal" = None
        self.refCount: "RwInt32" = None
    # #endif /* (!defined(DOXYGEN)) */

    #
    # \ingroup rt2ddatatypes
    # \struct Rt2dPath
    # Path object.
    # This should be considered an opaque type.
    # Use Rt2dPath API functions to access.
    Rt2dPath = struct Rt2dPath

    #
    # \ingroup rt2ddatatypes
    # \struct Rt2dFont
    # Font object.
    # This should be considered an opaque type.
    # Use Rt2dFont API functions to access.
    Rt2dFont = struct Rt2dFont

    #
    # typedef used for referencing a spot in a font dictionary
    _rt2dFontDictionaryNode = struct _rt2dFontDictionaryNode


    Rt2dBBox = struct Rt2dBBox
    #
    # \ingroup rt2ddatatypes
    # \struct Rt2dBBox
    # structure describing a Bounding Box
    @dataclass  # was a struct
    class Rt2dBBox:
        self.x: "RwReal" = None
        /**< x-coordinate of lower-left corner */
        self.y: "RwReal" = None
        /**< y-coordinate of lower-left corner */
        self.w: "RwReal" = None
        /**< Width */
        self.h: "RwReal" = None
        /**< Height */

    #
    # \ingroup rt2ddatatypes
    # \struct Rt2dObject
    # Structure describing a 2d Object
    # This should be considered an opaque type.
    # Use Rt2dObject, Rt2dScene, Rt2dShape, Rt2dPickRegion or Rt2dObjectString
    # API functions to access.
    Rt2dObject = struct Rt2dObject

    #
    # typedef for a structure describing a scene of shapes (opaque)
    _rt2dScene = struct _rt2dScene

    #
    # typedef for a structure describing the depth of an object
    _rt2dDepthOfObject = struct _rt2dDepthOfObject

    # #if (!defined(DOXYGEN))
    #
    # typedef for a structure describing the depth of an object
    @dataclass  # was a struct
    class _rt2dDepthOfObject:
        self.object: "Rt2dObject" = None
        self.depth: "RwInt32" = None

    #
    # structure describing a scene of shapes
    @dataclass  # was a struct
    class _rt2dScene:
        self.objects: "RwSList" = None
        /* collection of objects in scene */
        self.objectCount: "RwInt32" = None
        /* number of objects */
        self.depths: "RwSList" = None
        /* depths for depthsort */
        self.isDirtyDepths: "RwBool" = None
        /* depthsort needs updating */
    # #endif /* (!defined(DOXYGEN)) */

    #
    # typedef for a structure describing a shape (opaque)
    _rt2dShape = struct _rt2dShape

    # #if (!defined(DOXYGEN))
    _rt2dShapeRep = struct _rt2dShapeRep
    @dataclass  # was a struct
    class _rt2dShapeRep:
        self.nodes: "RwSList" = None
        /* individual stroked/filled regions of the shape */
        self.refCount: "RwUInt32" = None
        /* number of shapes referencing self rep */
        self.geometry: "RpGeometry" = None
        /* Shareable geometry */

    extern _rt2dShapeRep *
    _rt2dShapeRepCreate(RwInt32 nodeCount)

    RwBool: "extern" = None
    _rt2dShapeRepDestroy(_rt2dShapeRep *)

    RwUInt32: "extern" = None
    _rt2dShapeRepAddRef(_rt2dShapeRep *)

    _rt2dSceneResourcePool = struct _rt2dSceneResourcePool
    @dataclass  # was a struct
    class _rt2dSceneResourcePool:
        self.shapeReps: "_rt2dShapeRep" = None
        self.numShapeReps: "RwUInt32" = None

    RwBool: "extern" = None
    _rt2dSceneResourcePoolFindShapeRep(const _rt2dSceneResourcePool * pool, const _rt2dShapeRep * rep, RwInt32 * npIndex)

    @dataclass  # was a struct
    class _rt2dShape:
        self.rep: "_rt2dShapeRep" = None
        self.colorCache: "RwRGBA" = None
        /* Shape's color cache */
        self.atomic: "RpAtomic" = None
        /* Atomic repn */

    #
    # typedef for a structure describing a pick region that can be tested for point inclusion (opaque)
    _rt2dPickRegion = struct _rt2dPickRegion

    #
    # structure describing a pick region that can be tested for point inclusion
    @dataclass  # was a struct
    class _rt2dPickRegion:
        self.path: "Rt2dPath" = None
        /* path that defines region for testing */
        self.bbox: "Rt2dBBox" = None
        /* bounding box of path */
        self.transformation: "RwMatrix" = None
        # ivnert transformation used to place the pick region

    #
    # structure describing a renderable text string

    @dataclass  # was a struct
    class _rt2dObjectString:
        self.textString: "RwChar" = None
        /* Text string to be rendered */
        self.brush: "Rt2dBrush" = None
        /* Brush to be used to draw text */
        self.maxLength: "RwInt32" = None
        /* Maximum string length before reallocation, excluding null */
        self.height: "RwReal" = None
        /* Font rendering Height */
        self.font: "_rt2dFontDictionaryNode" = None
        /* Dictionary node identifying font to be used */
    # #endif /* (!defined(DOXYGEN)) */

    #
    # typedef for a renderable string
    _rt2dObjectString = struct _rt2dObjectString
    #
    # \ingroup rt2ddatatypes
    # \ref Rt2dObjectTypeEnum
    # enumeration describing types of Rt2dObject
    class Rt2dObjectTypeEnum(IntEnum):
        rt2DOBJECTTYPEOBJECT = 0
        /**<An untyped (yet) object */ = auto()
        rt2DOBJECTTYPESCENE = auto()
        /**<Container of objects */ = auto()
        rt2DOBJECTTYPESHAPE = auto()
        /**<Shape object       */ = auto()
        rt2DOBJECTTYPEPICKREGION = auto()
        /**<Pick region object */ = auto()
        rt2DOBJECTTYPEOBJECTSTRING = auto()
        /**<Text string object */ = auto()
        rt2DOBJECTTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT /* Ensures len(enum) == len(RwInt32)) */

    _rt2dObjectdata = union _rt2dObjectdata

    # #if (!defined(DOXYGEN))
    class _rt2dObjectdata:
        self.shape: "_rt2dShape" = None
        self.scene: "_rt2dScene" = None
        self.pickRegion: "_rt2dPickRegion" = None
        self.objectString: "_rt2dObjectString" = None

    #
    # A base structure for forming a hierarchy of 2D shapes

    Rt2dObjectIsLocked = 0x00000001
    Rt2dObjectDirtyLTM = 0x00000002
    Rt2dObjectVisible = 0x00000004
    Rt2dObjectDirtyColor = 0x00000008

    Rt2dObjectStringGotNoFonts = 0x01000000

    @dataclass  # was a struct
    class Rt2dObject:
        self.type: "RwInt32" = None
        /* tag identifying type of object */
        self.depth: "RwInt32" = None
        /* z-order of object under parent */
        self.flag: "RwInt32" = None
        /* ... */
        self.MTM: "RwMatrix" = None
        /* local transformation matrix for object */
        self.LTM: "RwMatrix" = None
        /* global transformation matrix for object */
        self.colorMult: "RwRGBAReal" = None
        /* color multiply applied to object */
        self.colorOffs: "RwRGBAReal" = None
        /* color offset applied to object */
        self.data: "_rt2dObjectdata" = None
    # #endif /* (!defined(DOXYGEN)) */


    #
    # \ingroup rt2ddatatypes
    # \ref Rt2dObjectCallBack
    # typedef for a callback on an object in a collection
    #
    # \param object is a specific object
    # \param parent is the containing scene
    # \param data is user data
    #
    # \return return value is ignored
    # typedef Rt2dObject *(* Rt2dObjectCallBack)(Rt2dObject *object, Rt2dObject *parent, void *data)

    #
    # \ingroup rt2ddatatypes
    # \ref Rt2dFontCallBackRead
    # Rt2dFontCallBackRead represents the function used by \ref Rt2dFontRead to read
    # the specified font from a disk file. This function should return a
    # pointer to the font to indicate success. The returned font is owned by
    # the Rt2d internal font dictionary, and is destroyed on calling
    # \ref Rt2dClose
    #
    # \param name is the name of the font to read
    #
    # \return return the font if successful, NULL otherwise
    #
    # \see Rt2dFontSetReadCallBack
    # \see Rt2dFontGetReadCallBack
    # typedef Rt2dFont*(* Rt2dFontCallBackRead)(const RwChar *name)

    #
    # \ingroup rt2ddatatypes
    # \ref Rt2dJustificationType
    # enumeration describing Justification
    class Rt2dJustificationType(IntEnum):
        rt2dJUSTIFYLEFT = auto()
        /**<Left-justification */ = auto()
        rt2dJUSTIFYCENTER = auto()
        /**<Center-justification */ = auto()
        rt2dJUSTIFYRIGHT = auto()
        /**<Right-justification */ = auto()
        rt2DJUSTIFICATIONTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT /* Ensures len(enum) == len(RwInt32)) */

    #
    # Rt2dObjectEnum
    # typedef for a enumeration describing an object type enclosed by Rt2dObject
    Rt2dJustificationType = enum Rt2dJustificationType

    #
    # \ingroup rt2ddatatypes
    # \ref Rt2dShapeNodeFlag
    # Passed to \ref Rt2dShapeAddNode, these flags specify
    # the type and properties of the path.
    class Rt2dShapeNodeFlag(IntEnum):
        rt2dSHAPENODEFLAGNONE = 0x0000
        rt2dSHAPENODEFLAGSOLID = 0x0001
        /**< Shape's node is a solid = auto()
        not outline */ = auto()
        rt2dSHAPENODEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT /* Ensure len(enum) == len(RwInt32) */


    # #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

    Rt2dBrushSetWidth = lambda _brush, _width: None
    def Rt2dBrushSetWidthMacro(_brush, _width):

        Rt2dBrushGetWidth = lambda _brush: None
        def Rt2dBrushGetWidthMacro(_brush):

            Rt2dCTMRead = lambda _result: None
            def Rt2dCTMReadMacro(_result):

                # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

                #
                # Internal constants
                _rt2dColorMultUnity: "RwRGBAReal" = None
    _rt2dColorOffsZero: "RwRGBAReal" = None

    #
    # Function prototypes
    void: "extern" = None
    Rt2dBrushSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    void: "extern" = None
    Rt2dFontSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    void: "extern" = None
    Rt2dFontDictNodeSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    void: "extern" = None
    Rt2dObjectSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    void: "extern" = None
    Rt2dPathSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    #
    # INITIALIZE
    void: "extern" = None
    Rt2dOpen(RwCamera *cam)

    void: "extern" = None
    Rt2dClose(void)

    void: "extern" = None
    Rt2dTriVertSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    void: "extern" = None
    Rt2dTriPolySetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    #
    # PATHS
    extern Rt2dPath *
    Rt2dPathCreate(void)

    RwBool: "extern" = None
    Rt2dPathDestroy(Rt2dPath *path)

    extern Rt2dPath *
    Rt2dPathLock(Rt2dPath *path)

    extern Rt2dPath *
    Rt2dPathUnlock(Rt2dPath *path)

    RwBool: "extern" = None
    Rt2dPathIsLocked(Rt2dPath *path)

    RwUInt32: "extern" = None
    Rt2dPathStreamGetSize(Rt2dPath *path)

    extern Rt2dPath *
    Rt2dPathStreamWrite(Rt2dPath *path, RwStream *stream)

    extern Rt2dPath *
    Rt2dPathStreamRead(RwStream *stream)

    extern Rt2dPath *
    Rt2dPathEmpty(Rt2dPath *path)

    extern Rt2dPath *
    Rt2dPathCopy(Rt2dPath *dst, const Rt2dPath *src)

    extern Rt2dPath *
    Rt2dPathInset(Rt2dPath *path, RwReal inset)

    extern Rt2dPath *
    Rt2dPathMoveto(Rt2dPath *path, RwReal x, RwReal y)

    extern Rt2dPath *
    Rt2dPathLineto(Rt2dPath *path, RwReal x, RwReal y)

    extern Rt2dPath *
    Rt2dPathRLineto(Rt2dPath *path, RwReal x, RwReal y)

    extern Rt2dPath *
    Rt2dPathCurveto(Rt2dPath *path, RwReal x1, RwReal y1, RwReal x2, RwReal y2, RwReal x3, RwReal y3)

    extern Rt2dPath *
    Rt2dPathRCurveto(Rt2dPath *path, RwReal x1, RwReal y1, RwReal x2, RwReal y2, RwReal x3, RwReal y3)

    extern Rt2dPath *
    Rt2dPathClose(Rt2dPath *path)

    extern Rt2dPath *
    Rt2dPathRect(Rt2dPath *path, RwReal x, RwReal y, RwReal w, RwReal h)

    extern Rt2dPath *
    Rt2dPathRoundRect(Rt2dPath *path, RwReal x, RwReal y, RwReal w, RwReal h, RwReal radius)

    extern Rt2dPath *
    Rt2dPathOval(Rt2dPath *path, RwReal x, RwReal y, RwReal w, RwReal h)

    extern Rt2dPath *
    Rt2dPathFlatten(Rt2dPath *path)

    extern const Rt2dPath *
    Rt2dPathGetBBox(const Rt2dPath *path, Rt2dBBox *bbox)

    extern Rt2dPath *
    Rt2dPathCreateMorphResultPath(Rt2dPath *path)

    extern Rt2dPath *
    Rt2dPathMorph(Rt2dPath *result, Rt2dPath *source, Rt2dPath *destination, RwReal alpha)

    #
    # BRUSHES
    extern Rt2dBrush *
    Rt2dBrushCreate(void)

    RwBool: "extern" = None
    Rt2dBrushDestroy(Rt2dBrush * brush)

    extern Rt2dBrush *
    Rt2dBrushSetRGBA(Rt2dBrush *brush, RwRGBA * col0, RwRGBA * col1, RwRGBA * col2, RwRGBA * col3)

    extern Rt2dBrush *
    Rt2dBrushSetUV(Rt2dBrush *brush, RwV2d *uv0, RwV2d *uv1, RwV2d *uv2, RwV2d *uv3)

    extern Rt2dBrush *
    Rt2dBrushSetTexture(Rt2dBrush* brush, RwTexture* texture)

    RwUInt32: "extern" = None
    Rt2dBrushStreamGetSize(Rt2dBrush *brush)

    extern Rt2dBrush *
    Rt2dBrushStreamWrite(Rt2dBrush *brush, RwStream *stream)

    extern Rt2dBrush *
    Rt2dBrushStreamRead(RwStream *stream)

    #
    # FONTS
    extern const RwChar *
    Rt2dFontSetPath(const RwChar *path)

    extern Rt2dFont *
    Rt2dFontRead(const RwChar *name)

    RwBool: "extern" = None
    Rt2dFontSetReadCallBack(Rt2dFontCallBackRead fpCallBack)

    Rt2dFontCallBackRead: "extern" = None
    Rt2dFontGetReadCallBack (void)

    RwUInt32: "extern" = None
    Rt2dFontStreamGetSize(Rt2dFont *font)

    extern Rt2dFont *
    Rt2dFontStreamWrite(Rt2dFont *font, RwStream *stream)

    extern Rt2dFont *
    Rt2dFontStreamRead(RwStream *stream)

    RwBool: "extern" = None
    Rt2dFontDestroy(Rt2dFont *font)

    RwReal: "extern" = None
    Rt2dFontGetHeight(Rt2dFont *font)

    RwReal: "extern" = None
    Rt2dFontGetStringWidth(Rt2dFont *font, const RwChar *string, RwReal height)

    extern Rt2dFont *
    Rt2dFontShow(Rt2dFont *font, const RwChar *string, RwReal height, RwV2d *anchor, Rt2dBrush *brush)

    extern Rt2dFont *
    Rt2dFontFlow(Rt2dFont* font, RwChar* string, RwReal height, Rt2dBBox* bbox, Rt2dJustificationType format, Rt2dBrush* brush)

    extern Rt2dFont *
    Rt2dFontSetIntergapSpacing(Rt2dFont *font, RwReal gap)

    RwBool: "extern" = None
    Rt2dFontIsUnicode(Rt2dFont * font)

    RwBool: "extern" = None
    Rt2dFontIsOutline(Rt2dFont * font)

    extern Rt2dFont *
    Rt2dFontGetFont( RwChar * fontName )

    extern Rt2dFont *
    _rt2dFontDictionaryAddFont(Rt2dFont *font, const RwChar *name)

    extern Rt2dFont *
    _rt2dFontDictionaryRemoveFont(Rt2dFont *font)

    extern RwTexDictionary *
    Rt2dFontTexDictionaryGet( void )

    extern RwTexDictionary *
    Rt2dFontTexDictionarySet( RwTexDictionary *texDict )

    RwUInt32: "extern" = None
    _rt2dFontGetCharacterSetCount(Rt2dFont * font)

    RwUInt32: "extern" = None
    _rt2dFontGetCharacterSet(Rt2dFont *font, RwInt32 *charSet)

    #
    # FILLING
    extern Rt2dPath *
    Rt2dPathFill(Rt2dPath *path, Rt2dBrush *brush)
    #
    # STROKING
    extern Rt2dPath *
    Rt2dPathStroke(Rt2dPath *path, Rt2dBrush *brush)

    #
    # TRANSFORMS
    RwBool: "extern" = None
    Rt2dCTMPush(void)

    RwBool: "extern" = None
    Rt2dCTMPop(void)

    RwBool: "extern" = None
    Rt2dCTMSetIdentity(void)

    RwBool: "extern" = None
    Rt2dCTMScale(RwReal x, RwReal y)

    RwBool: "extern" = None
    Rt2dCTMTranslate(RwReal x, RwReal y)

    RwBool: "extern" = None
    Rt2dCTMRotate(RwReal theta)

    RwBool: "extern" = None
    RwV2dIsInPath(RwV2d *point, Rt2dPath *path)

    extern RwV2d *
    RwV2dInvertTransform(RwV2d *pointOut, RwV2d *pointIn)


    #
    # DEVICE SETTINGS
    RwBool: "extern" = None
    Rt2dDeviceSetCamera(RwCamera *cam)

    extern RwCamera *
    Rt2dDeviceGetCamera(void)

    RwBool: "extern" = None
    Rt2dDeviceGetStep(RwV2d *xstep, RwV2d *ystep, RwV2d *origin)

    RwBool: "extern" = None
    Rt2dDeviceSetMetric(RwReal x, RwReal y, RwReal w, RwReal h)

    RwBool: "extern" = None
    Rt2dDeviceGetMetric(RwReal *x, RwReal *y, RwReal *w, RwReal *h)

    RwBool: "extern" = None
    Rt2dDeviceSetFlat(RwReal r)

    RwBool: "extern" = None
    Rt2dDeviceGetClippath(Rt2dPath *path)

    RwBool: "extern" = None
    Rt2dVisible(RwReal x, RwReal y, RwReal w, RwReal h)

    RwBool: "extern" = None
    Rt2dDeviceSetLayerDepth(RwReal depth)

    RwBool: "extern" = None
    Rt2dSetPipelineFlags(RwUInt32 flags)

    #
    # HIERARCHICAL SCENE FUNCTIONS - OBJECT MANIPULATION

    extern Rt2dObject *
    Rt2dObjectSetVisible(Rt2dObject *object,RwBool visible)

    RwBool: "extern" = None
    Rt2dObjectIsVisible(Rt2dObject *object)

    void: "extern" = None
    Rt2dObjectMTMChanged(Rt2dObject *object)

    extern RwMatrix *
    Rt2dObjectGetLTM(Rt2dObject *object)

    extern RwMatrix *
    Rt2dObjectGetMTM(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectSetMTM(Rt2dObject *object, RwMatrix *mtm)

    void: "extern" = None
    Rt2dObjectApplyCTM(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectMTMSetIdentity(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectMTMScale(Rt2dObject *object, RwReal x, RwReal y)

    extern Rt2dObject *
    Rt2dObjectMTMTranslate(Rt2dObject *object, RwReal x, RwReal y)

    extern Rt2dObject *
    Rt2dObjectMTMRotate(Rt2dObject *object, RwReal theta)

    extern RwRGBAReal *
    Rt2dObjectGetColorMultiplier(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectSetColorMultiplier(Rt2dObject *object, RwRGBAReal *multCol)

    extern RwRGBAReal *
    Rt2dObjectGetColorOffset(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectSetColorOffset(Rt2dObject *object, RwRGBAReal *oofsCol)

    RwInt32: "extern" = None
    Rt2dObjectGetObjectType(Rt2dObject *object)

    RwInt32: "extern" = None
    Rt2dObjectGetDepth(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectSetDepth(Rt2dObject *object, RwInt32 depth)

    RwBool: "extern" = None
    Rt2dObjectIsScene(Rt2dObject *object)

    RwBool: "extern" = None
    Rt2dObjectIsShape(Rt2dObject *object)

    RwBool: "extern" = None
    Rt2dObjectIsPickRegion(Rt2dObject *object)

    RwBool: "extern" = None
    Rt2dObjectIsObjectString(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectCopy(Rt2dObject *dst, Rt2dObject *src)

    # in-place dst version, destruction not req
    extern Rt2dObject *
    _rt2dObjectCopy(Rt2dObject *dst, Rt2dObject *src)

    #
    # HIERARCHICAL SCENE FUNCTIONS - SCENE
    extern Rt2dObject *
    Rt2dSceneCreate(void)

    RwBool: "extern" = None
    Rt2dSceneDestroy(Rt2dObject *scene)

    extern Rt2dObject *
    Rt2dSceneLock(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dSceneUnlock(Rt2dObject *object)

    RwInt32: "extern" = None
    Rt2dSceneGetChildCount(Rt2dObject *scene)

    extern Rt2dObject *
    Rt2dSceneGetChildByIndex(Rt2dObject *scene, RwInt32 index)

    RwV2d: "extern" = None
    Rt2dSceneGetCoordFromScreen(Rt2dObject *scene,RwV2d screenCoord )

    extern Rt2dObject *
    Rt2dSceneAddChild(Rt2dObject *scene, Rt2dObject *object)

    # Those are keeped for compatiblity with the present code
    extern Rt2dObject *
    Rt2dSceneGetNewChildScene(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dSceneGetNewChildShape(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dSceneGetNewChildPickRegion(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dSceneGetNewChildObjectString(Rt2dObject *object, const RwChar *text, const RwChar *font)

    extern Rt2dObject *
    Rt2dSceneStreamWrite(Rt2dObject *shape, RwStream *stream)

    RwUInt32: "extern" = None
    Rt2dSceneStreamGetSize(Rt2dObject *scene)

    extern Rt2dObject *
    Rt2dSceneStreamRead(RwStream *stream)

    extern Rt2dObject *
    Rt2dSceneRender(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dSceneForAllChildren(Rt2dObject *scene, Rt2dObjectCallBack callback, void *pData )

    extern Rt2dObject *
    Rt2dSceneSetDepthDirty(Rt2dObject *scene)

    extern Rt2dObject *
    Rt2dSceneUpdateLTM(Rt2dObject *scene)

    #
    # HIERARCHICAL SCENE FUNCTIONS - SHAPE
    extern Rt2dObject *
    Rt2dShapeCreate(void)

    RwBool: "extern" = None
    Rt2dShapeDestroy(Rt2dObject * shape)

    extern Rt2dObject *
    Rt2dShapeAddNode(Rt2dObject *shape, RwUInt32 flag, Rt2dPath *path, Rt2dBrush *brush )

    RwInt32: "extern" = None
    Rt2dShapeGetNodeCount(Rt2dObject *shape)

    extern Rt2dObject *
    Rt2dShapeStreamWrite(Rt2dObject *shape, RwStream *stream)

    RwUInt32: "extern" = None
    Rt2dShapeStreamGetSize(Rt2dObject *shape)

    extern Rt2dObject *
    Rt2dShapeStreamRead(RwStream *stream)

    extern Rt2dObject *
    Rt2dShapeRender(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dShapeMorph(Rt2dObject *result, Rt2dObject *source, Rt2dObject *destination, RwReal alpha)

    extern Rt2dObject *
    Rt2dShapeLock(Rt2dObject * shape)

    extern Rt2dObject *
    Rt2dShapeUnlock(Rt2dObject * shape)

    #
    # HIERARCHICAL SCENE FUNCTIONS - PICK REGION
    extern Rt2dObject *
    Rt2dPickRegionCreate(void)

    RwBool: "extern" = None
    Rt2dPickRegionDestroy(Rt2dObject *pickRegion)

    extern Rt2dPath *
    Rt2dPickRegionGetPath(Rt2dObject *pickRegion)

    RwBool: "extern" = None
    Rt2dPickRegionIsPointIn(Rt2dObject *pickRegion, RwV2d *point)

    extern Rt2dObject *
    Rt2dPickRegionStreamWrite(Rt2dObject *pickRegion, RwStream *stream)

    RwUInt32: "extern" = None
    Rt2dPickRegionStreamGetSize(Rt2dObject *pickRegion)

    extern Rt2dObject *
    Rt2dPickRegionStreamRead(RwStream *stream)

    #
    # HIERARCHICAL SCENE FUNCTIONS - TEXT STRINGS
    extern Rt2dObject *
    Rt2dObjectStringCreate(const RwChar *textString, const RwChar *font)

    RwBool: "extern" = None
    Rt2dObjectStringDestroy(Rt2dObject *object)

    extern Rt2dBrush *
    Rt2dObjectStringGetBrush(Rt2dObject *object)

    extern RwChar *
    Rt2dObjectStringGetText(Rt2dObject *object)

    extern RwChar *
    Rt2dObjectStringGetFont(Rt2dObject *object)

    RwReal: "extern" = None
    Rt2dObjectStringGetHeight(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectStringSetBrush(Rt2dObject *object, Rt2dBrush *)

    extern Rt2dObject *
    Rt2dObjectStringSetText(Rt2dObject *object, const RwChar *text)

    extern Rt2dObject *
    Rt2dObjectStringSetFont(Rt2dObject *object, const RwChar *font)

    extern Rt2dObject *
    Rt2dObjectStringSetHeight(Rt2dObject *object, const RwReal height)

    extern Rt2dObject *
    Rt2dObjectStringStreamRead(RwStream *stream)

    extern Rt2dObject *
    Rt2dObjectStringStreamWrite(Rt2dObject *object, RwStream *stream)

    RwUInt32: "extern" = None
    Rt2dObjectStringStreamGetSize(Rt2dObject *object)

    extern Rt2dObject *
    Rt2dObjectStringRender(Rt2dObject *object)


    #
    # SPI for macros

    RwBool: "extern" = None
    _rt2dCTMPush(RwMatrix *matrix)

    RwBool: "extern" = None
    _rt2dCTMSet(RwMatrix *matrix)

    extern RwMatrix *
    _rt2dCTMGet(void)

    extern RwMatrix *
    _rt2dCTMGetDirect(void)


    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

    extern Rt2dBrush *
    Rt2dBrushSetWidth(Rt2dBrush *brush, RwReal width)
    RwReal: "extern" = None
    Rt2dBrushGetWidth(Rt2dBrush * brush)

    extern RwMatrix *
    Rt2dCTMRead(RwMatrix * result)

    # #endif       /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* RT2D_H */
