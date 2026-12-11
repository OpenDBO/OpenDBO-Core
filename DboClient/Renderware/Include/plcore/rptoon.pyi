# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rptoon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rptoon.h` (828 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RPTOON_H  (preprocessor? i barely know her)
RPTOON_H = True

#
# \defgroup rptoon RpToon
# \ingroup fxpack
#
# Toon Plugin for RenderWare.

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# ---- start: ./toonink.h----
#
# \ingroup rptoon
# \struct RpToonInk
#
# Attributes describing how to draw the edges of toon objects are stored here.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonInk = struct RpToonInk

#
# \ingroup rptoon
# \struct RpToonInkDictionary
#
# Collections of RpToonInks can be stored here and searched
# for by name.  Behavior and functionality is similar to that
# of \ref RwTexDictionary.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonInkDictionary = struct RpToonInkDictionary

rpToonInkID = struct rpToonInkID
#
# Function Pointers
#
# \ingroup rptooninkdictionary
# \ref RpToonInkCallBack
# represents the function called from \ref RpToonInkDictionaryForAllInks
# for all inks in a given paint dictionary. This function should
# return the current ink to indicate success. The callback may return
# NULL to terminate further callbacks on the ink dictionary.
#
# \param  ink   Pointer to the current ink.
#
# \param  data   User-defined data pointer.
#
# \return Pointer to the current ink or NULL
#
# \see RpToonInkDictionaryForAllInks
# typedef RpToonInk * (RpToonInkCallBack)(RpToonInk *ink, void *data)

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpToonInkID:
    self.name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

struct RpToonInk /* groups of edges point to one - per material? per atomic? */
    refCount: "RwInt32" = None

    # ---------- persistent stuff that's streamed --------------------------------

    name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

    overallThickness: "RwReal" = None
    /**/
    color: "RwRGBA" = None

    perspectiveScale: "RwReal" = None
    /* vertices at front of object are scaled by perspectiveScale, back by 1 */

    farScale: "RwReal" = None
    /* as bound sphere center approaches far clip, it's scaled by farScale */

    #
    # Other interesting features might be textures, exterior color,
    # blending modes, stroke based properties...

    # ---------- temporaries used during the rendering process -------------------

    # stores factored coefficients for perspective scale effect
    RwReal perspectiveScale_a, perspectiveScale_b, perspectiveScale_zMin

    farScale_factor: "RwReal" = None
    farScale_creasefactor: "RwReal" = None
# #endif /* (!defined(DOXYGEN)) */
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    #
    # Function prototypes
    # INK
    # Create & Destroy
    extern RpToonInk *RpToonInkCreate(void)
    extern void RpToonInkDestroy(RpToonInk *ink)

    # Add ref
    extern void RpToonInkAddRef(RpToonInk *ink)

    # Read & Write
    extern RpToonInk *RpToonInkStreamRead(RwStream *stream)
    extern const RpToonInk *RpToonInkStreamWrite(const RpToonInk *ink, RwStream *stream)

    # Get & Set Thickness
    extern RwReal RpToonInkGetOverallThickness(const RpToonInk *ink)
    extern void RpToonInkSetOverallThickness(RpToonInk *ink, RwReal thickness)

    # Get & Set Color
    extern RwRGBA RpToonInkGetColor(const RpToonInk *ink)
    extern void RpToonInkSetColor(RpToonInk *ink, RwRGBA color)

    # Get & Set Name
    extern const RwChar *RpToonInkGetName(const RpToonInk *ink)
    extern void RpToonInkSetName(RpToonInk *ink, const RwChar *name)

    # Get & Set Perspective Scale
    extern RwReal RpToonInkGetPerspectiveScale(const RpToonInk *ink)
    extern void RpToonInkSetPerspectiveScale(RpToonInk *ink, RwReal perspectiveScale)

    # Get & Set Far Scale
    extern RwReal RpToonInkGetFarScale(const RpToonInk *ink)
    extern void RpToonInkSetFarScale(RpToonInk *ink, RwReal farScale)

    # INK DICTIONARY
    # Create & Destroy
    extern RpToonInkDictionary *RpToonInkDictionaryCreate(void)
    extern void RpToonInkDictionaryDestroy(RpToonInkDictionary *inkDictionary)

    # Add & Remove Ink
    extern RpToonInkDictionary *
    RpToonInkDictionaryAddInk(RpToonInkDictionary *inkDictionary, RpToonInk *ink)
    void: "extern" = None
    RpToonInkDictionaryRemoveInk(RpToonInkDictionary *inkDictionary, RpToonInk *ink)

    # Find Named
    extern RpToonInk *
    RpToonInkDictionaryFindNamedInk(const RpToonInkDictionary *inkDictionary, const RwChar *name)

    # For all Inks
    void: "extern" = None
    RpToonInkDictionaryForAllInks(const RpToonInkDictionary *inkDictionary, RpToonInkCallBack *inkCB, void *data)

    # Read & Write
    extern RpToonInkDictionary *
    RpToonInkDictionaryStreamRead(RwStream *stream)
    extern const RpToonInkDictionary *
    RpToonInkDictionaryStreamWrite(const RpToonInkDictionary *inkDictionary, RwStream *stream)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# ---- end: ./toonink.h----
