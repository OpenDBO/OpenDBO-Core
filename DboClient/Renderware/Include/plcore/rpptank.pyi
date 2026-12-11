# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rpptank.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rpptank.h` (833 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef RPPTANK_H  (preprocessor? i barely know her)
RPPTANK_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# ---- start: ./ptank.h----

#
# \defgroup rpptank RpPTank
# \ingroup particles
#
# PTank Plugin for RenderWare.

# --- Include files ---

import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from rpptank.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Global Types

#
# \ingroup rpptank
# Passed to \ref RpPTankAtomicCreate, these flags specify
# the type and properties held by the particles.
# Some flags are mutually exclusive and should not be mixed.
# The debug version of the library will assert and signal these problems.
class RpPTankDataFlags(IntEnum):
    rpPTANKDFLAGNONE = ((int)0x00000000)
    rpPTANKDFLAGPOSITION = ((int)0x00000001)
    /**<Uses a position per particle*/ = auto()
    rpPTANKDFLAGCOLOR = ((int)0x00000002)
    /**<Uses a color per particle*/ = auto()
    rpPTANKDFLAGSIZE = ((int)0x00000004)
    /**<Uses a size per particle. This flag is ignored if the particle is a matrix.*/ = auto()
    rpPTANKDFLAGMATRIX = ((int)0x00000008)
    /**<Uses a matrix per particle*/ = auto()
    rpPTANKDFLAGNORMAL = ((int)0x00000010)
    /**<Uses a normal per particle*/ = auto()
    rpPTANKDFLAG2DROTATE = ((int)0x00000020)
    /**<Uses a 2D rotation per particle*/ = auto()
    rpPTANKDFLAGVTXCOLOR = ((int)0x00000040)
    /**<Uses a color per Billboard vertex*/ = auto()
    rpPTANKDFLAGVTX2TEXCOORDS = ((int)0x00000080)
    /**<Uses Top-Left and Bottom-Right Texture coordinates*/ = auto()
    rpPTANKDFLAGVTX4TEXCOORDS = ((int)0x00000100)
    /**<Uses a texture UV per vertex*/ = auto()
    # free                               = ((int)0x00000200),
    # free                               = ((int)0x00000400),
    # free                               = ((int)0x00000800),
    # free                               = ((int)0x00001000),
    # free                               = ((int)0x00002000),
    # free                               = ((int)0x00004000),
    rpPTANKDFLAGCNSMATRIX = ((int)0x00008000)
    /**<Uses a constant matrix*/ = auto()
    # free                               = ((int)0x00004000),
    rpPTANKDFLAGCNS2DROTATE = ((int)0x00020000)
    /**<Uses a constant 2D rotation*/ = auto()
    rpPTANKDFLAGCNSVTXCOLOR = ((int)0x00040000)
    /**<Uses a constant color per Billboard vertex*/ = auto()
    rpPTANKDFLAGCNSVTX2TEXCOORDS = ((int)0x00080000)
    /**<Uses constant Top-Left and Bottom-Right Texture coordinates*/ = auto()
    rpPTANKDFLAGCNSVTX4TEXCOORDS = ((int)0x00100000)
    /**<Uses a constant texture UV per vertex*/ = auto()
    # free                               = ((int)0x00200000),
    # free                               = ((int)0x00400000),
    # free                               = ((int)0x00800000),
    rpPTANKDFLAGUSECENTER = ((int)0x01000000)
    /**<The position of the particles are shifted*/ = auto()
    # free                               = ((int)0x04000000),
    # free                               = ((int)0x08000000),
    rpPTANKDFLAGARRAY = ((int)0x10000000)
    /**<Data is organized in an array */ = auto()
    rpPTANKDFLAGSTRUCTURE = ((int)0x20000000)
    /**<Data is organized in a structure */ = auto()

    RPPTANKDATAFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpPTankDataFlags = enum RpPTankDataFlags

rpPTANKDFLAGTHINPARTICLES = (rpPTANKDFLAGPOSITION)
rpPTANKDFLAGFATPARTICLES = ( rpPTANKDFLAGPOSITION | rpPTANKDFLAGSIZE
| rpPTANKDFLAG2DROTATE | rpPTANKDFLAGVTXCOLOR \
| rpPTANKDFLAGVTX4TEXCOORDS)


#
# \ingroup rpptank
# Passed to \ref RpPTankAtomicLock, these flags specify
# the data accessed.
# those flags are mutually exclusive and should not be mixed.
class RpPTankDataLockFlags(IntEnum):
    rpPTANKLFLAGNONE = ((int)0x00000000)
    rpPTANKLFLAGPOSITION = ((int)0x00000001)
    /**<Access the positions buffer*/ = auto()
    rpPTANKLFLAGCOLOR = ((int)0x00000002)
    /**<Access the colors buffer*/ = auto()
    rpPTANKLFLAGSIZE = ((int)0x00000004)
    /**<Access the sizes buffer*/ = auto()
    rpPTANKLFLAGMATRIX = ((int)0x00000008)
    /**<Access the matrixes buffer*/ = auto()
    rpPTANKLFLAGNORMAL = ((int)0x00000010)
    /**<Access the normals buffer*/ = auto()
    rpPTANKLFLAG2DROTATE = ((int)0x00000020)
    /**<Access the 2D rotations buffer*/ = auto()
    rpPTANKLFLAGVTXCOLOR = ((int)0x00000040)
    /**<Access the colors buffer (when using a color per vertex) */ = auto()
    rpPTANKLFLAGVTX2TEXCOORDS = ((int)0x00000080)
    /**<Access the Top-Left and Bottom-Right Texture coordinates buffer*/ = auto()
    rpPTANKLFLAGVTX4TEXCOORDS = ((int)0x00000100)
    /**<Access the texture UVs Buffer (when using a color per vertex)*/ = auto()

    RPPTANKLOCKFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpPTankDataLockFlags = enum RpPTankDataLockFlags


# #if (!defined(DOXYGEN))

#
# \ingroup rpptank
# RpPTankInstanceFlags
class RpPTankInstanceFlags(IntEnum):
    rpPTANKIFLAGNONE = ((int)0x00000000)
    rpPTANKIFLAGPOSITION = ((int)0x00000001)
    /**<Particles position changed*/ = auto()
    rpPTANKIFLAGCOLOR = ((int)0x00000002)
    /**<Particles color changed*/ = auto()
    rpPTANKIFLAGSIZE = ((int)0x00000004)
    /**<Particles size changed*/ = auto()
    rpPTANKIFLAGMATRIX = ((int)0x00000008)
    /**<Particles matrix changed*/ = auto()
    rpPTANKIFLAGNORMAL = ((int)0x00000010)
    /**<Particles normal changed*/ = auto()
    rpPTANKIFLAG2DROTATE = ((int)0x00000020)
    /**<Particles 2D rotation changed*/ = auto()
    rpPTANKIFLAGVTXCOLOR = ((int)0x00000040)
    /**<Vertex color changed*/ = auto()
    rpPTANKIFLAGVTX2TEXCOORDS = ((int)0x00000080)
    /**<Vertex 2 Texture coordinates changed*/ = auto()
    rpPTANKIFLAGVTX4TEXCOORDS = ((int)0x00000100)
    /**<Vertex 4 Texture coordinates changed*/ = auto()
    # free                       = ((int)0x00000200),
    # free                       = ((int)0x00000400),
    # free                       = ((int)0x00000800),
    # free                       = ((int)0x00001000),
    rpPTANKIFLAGCNSCOLOR = ((int)0x00002000)
    /**<Constant color changed*/ = auto()
    rpPTANKIFLAGCNSSIZE = ((int)0x00004000)
    /**<Constant size changed*/ = auto()
    rpPTANKIFLAGCNSMATRIX = ((int)0x00008000)
    /**<Constant matrix changed*/ = auto()
    rpPTANKIFLAGCNSNORMAL = ((int)0x00010000)
    /**<Constant normal changed*/ = auto()
    rpPTANKIFLAGCNS2DROTATE = ((int)0x00020000)
    /**<Constant 2D rotation changed*/ = auto()
    rpPTANKIFLAGCNSVTXCOLOR = ((int)0x00040000)
    /**<Constant vertex color changed*/ = auto()
    rpPTANKIFLAGCNSVTX2TEXCOORDS = ((int)0x00080000)
    /**<Constant vertex 2 Texture coordinates changed*/ = auto()
    rpPTANKIFLAGCNSVTX4TEXCOORDS = ((int)0x00100000)
    /**<Constant vertex 4 Texture coordinates changed*/ = auto()
    # free                       = ((int)0x00200000),
    # free                       = ((int)0x00400000),
    rpPTANKIFLAGACTNUMCHG = ((int)0x00800000)
    /**<Number of active particle changed*/ = auto()
    rpPTANKIFLAGCENTER = ((int)0x01000000)
    /**<Center position changed*/ = auto()
    # free                       = ((int)0x04000000),
    # free                       = ((int)0x08000000),
    rpPTANKIFLAGALPHABLENDING = ((int)0x10000000)
    /**<Internal Use*/ = auto()
    rpPTANKIFLAGALL = ((int)0xFFFFFFFF)

    RPPTANKINSTANCEFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpPTankInstanceFlags = enum RpPTankInstanceFlags