# ---- start: ./toonpaint.h----
#
# Enums
#
# \ingroup rptoonpaint
# \ref RpToonPaintType defines the different ways a toon paint can
# be rendered. Once a paint has been created, it's type can be changed
# with \ref RpToonPaintSetType and queried with \ref RpToonPaintGetType.
class RpToonPaintType(IntEnum):
    RPTOON_PAINTTYPE_FLAT = 0
    /**<Flat shading = auto()
    material and texture color is fully bright */ = auto()
    RPTOON_PAINTTYPE_TOONSHADE = auto()
    /**<Toon shading = auto()
    material and texture color blended against shading texture */ = auto()
    RPTOON_PAINTTYPE_COUNT = auto()
    /**<Count of paint types */ = auto()
    RPTOON_PAINTTYPE_FORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# Typedef Enums
RpToonPaintType = enum RpToonPaintType

#
# Typedef Structs
rpToonPaintID = struct rpToonPaintID

#
# \ingroup rptoon
# \struct RpToonPaint
#
# Attributes describing how to draw the fill/shading
# of toon objects are stored here.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonPaint = struct RpToonPaint

#
# \ingroup rptoon
# \struct RpToonPaintDictionary
#
# Collections of RpToonPaints can be stored here and searched
# for by name.  Behavior and functionality is similar to that
# of \ref RwTexDictionary.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonPaintDictionary = struct RpToonPaintDictionary

#
# Function Pointers
#
# \ingroup rptoonpaintdictionary
# \ref RpToonPaintCallBack
# represents the function called from \ref RpToonPaintDictionaryForAllPaints
# for all paints in a given paint dictionary. This function should
# return the current paint to indicate success. The callback may return
# NULL to terminate further callbacks on the paint dictionary.
#
# \param  paint   Pointer to the current texture.
#
# \param  data   User-defined data pointer.
#
# \return Pointer to the current paint or NULL
#
# \see RpToonPaintDictionaryForAllPaints
# typedef RpToonPaint * (RpToonPaintCallBack)(RpToonPaint *paint, void *data)

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpToonPaintID:
    self.name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

struct RpToonPaint /* groups of triangles point to one. Store per material? per atomic? per light??? */
    refCount: "RwInt32" = None

    type: "RpToonPaintType" = None

    name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

    # texture gradient - diffuse
    gradient: "RwTexture" = None

    #
    # Other interesting features might be specular reflection, god knows what...
    # keep an open mind.
# #endif /* (!defined(DOXYGEN)) */
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    #
    # Function prototypes
    # PAINT
    # Create & Destroy
    extern RpToonPaint * RpToonPaintCreate(void)
    extern void RpToonPaintDestroy(RpToonPaint *paint)

    # Add ref
    extern void RpToonPaintAddRef(RpToonPaint *paint)

    # Get & Set Type
    extern RpToonPaintType RpToonPaintGetType(const RpToonPaint *paint)
    extern void RpToonPaintSetType(RpToonPaint *paint, RpToonPaintType type)

    # Get & Set Name
    extern const RwChar *RpToonPaintGetName(const RpToonPaint *paint)
    extern void RpToonPaintSetName(RpToonPaint *paint, const RwChar *name)

    # Get & Set Gradient Texture
    extern RwTexture *RpToonPaintGetGradientTexture(const RpToonPaint *paint)
    extern void RpToonPaintSetGradientTexture(RpToonPaint *paint, RwTexture *texture)

    # Read & Write
    extern RpToonPaint *RpToonPaintStreamRead(RwStream *stream)
    extern const RpToonPaint *RpToonPaintStreamWrite(const RpToonPaint *paint, RwStream *stream)


    # PAINT DICTIONARY
    # Create & Destroy
    extern RpToonPaintDictionary *RpToonPaintDictionaryCreate(void)
    extern void RpToonPaintDictionaryDestroy(RpToonPaintDictionary *paintDictionary)

    # Add & Remove Paint
    extern RpToonPaintDictionary *
    RpToonPaintDictionaryAddPaint(RpToonPaintDictionary *paintDictionary, RpToonPaint *paint)
    void: "extern" = None
    RpToonPaintDictionaryRemovePaint(RpToonPaintDictionary *paintDictionary, RpToonPaint *paint)

    # Find named
    extern RpToonPaint *
    RpToonPaintDictionaryFindNamedPaint(const RpToonPaintDictionary *paintDictionary, const RwChar *name)

    # For all Paints
    void: "extern" = None
    RpToonPaintDictionaryForAllPaints(const RpToonPaintDictionary *paintDictionary, RpToonPaintCallBack *paintCB, void *data)

    # Read & Write
    extern RpToonPaintDictionary *
    RpToonPaintDictionaryStreamRead(RwStream *stream)
    extern const RpToonPaintDictionary *
    RpToonPaintDictionaryStreamWrite(const RpToonPaintDictionary *paintDictionary, RwStream *stream)
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# ---- end: ./toonpaint.h----
# ---- start: ./toonmaterial.h----
#
# Defines
RPTOONMATERIALGETDATA = lambda materialInstance: None
((RpToonMaterial **) \ ((materialInstance) + \ _rpToonGlobals.materialOffset))

RPTOONMATERIALGETCONSTDATA = lambda materialInstance: None
((const RpToonMaterial * const *) \ ((materialInstance) + \ _rpToonGlobals.materialOffset))

#
# Enums

#
# Typedef Enums

#
# Typedef Structs
#
# \ingroup rptoonmaterial
# \struct RpToonMaterial
#
# RpToon keeps a \ref RpToonPaint name here to identify paints associated with a material
# for streaming.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonMaterial = struct RpToonMaterial

#
# Function Pointers

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpToonMaterial:
    self.overrideGeometryPaint: "RwBool" = None
    self.paintName = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    self.paint: "RpToonPaint" = None
    self.silhouetteInkID: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    #
    # Global Variables

    #
    # Function prototypes
    extern RpToonMaterial *RpToonMaterialCreate(void)
    extern void RpToonMaterialDestroy(RpToonMaterial *mat)

    extern void RpToonMaterialSetPaintID(RpMaterial *mat, const RwChar *name)
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# ---- end: ./toonmaterial.h----
# ---- start: ./toongeo.h----
#
# Defines
RPTOONGEOMETRYGETDATA = lambda geometryInstance: None
((RpToonGeo **) \ ((geometryInstance) + \ _rpToonGlobals.geometryOffset))

RPTOONGEOMETRYGETCONSTDATA = lambda geometryInstance: None
((const RpToonGeo * const *) \ ((geometryInstance) + \ _rpToonGlobals.geometryOffset))

RPTOONSECTORGETDATA = lambda geometryInstance: None
((RpToonGeo **) \ ((geometryInstance) + \ _rpToonGlobals.sectorOffset))