# #endif

#
# \ingroup rpptank
# Passed to \ref RpPTankAtomicLock to specify the type of access needed.
#
# Accessing data using \ref rpPTANKLOCKWRITE will force the PTank object to reinstance
# the rendered data. The instantiation of this data takes place at rendering
# time and is done once per frame.
class RpPTankLockFlags(IntEnum):
    rpPTANKLOCKWRITE = ((int)0x40000000)
    /**<Lock data for writing. */ = auto()
    rpPTANKLOCKREAD = ((int)0x80000000) /**<Lock data for reading. */

RpPTankLockFlags = enum RpPTankLockFlags

RpPTankLockStruct = struct RpPTankLockStruct

#
# \ingroup rpptank
# \struct RpPTankLockStruct
# Returned by \ref RpPTankAtomicLock
@dataclass  # was a struct
class RpPTankLockStruct:
    self.data: "RwUInt8" = None
    /**<Pointer to the locked data. */
    self.stride: "RwInt32" = None
    /**<Stride of the data accessed. */

RpPTankFormatDescriptor = struct RpPTankFormatDescriptor

#
# \ingroup rpptank
# \struct RpPTankFormatDescriptor
# Returned by \ref RpPTankAtomicGetDataFormat
@dataclass  # was a struct
class RpPTankFormatDescriptor:
    self.numClusters: "RwInt32" = None
    /**<Number of clusters */
    self.stride: "RwInt32" = None
    /**<Size of a single structure when using
    * structure organization, 0 otherwise */
    self.dataFlags: "RwInt32" = None
    /**<flags passed to \ref RpPTankAtomicCreate */

# #if (!defined(DOXYGEN))

RpPTankData = struct RpPTankData

@dataclass  # was a struct
class RpPTankData:
    self.data: "void" = None
    /* PI data array
    * in the A form :
        pass  # TODO(snake): port the rest of this
    * Point to the ptrList table
    * in the S form :
        pass  # TODO(snake): port the rest of this
    * point to the structure
    *
    */
    self.clusters = [None] * 9  # was RpPTankLockStruct[9]

    self.userData: "void" = None
    /* void pointer for platform use */

    self.format: "RpPTankFormatDescriptor" = None

    # constant values
    self.srcBlend: "RwUInt32" = None
    self.dstBlend: "RwUInt32" = None
    self.vertexAlphaBlend: "RwBool" = None

    self.cCenter: "RwV2d" = None
    self.cSize: "RwV2d" = None
    self.cRotate: "RwReal" = None
    self.cColor: "RwRGBA" = None
    self.cVtxColor = [None] * 4  # was RwRGBA[4]
    self.cUV = [None] * 4  # was RwTexCoords[4]
    self.cMatrix: "RwMatrix" = None




# data piece size
datasize = [None] * 0  # was RwInt32[]

RPPTANKSIZEPOSITION = 0
RPPTANKSIZEMATRIX = 1
RPPTANKSIZENORMAL = 2
RPPTANKSIZESIZE = 3
RPPTANKSIZECOLOR = 4
RPPTANKSIZEVTXCOLOR = 5
RPPTANKSIZE2DROTATE = 6
RPPTANKSIZEVTX2TEXCOORDS = 7
RPPTANKSIZEVTX4TEXCOORDS = 8