RPTOONSECTORGETCONSTDATA = lambda geometryInstance: None
((const RpToonGeo * const *) \ ((geometryInstance) + \ _rpToonGlobals.sectorOffset))

RPTOONEDGE_NONEIGHBOURFACE = ((RwUInt16)0xffff)
noNextEdge = ((RwUInt16)0xffff)

#
# Enums
#
# \ingroup rptoongeo
# \ref RpToonInkType
#
# Describes how an \ref RpToonInk is interpreted by an \ref RpToonEdge.
#
class RpToonInkType(IntEnum):
    RPTOON_INKTYPE_SILHOUETTE = 0
    /**< Edge will use this ink only when it is a silhouette edge */ = auto()
    RPTOON_INKTYPE_CREASE = auto()
    /**< Edge will become a crease edge and use this ink */ = auto()
    RPTOON_INKTYPE_FORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# Typedefs
#
# UInt16 are ever so slightly faster (less cache thrashing I guess) and save quite a bit of space.
# However this limits us to 65535 edges, so roughly (num triangles + num vertices) must be less than that.
rpToonEdgeIndex = RwUInt16
rpToonVertexIndex = RwUInt16
rpToonFaceIndex = RwUInt16
rpToonGeoInkIndex = RwUInt8

#
# Typedef Enums
RpToonInkType = enum RpToonInkType

#
# Typedef Structs
rpToonEdgeInkID = struct rpToonEdgeInkID

#
# \ingroup rptoongeo
# \struct RpToonEdge
#
# Describes a toon edge.
#
RpToonEdge = struct RpToonEdge

rpToonTriangle = struct rpToonTriangle

#
# \ingroup rptoon
# \struct RpToonGeo
#
# Geometry attributes required for toon rendering
# (edges, connectivity information, etc) are stored here.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonGeo = struct RpToonGeo

#
# Function Pointers
#
# \ingroup rptoongeo
# \ref RpToonGeoForAllInkIDsCallBack
# represents the function called from \ref RpToonGeoForAllInkIDs
# for all ink IDs in a given \ref RpToonGeo. This function should
# return the current ink ID to indicate success. The callback may return
# NULL to terminate further callbacks on the \ref RpToonGeo.
#
# \param  inkId  The inks name.
#
# \param  data   User-defined data pointer.
#
# \return Pointer to the current inkId or NULL
#
# \see RpToonGeoForAllInkIDs
# typedef const char *(RpToonGeoForAllInkIDsCallBack)(const char *inkId, void *data)

#
# \ingroup rptoongeo
# \ref RpToonGeoForAllPaintIDs
# represents the function called from \ref RpToonGeoForAllPaintIDs
# for all paint IDs in a given \ref RpToonGeo. This function should
# return the current paint ID to indicate success. The callback may return
# NULL to terminate further callbacks on the \ref RpToonGeo.
#
# \param  paintId  The paints name.
#
# \param  data   User-defined data pointer.
#
# \return Pointer to the current paintId or NULL
#
# \see RpToonGeoForAllPaintIDs
# typedef const char *(RpToonGeoForAllPaintIDsCallBack)(const char *paintId, void *data)

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpToonEdgeInkID:
    self.inkId = [None] * 2  # was rpToonGeoInkIndex[2]
# #endif /* (!defined(DOXYGEN)) */

@dataclass  # was a struct
class RpToonEdge:
    self.v = [None] * 2  # was RwUInt16[2]
    /**< index of vertex end points */
    self.face = [None] * 2  # was RwUInt16[2]
    /**< index of faces straddled, RPTOONEDGE_NONEIGHBOURFACE if one is missing */
    RwUInt16 edgefv[2][2]
    /**< Internal use */

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpToonTriangle:
    self.vertIndex = [None] * 3  # was rpToonVertexIndex[3]
    /* vertex indices */

#
# Extend geometries to hold info for silhoutte determination/tracking
# (face normals, edge connectivity, previous silhoutte) vertex weighting for
# lines user defined edges associations of inks to edges.
@dataclass  # was a struct
class RpToonGeo:
    # Summary of data from world sector/geometry so we don't need two sets of code to deal with it...
    self.numVerts: "RwInt32" = None
    self.numTriangles: "RwInt32" = None
    self.triangles: "rpToonTriangle" = None
    /* might be able to ditch self if we fixed rp world sector or did a nasty hack */

    # object this thing came from so we can find materials easily
    self.parentGeometry: "RpGeometry" = None
    self.parentWorldSector: "RpWorldSector" = None

    # stored render callbacks for chaining
    self.defAtomicRenderCallback: "RpAtomicCallBackRender" = None
    self.defSectorRenderCallback: "RpWorldSectorCallBackRender" = None

    #
    # Evil hackery to allow D3D8 (and others perhaps?) to pick up skinned vertex positions for line drawing
    # Set to TRUE by skintoon.lib pipeline attach, left FALSE by default.
    self.isSkinned: "RwBool" = None

    #
    # i.e. face normals will need to be recomputed since someone's messed with them and they're letting us know.
    # Seems kind of dorky but I can't really think of a better way right now...
    self.vertexPositionsDirty: "RwBool" = None

    # count of unique edges determine from mesh
    self.numEdges: "RwInt32" = None

    # count of hard edges (determined from smoothing groups or user assigned)
    self.numCreaseEdges: "RwInt32" = None

    #
    # Edge connectivity data used by exporters & generic renderer
    # All crease edges are stored at the front of the array so we can find them easily
    # and check whether an edge is a crease edge or not without storing extra flags
    self.edges: "RpToonEdge" = None

    # one weight for each vertex in model to affect thickness of lines crossing it
    self.vertexThicknesses: "RwReal" = None

    # map ink names used on edges in this geometry to ink IDs (and Inks) - this bit's streamed
    self.inkIDCount: "RwInt32" = None
    self.inkIDList: "rpToonInkID" = None

    # instances of inks matched to inkIDList above
    self.inks: "RpToonInk" = None

    # Ink IDs for each edge in geometry - streamed
    self.edgeInkIDs: "rpToonEdgeInkID" = None

    # so we can scream at exporter if it messes around with edges without optimizing them after
    self.edgeInkIDsOptimized: "RwBool" = None

    # name of paint to use for whole object if materials don't specify otherwise - this is streamed
    self.defaultPaintID: "rpToonPaintID" = None

    # instance of paint
    self.paint: "RpToonPaint" = None

    #
    # rpToonGeoPlatformData platformData;

    # generic edge renderer stuff, should be removed for other platforms

    # store these for checking front/back facing silhoutte edge test
    self.faceNormals: "RwV3d" = None

    #
    # store these for direction to extrude silhoutte edges along,
    # can look nicer than ordinary vertex normals
    self.extrusionVertexNormals: "RwV3d" = None