#
# \ingroup rpptank
# \ref RpPTankAllocCallBack
#
# ...
# typedef void *(* RpPTankAllocCallBack)(RpPTankData *ptankGlobal, RwInt32 maxPCount, RwUInt32 dataFlags, RwUInt32 platFlags)

#
# \ingroup rpptank
# \ref RpPTankCreateCallBack
#
# ...
# typedef RwBool (* RpPTankCreateCallBack)(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 maxPCount, RwUInt32 dataFlags, RwUInt32 platFlags)

#
# \ingroup rpptank
# \ref RpPTankInstanceCallBack
# ...
# typedef RwBool (* RpPTankInstanceCallBack)(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)

#
# \ingroup rpptank
# \ref RpPTankRenderCallBack
# ...
# typedef RwBool (* RpPTankRenderCallBack)(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount)

RpPTankCallBacks = struct RpPTankCallBacks

@dataclass  # was a struct
class RpPTankCallBacks:
    self.alloc: "RpPTankAllocCallBack" = None
    self.create: "RpPTankCreateCallBack" = None
    self.instance: "RpPTankInstanceCallBack" = None
    self.render: "RpPTankRenderCallBack" = None

# private typedefs
RpPTANKInstanceSetupData = struct RpPTANKInstanceSetupData

@dataclass  # was a struct
class RpPTANKInstanceSetupData:
    self.instancePositions: "RwBool" = None
    self.instanceUVs: "RwBool" = None
    self.instanceColors: "RwBool" = None
    self.instanceNormals: "RwBool" = None

    self.positionOut: "RpPTankLockStruct" = None
    self.UVOut: "RpPTankLockStruct" = None
    self.colorsOut: "RpPTankLockStruct" = None
    self.normalsOut: "RpPTankLockStruct" = None

    self.right: "RwV3d" = None
    self.up: "RwV3d" = None


# typedef void (* RpPTankGENInstancePosCallback)( RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)

# typedef void (* RpPTankGENInstanceCallback)( RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)

# typedef void (* RpPTankGENInstanceSetupCallback)( RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)

# typedef void (* RpPTankGENInstanceEndingCallback)( RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)

RpPTankAtomicExtPrv = struct RpPTankAtomicExtPrv

@dataclass  # was a struct
class RpPTankAtomicExtPrv:
    self.maxPCount: "RwInt32" = None
    /* max number of particles */
    self.actPCount: "RwInt32" = None
    /* number of actives particles */

    self.isAStructure: "RwBool" = None
    /* is in a structure of array form */
    self.rawdata: "void" = None
    /* unaligned pointer to the PI data */

    # Rendering callback
    self.defaultRenderCB: "RpAtomicCallBackRender" = None

    self.ptankCallBacks: "RpPTankCallBacks" = None

    # Instancing CallBacks
    self.insSetupCB: "RpPTankGENInstanceSetupCallback" = None
    self.insPosCB: "RpPTankGENInstancePosCallback" = None
    self.insUVCB: "RpPTankGENInstanceCallback" = None
    self.insColorsCB: "RpPTankGENInstanceCallback" = None
    self.insNormalsCB: "RpPTankGENInstanceCallback" = None
    self.insEndingCB: "RpPTankGENInstanceEndingCallback" = None

    self.lockFlags: "RwUInt32" = None
    self.instFlags: "RwUInt32" = None
    self.platFlags: "RwUInt32" = None

    self.publicData: "RpPTankData" = None

# --- Plugin API Functions ---

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # private globals
    _rpPTankAtomicDataOffset: "RwInt32" = None
    /* Offset in RpAtomic */

    _rpPTankGlobalsOffset: "RwInt32" = None
    /* Offset in RwEngine */

    # Macro tools
    RPATOMICPTANKPLUGINDATA = lambda atomic: None
    (*RWPLUGINOFFSET(RpPTankAtomicExtPrv *, (atomic), _rpPTankAtomicDataOffset))

    GLOBALPTANKPLUGINDATA = lambda : None
    (*RWPLUGINOFFSET(void *, RwEngineInstance, _rpPTankGlobalsOffset))

    # #endif


    RwBool: "extern" = None
    RpPTankPluginAttach(void)


    #
    # PTank Management API ******************************************************

    extern RpAtomic *
    RpPTankAtomicCreate(RwInt32 maxParticleNum, RwUInt32 dataFlags, RwUInt32 platFlags)

    void: "extern" = None
    RpPTankAtomicDestroy(RpAtomic *ptank)

    RwBool: "extern" = None
    RpAtomicIsPTank(RpAtomic *atomic)

    extern const RpPTankFormatDescriptor *
    RpPTankAtomicGetDataFormat(RpAtomic *atomic)

    #
    # Particles Management API **************************************************

    RpPTankAtomicGetActiveParticlesCountMacro = lambda _atm: None
    (RPATOMICPTANKPLUGINDATA(_atm).actPCount)

    RpPTankAtomicGetMaximumParticlesCountMacro = lambda _atm: None
    (RPATOMICPTANKPLUGINDATA(_atm).maxPCount)

    RpPTankAtomicSetActiveParticlesCountMacro = lambda atm_,cnt_: None
    MACRO_START\
    {\
    RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGACTNUMCHG;\
    RPATOMICPTANKPLUGINDATA(atm_).actPCount = cnt_;\
\
MACRO_STOP

RpPTankAtomicSetTextureMacro = lambda atm_, tex_: None
MACRO_START\
{\
RpMaterialSetTexture(RpGeometryGetMaterial(RpAtomicGetGeometry(atm_),0), tex_);\
\
MACRO_STOP

RpPTankAtomicGetTextureMacro = lambda atm_: None
(RpMaterialGetTexture(RpGeometryGetMaterial(RpAtomicGetGeometry(atm_),0)))

RpPTankAtomicGetMaterialMacro = lambda atm_: None
(RpGeometryGetMaterial(RpAtomicGetGeometry(atm_),0))

RpPTankAtomicSetBlendModesMacro = lambda atm_,src_,dst_: None
MACRO_START\
{\
RPATOMICPTANKPLUGINDATA(atm_).publicData.srcBlend = src_;\
RPATOMICPTANKPLUGINDATA(atm_).publicData.dstBlend = dst_;\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGALPHABLENDING;\
\
MACRO_STOP

RpPTankAtomicGetBlendModesMacro = lambda atm_,src_,dst_: None
MACRO_START\
{\
*src_ =\
(RPATOMICPTANKPLUGINDATA(atm_).publicData.srcBlend);\
*dst_ =\
(RPATOMICPTANKPLUGINDATA(atm_).publicData.dstBlend);\
\
MACRO_STOP

RpPTankAtomicSetVertexAlphaMacro = lambda atm_, vas_: None
MACRO_START\
{\
RPATOMICPTANKPLUGINDATA(atm_).publicData.vertexAlphaBlend = vas_;\
\
MACRO_STOP

RpPTankAtomicGetVertexAlphaMacro = lambda atm_: None
(RPATOMICPTANKPLUGINDATA(atm_).publicData.vertexAlphaBlend)

RpPTankAtomicSetConstantCenterMacro = lambda atm_, ctr_: None
MACRO_START\
{\
RPATOMICPTANKPLUGINDATA(atm_).publicData.cCenter = *ctr_;\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGCENTER;\
\
MACRO_STOP

RpPTankAtomicGetConstantCenterMacro = lambda atm_: None
(&(RPATOMICPTANKPLUGINDATA(atm_).publicData.cCenter))


RpPTankAtomicSetConstantSizeMacro = lambda atm_, size_: None
MACRO_START\
{\
RPATOMICPTANKPLUGINDATA(atm_).publicData.cSize = *size_;\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGCNSSIZE;\
\
MACRO_STOP

RpPTankAtomicGetConstantSizeMacro = lambda atm_: None
(RPATOMICPTANKPLUGINDATA(atm_).publicData.cSize)

RpPTankAtomicSetConstantRotateMacro = lambda atm_, rot_: None
MACRO_START\
{\
RPATOMICPTANKPLUGINDATA(atm_).publicData.cRotate = rot_;\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGCNS2DROTATE;\
\
MACRO_STOP

RpPTankAtomicGetConstantRotateMacro = lambda atm_: None
(RPATOMICPTANKPLUGINDATA(atm_).publicData.cRotate)

RpPTankAtomicSetConstantMatrixMacro = lambda atm_, mtx_: None
MACRO_START\
{\
RwMatrixCopy(&(RPATOMICPTANKPLUGINDATA(atm_).publicData.cMatrix),mtx_);\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGCNSMATRIX;\
\
MACRO_STOP

RpPTankAtomicGetConstantMatrixMacro = lambda atm_: None
(&(RPATOMICPTANKPLUGINDATA(atm_).publicData.cMatrix))

RpPTankAtomicSetConstantColorMacro = lambda atm_, col_: None
MACRO_START\
{\
RPATOMICPTANKPLUGINDATA(atm_).publicData.cColor = *col_;\
if RpGeometryGetMaterial(RpAtomicGetGeometry(atm_),0):
    \
{\
RpMaterialSetColor(\ RpGeometryGetMaterial(RpAtomicGetGeometry(atm_),0),\ RPATOMICPTANKPLUGINDATA(atm_).publicData.cColor);\
\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGCNSCOLOR;\
\
MACRO_STOP

RpPTankAtomicGetConstantColorMacro = lambda atm_: None
(&(RPATOMICPTANKPLUGINDATA(atm_).publicData.cColor))

RpPTankAtomicSetConstantVtxColorMacro = lambda atm_, col_: None
MACRO_START\
{\
memcpy(RPATOMICPTANKPLUGINDATA(atm_).publicData.cVtxColor,\ col_,\ len(RwRGBA)*4);\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGCNSVTXCOLOR;\
\
MACRO_STOP

RpPTankAtomicGetConstantVtxColorMacro = lambda atm_: None
(RPATOMICPTANKPLUGINDATA(atm_).publicData.cVtxColor)

RpPTankAtomicSetConstantVtx2TexCoordsMacro = lambda atm_, uv_: None
MACRO_START\
{\
memcpy(RPATOMICPTANKPLUGINDATA(atm_).publicData.cUV,\ uv_,\ len(RwTexCoords)*2);\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGCNSVTX2TEXCOORDS;\
\
MACRO_STOP

RpPTankAtomicGetConstantVtx2TexCoordsMacro = lambda atm_: None
(RPATOMICPTANKPLUGINDATA(atm_).publicData.cUV)

RpPTankAtomicSetConstantVtx4TexCoordsMacro = lambda atm_, uv_: None
MACRO_START\
{\
memcpy(RPATOMICPTANKPLUGINDATA(atm_).publicData.cUV,\ uv_,\ len(RwTexCoords)*4);\
RPATOMICPTANKPLUGINDATA(atm_).instFlags |= rpPTANKIFLAGCNSVTX4TEXCOORDS;\
\
MACRO_STOP

RpPTankAtomicGetConstantVtx4TexCoordsMacro = lambda atm_: None
(RPATOMICPTANKPLUGINDATA(atm_).publicData.cUV)

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
RwInt32: "extern" = None
def RpPTankAtomicGetActiveParticlesCount(atomic): ...

RwInt32: "extern" = None
def RpPTankAtomicGetMaximumParticlesCount(atomic): ...

void: "extern" = None
def RpPTankAtomicSetActiveParticlesCount(atomic, count): ...

void: "extern" = None
def RpPTankAtomicSetTexture(atomic, texture): ...

extern RwTexture *
def RpPTankAtomicGetTexture(atomic): ...

extern RpAtomic *
def RpPTankAtomicSetMaterial(atomic, material): ...

extern RpMaterial *
def RpPTankAtomicGetMaterial(atomic): ...

void: "extern" = None
def RpPTankAtomicSetBlendModes(atomic, srcBlendMode, dstBlendMode): ...

void: "extern" = None
def RpPTankAtomicGetBlendModes(atomic, srcBlendMode, dstBlendMode): ...

void: "extern" = None
def RpPTankAtomicSetVertexAlpha(atomic, vtxAlphaState): ...

RwBool: "extern" = None
def RpPTankAtomicGetVertexAlpha(atomic): ...

void: "extern" = None
def RpPTankAtomicSetConstantCenter(atomic, center): ...

const RwV2d *
def RpPTankAtomicGetConstantCenter(atomic): ...

void: "extern" = None
def RpPTankAtomicSetConstantSize(atomic, size): ...

extern const RwV2d *
def RpPTankAtomicGetConstantSize(atomic): ...

void: "extern" = None
def RpPTankAtomicSetConstantRotate(atomic, rotate): ...

RwReal: "extern" = None
def RpPTankAtomicGetConstantRotate(atomic): ...

void: "extern" = None
def RpPTankAtomicSetConstantMatrix(atomic, matrix): ...

extern const RwMatrix *
def RpPTankAtomicGetConstantMatrix(atomic): ...

void: "extern" = None
def RpPTankAtomicSetConstantColor(atomic, color): ...

extern const RwRGBA *
def RpPTankAtomicGetConstantColor(atomic): ...

void: "extern" = None
def RpPTankAtomicSetConstantVtxColor(atomic, color): ...

extern const RwRGBA *
def RpPTankAtomicGetConstantVtxColor(atomic): ...

void: "extern" = None
def RpPTankAtomicSetConstantVtx2TexCoords(atomic, UVs): ...

extern const RwTexCoords *
def RpPTankAtomicGetConstantVtx2TexCoords(atomic): ...

void: "extern" = None
def RpPTankAtomicSetConstantVtx4TexCoords(atomic, UVs): ...

extern const RwTexCoords *
def RpPTankAtomicGetConstantVtx4TexCoords(atomic): ...
# #else

RpPTankAtomicGetActiveParticlesCount = lambda atm_: None
def RpPTankAtomicGetActiveParticlesCountMacro(atm_):

    RpPTankAtomicGetMaximumParticlesCount = lambda atm_: None
    def RpPTankAtomicGetMaximumParticlesCountMacro(atm_):

        RpPTankAtomicSetActiveParticlesCount = lambda atm_,cnt_: None
        def RpPTankAtomicSetActiveParticlesCountMacro(atm_, cnt_):


            RpPTankAtomicSetTexture = lambda atm_,tex_: None
            def RpPTankAtomicSetTextureMacro(atm_, tex_):

                RpPTankAtomicGetTexture = lambda atm_: None
                def RpPTankAtomicGetTextureMacro(atm_):

                    extern RpAtomic *
def RpPTankAtomicSetMaterial(atomic, material): ...

RpPTankAtomicGetMaterial = lambda atm_: None
def RpPTankAtomicGetMaterialMacro(atm_):

    RpPTankAtomicSetBlendModes = lambda atm_,src_,dst_: None
    def RpPTankAtomicSetBlendModesMacro(atm_, src_, dst_):

        RpPTankAtomicGetBlendModes = lambda atm_,src_,dst_: None
        def RpPTankAtomicGetBlendModesMacro(atm_, src_, dst_):

            RpPTankAtomicSetVertexAlpha = lambda atm_, vas_: None
            def RpPTankAtomicSetVertexAlphaMacro(atm_, vas_):

                RpPTankAtomicGetVertexAlpha = lambda atm_: None
                def RpPTankAtomicGetVertexAlphaMacro(atm_):

                    RpPTankAtomicSetConstantCenter = lambda atm_, ctr_: None
                    def RpPTankAtomicSetConstantCenterMacro(atm_, ctr_):

                        RpPTankAtomicGetConstantCenter = lambda atm_: None
                        def RpPTankAtomicGetConstantCenterMacro(atm_):

                            RpPTankAtomicSetConstantSize = lambda atm_, size_: None
                            def RpPTankAtomicSetConstantSizeMacro(atm_, size_):

                                RpPTankAtomicGetConstantSize = lambda atm_: None
                                def RpPTankAtomicGetConstantSizeMacro(atm_):

                                    RpPTankAtomicSetConstantRotate = lambda atm_, rot_: None
                                    def RpPTankAtomicSetConstantRotateMacro(atm_, rot_):

                                        RpPTankAtomicGetConstantRotate = lambda atm_: None
                                        def RpPTankAtomicGetConstantRotateMacro(atm_):

                                            RpPTankAtomicSetConstantMatrix = lambda atm_, mtx_: None
                                            def RpPTankAtomicSetConstantMatrixMacro(atm_, mtx_):

                                                RpPTankAtomicGetConstantMatrix = lambda atm_: None
                                                def RpPTankAtomicGetConstantMatrixMacro(atm_):

                                                    RpPTankAtomicSetConstantColor = lambda atm_, col_: None
                                                    def RpPTankAtomicSetConstantColorMacro(atm_, col_):

                                                        RpPTankAtomicGetConstantColor = lambda atm_: None
                                                        def RpPTankAtomicGetConstantColorMacro(atm_):

                                                            RpPTankAtomicSetConstantVtxColor = lambda atm_, _col: None
                                                            def RpPTankAtomicSetConstantVtxColorMacro(atm_, _col):

                                                                RpPTankAtomicGetConstantVtxColor = lambda atm_: None
                                                                def RpPTankAtomicGetConstantVtxColorMacro(atm_):

                                                                    RpPTankAtomicSetConstantVtx2TexCoords = lambda atm_, uv_: None
                                                                    def RpPTankAtomicSetConstantVtx2TexCoordsMacro(atm_, uv_):

                                                                        RpPTankAtomicGetConstantVtx2TexCoords = lambda atm_: None
                                                                        RpPTankAtomicGetConstantVtx2TexCoordsMacro(atm_)\

RpPTankAtomicSetConstantVtx4TexCoords = lambda atm_, uv_: None
def RpPTankAtomicSetConstantVtx4TexCoordsMacro(atm_, uv_):

    RpPTankAtomicGetConstantVtx4TexCoords = lambda atm_: None
    def RpPTankAtomicGetConstantVtx4TexCoordsMacro(atm_):

        # #endif

        #
        # Data access API ***********************************************************

        RwBool: "extern" = None
def RpPTankAtomicLock(atomic, dst, dataFlags, lockFlag): ...

extern void *
def RpPTankAtomicLockByIndex(atomic, idx, dataFlags, lockFlag): ...

extern RpAtomic *
def RpPTankAtomicUnlock(atomic): ...


#
# Stealth functions *********************************************************
RpAtomic*
_rpPTankAtomicCreateCustom(RwInt32 maxParticleNum, RwUInt32 dataFlags, RwUInt32 platFlags, RpPTankCallBacks *callbacks)

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# ---- end: ./ptank.h----

# ---- start: c:/RW/Graphics/rwsdk/plugin/ptank/d3d9/ptankplatform.h----

#
# \defgroup rpptankd3d9 D3D9
# \ingroup rpptank
#
# D3D9 specific documentation.

#
# \ingroup rpptankd3d9
# \par D3D9 specific data flags
#
# <ul>
# <li> rpPTANKD3D9FLAGSUSEPOINTSPRITES selects the D3D9 optimized pipeline. At the
# moment, this pipeline use point sprites when the hardware supports them,
# which don't allow use of all the PTank flags. Only the following flags are
# supported when using the D3D9 optimized pipes:
#
# <ul>
# <li> rpPTANKDFLAGPOSITION
# <li> rpPTANKDFLAGNORMAL
# <li> rpPTANKDFLAGSIZE (if the hardware supports the D3DFVF_PSIZE vertex format flag)
# <li> rpPTANKDFLAGCOLOR
# <li> rpPTANKDFLAGUSECENTER
# <li> rpPTANKDFLAGCNSVTX2TEXCOORDS
# <li> rpPTANKDFLAGARRAY
# <li> rpPTANKDFLAGSTRUCTURE
# </ul>
#
# The texture coordinates are generated by the hardware and can't be specified,
# but rpPTANKDFLAGCNSVTX2TEXCOORDS need to be used tp specify that the point sprites
# are textured.
# </ul>
#
# If the hardware does not support point sprites, the default pipeline is used
# instead.
#

class RpPTankD3D9Flags(IntEnum):
    rpPTANKD3D9FLAGSUSEPOINTSPRITES = 0x00000001

    rpPTANKD3D9FLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpPTankD3D9Flags = enum RpPTankD3D9Flags

# ---- end: c:/RW/Graphics/rwsdk/plugin/ptank/d3d9/ptankplatform.h----

# #endif /* RPPTANK_H */