# #endif /* (!defined(DOXYGEN)) */
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    #
    # Function prototypes
    extern RpToonGeo *_rpToonGeoInit(RwInt32 numVerts, RwInt32 numTriangles)
    # INK
    # Get & Set Silhouette Ink
    extern RpToonInk *RpToonGeoGetSilhouetteInk(const RpToonGeo *toonGeo)
    extern void RpToonGeoSetSilhouetteInk(RpToonGeo *toonGeo, RpToonInk *ink)

    # Get & Set Crease Ink
    extern RpToonInk *RpToonGeoGetCreaseInk(const RpToonGeo *toonGeo)
    extern void RpToonGeoSetCreaseInk(RpToonGeo *toonGeo, RpToonInk *ink)

    # For all Ink IDs
    void: "extern" = None
    RpToonGeoForAllInkIDs(const RpToonGeo *toonGeo, RpToonGeoForAllInkIDsCallBack *forAllInkIDsCallBack, void *data)

    # Apply Inks in Ink dictionary
    void: "extern" = None
    RpToonGeoApplyInksInInkDictionary(RpToonGeo *toonGeo, const RpToonInkDictionary *inkDictionary)



    # PAINT
    # Get & Set Paint
    extern RpToonPaint *
    RpToonGeoGetPaint(RpToonGeo *toonGeo)
    void: "extern" = None
    RpToonGeoSetPaint(RpToonGeo *toonGeo, RpToonPaint *paint)

    # For all Paint IDs
    extern void RpToonGeoForAllPaintIDs(const RpToonGeo *toonGeo, RpToonGeoForAllPaintIDsCallBack *forAllPaintIDsCallBack, void *data)

    # Apply Paints in Paint dictionary
    void: "extern" = None
    RpToonGeoApplyPaintsInPaintDictionary(RpToonGeo *toonGeo, const RpToonPaintDictionary *paintDictionary)

    void: "extern" = None
    RpToonGeoNotifyVertexPositionsDirty(RpToonGeo *toonGeo)

    # 
    # Get Vertex Thinkness
    extern const RwReal *
    RpToonGeoGetVertexThicknesses(RpToonGeo *toonGeo)

    # Lock & Unlock Vertex Thickness
    extern RwReal *RpToonGeoLockVertexThicknesses(RpToonGeo *toonGeo)
    extern void RpToonGeoUnlockVertexThicknesses(RpToonGeo *toonGeo)
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# ---- end: ./toongeo.h----
# ---- start: ./toon.h----
#
# Enums
class RpToonType(IntEnum):
    rpNATOONTYPE = 0
    rpTOONTYPEGENERIC = 1
    # rpTOONTYPESKIN      = 2,
    rpTOONTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# Typedef Enums
RpToonType = enum RpToonType

#
# Typedef Structs
ToonGlobals = struct ToonGlobals

#
# Function Pointers

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class ToonGlobals:
    # Offsets
    self.engineOffset: "RwInt32" = None
    self.atomicOffset: "RwInt32" = None
    self.geometryOffset: "RwInt32" = None
    self.sectorOffset: "RwInt32" = None
    self.materialOffset: "RwInt32" = None

    # Plugin data
    self.freeList: "RwFreeList" = None
    self.module: "RwModuleInfo" = None

    # Platform global data
# #endif /* (!defined(DOXYGEN)) */
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    #
    # Global Variables
    _rpToonGlobals: "ToonGlobals" = None

    #
    # Function prototypes
    # Z bias
    extern void RpToonSetCreaseZBias(RwReal zBias)
    extern RwReal RpToonGetCreaseZBias(void)

    # Create
    extern RpToonGeo *
    RpToonGeometryCreateToonGeo(RpGeometry *geometry, RwBool generateCreaseEdgesFromSmoothingGroups)
    RpToonGeo *
    RpToonWorldSectorCreateToonGeo(RpWorldSector *sector, RwBool generateCreaseEdgesFromSmoothingGroups)

    # Enable
    RwBool: "extern" = None
    RpToonAtomicEnable(RpAtomic *atomic)
    RwBool: "extern" = None
    RpToonWorldSectorEnable(RpWorldSector *sector)

    # Get
    extern RpToonGeo *
    RpToonGeometryGetToonGeo(RpGeometry *geometry)
    extern RpToonGeo *
    RpToonWorldSectorGetToonGeo(RpWorldSector *sector)

    # Plugin
    RwBool: "extern" = None
    RpToonPluginAttach(void)
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# ---- end: ./toon.h----

# Platform specific
# ---- start: c:/RW/Graphics/rwsdk/plugin/toon/d3d9/toonplatform.h----
# #ifndef TOONPLATFORM_H
TOONPLATFORM_H = True
#
# Function prototypes

# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */

    extern RpAtomic *
    RpD3D9ToonFastSilhouetteAtomicRenderCallback(RpAtomic *atomic)

    extern RpWorldSector *
    RpD3D9ToonFastSilhouetteWorldSectorRenderCallback(RpWorldSector *sector)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# #endif /* TOONPLATFORM_H */
# ---- end: c:/RW/Graphics/rwsdk/plugin/toon/d3d9/toonplatform.h----

# #endif /* RPTOON_H */
