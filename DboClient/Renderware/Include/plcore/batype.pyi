# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/batype.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/batype.h` (418 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : batype.h                                                      *
# *
# Purpose : Generic type handling                                         *
# *

# #ifndef RWTYPE_H  (preprocessor? i barely know her)
RWTYPE_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)

# RWPUBLIC
#
# Defines

#
# Object Types - these are used in the binary object
# representations and in the debug library. They must
# be unique.  They are the old system.

rwID_DATABASE = 0x64617462 /* datb */

MAKECHUNKID = lambda vendorID, chunkID: (((vendorID & 0xFFFFFF) << 8) | (chunkID & 0xFF))
GETOBJECTID = lambda chunkID: (chunkID & 0xFF)
GETVENDORID = lambda chunkID: ((chunkID >> 8) & 0xFFFFFF)

#
# These are the vendor IDs.  A customer must reserve a vendor ID in order
# to be able to write toolkits (this prevents clashes between toolkits).
# We reserve some for our own use as shown below.  These are all 24 bit.
#
# IMPORTANT NOTE: DO NOT UNDER ANY CIRCUMSTANCES CHANGE THESE VALUES. IF
# YOU ARE ADDING A NEW ONE, APPEND IT!
#
# They must all be unique.

class RwPluginVendor(IntEnum):
    rwVENDORID_CORE = 0x000000
    rwVENDORID_CRITERIONTK = 0x000001
    rwVENDORID_REDLINERACER = 0x000002
    rwVENDORID_CSLRD = 0x000003
    rwVENDORID_CRITERIONINT = 0x000004
    rwVENDORID_CRITERIONWORLD = 0x000005
    rwVENDORID_BETA = 0x000006
    rwVENDORID_CRITERIONRM = 0x000007
    rwVENDORID_CRITERIONRWA = 0x000008
    /* RenderWare Audio */ = auto()
    rwVENDORID_CRITERIONRWP = 0x000009
    /* RenderWare Physics */ = auto()
    rwPLUGINVENDORFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwPluginVendor = enum RwPluginVendor

#
# These are the core objects (8 bit IDs).  They must all be unique.
# We can get away without using the MAKECHUNKID macro because the
# vendor ID in all cases will be zero (rwVENDORID_CORE).
#
# IMPORTANT NOTE: DO NOT UNDER ANY CIRCUMSTANCES CHANGE THESE VALUES. IF
# YOU ARE ADDING A NEW ONE, APPEND IT!

# These are the internal ones.  Because the core ID is 0, we can get away without
# using the MAKECHUNKID macro for the CORE chunks.

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwstream
# \ref RwCorePluginID
#
# A chunk is a block of binary stream data containing objects. These objects
# are referenced using object IDs which are listed below. Before an object
# stream is read, a chunk needs to be obtained containing the object ID.
# These IDs are used with the function \ref RwStreamFindChunk.
#
# To write a chunk into a stream \ref RwStreamWriteChunkHeader is used
# with one of the following object IDs.
#
# \note \ref rt2d and \ref rt2danim use different object IDs. These
# are listed in \ref rt2dobjectids and \ref rt2danimobjectids.
#
# \see RwStreamFindChunk
# \see RwStreamWriteChunkHeader
class RwCorePluginID(IntEnum):
    rwID_NAOBJECT = MAKECHUNKID(rwVENDORID_CORE
    0x00) = auto()
    rwID_STRUCT = MAKECHUNKID(rwVENDORID_CORE
    0x01) = auto()
    rwID_STRING = MAKECHUNKID(rwVENDORID_CORE
    0x02) = auto()
    rwID_EXTENSION = MAKECHUNKID(rwVENDORID_CORE
    0x03) = auto()

    rwID_CAMERA = MAKECHUNKID(rwVENDORID_CORE
    0x05) = auto()
    # < RwCamera chunk. See \ref RwCameraStreamRead

    rwID_TEXTURE = MAKECHUNKID(rwVENDORID_CORE
    0x06) = auto()
    # < RwTexture chunk. See \ref RwTextureStreamRead

    rwID_MATERIAL = MAKECHUNKID(rwVENDORID_CORE
    0x07) = auto()
    # < RpMaterial chunk. See \ref RpMaterialStreamRead.

    rwID_MATLIST = MAKECHUNKID(rwVENDORID_CORE
    0x08) = auto()
    rwID_ATOMICSECT = MAKECHUNKID(rwVENDORID_CORE
    0x09) = auto()
    rwID_PLANESECT = MAKECHUNKID(rwVENDORID_CORE
    0x0A) = auto()

    rwID_WORLD = MAKECHUNKID(rwVENDORID_CORE
    0x0B) = auto()
    # < RpWorld chunk. See \ref RpWorldStreamRead.

    rwID_SPLINE = MAKECHUNKID(rwVENDORID_CORE
    0x0C) = auto()
    # < RpSpline chunk. See \ref RpSplineStreamRead

    rwID_MATRIX = MAKECHUNKID(rwVENDORID_CORE
    0x0D) = auto()
    # < RwMatrix chunk. See \ref RwMatrixStreamRead

    rwID_FRAMELIST = MAKECHUNKID(rwVENDORID_CORE
    0x0E) = auto()

    rwID_GEOMETRY = MAKECHUNKID(rwVENDORID_CORE
    0x0F) = auto()
    # < RpGeometry chunk. See \ref RpGeometryStreamRead.

    rwID_CLUMP = MAKECHUNKID(rwVENDORID_CORE
    0x10) = auto()
    # < RpClump chunk. See \ref RpClumpStreamRead.

    rwID_LIGHT = MAKECHUNKID(rwVENDORID_CORE
    0x12) = auto()
    # < RpLight chunk. See \ref RpLightStreamRead.

    rwID_UNICODESTRING = MAKECHUNKID(rwVENDORID_CORE
    0x13) = auto()

    rwID_ATOMIC = MAKECHUNKID(rwVENDORID_CORE
    0x14) = auto()
    # < RpAtomic chunk. See \ref RpAtomicStreamRead

    rwID_TEXTURENATIVE = MAKECHUNKID(rwVENDORID_CORE
    0x15) = auto()

    rwID_TEXDICTIONARY = MAKECHUNKID(rwVENDORID_CORE
    0x16) = auto()
    # < RwTexDictionary - platform specific texture dictionary.
    # See \ref RwTexDictionaryStreamRead.

    rwID_ANIMDATABASE = MAKECHUNKID(rwVENDORID_CORE
    0x17) = auto()

    rwID_IMAGE = MAKECHUNKID(rwVENDORID_CORE
    0x18) = auto()
    # < RwImage chunk. See \ref RwImageStreamRead

    rwID_SKINANIMATION = MAKECHUNKID(rwVENDORID_CORE
    0x19) = auto()
    rwID_GEOMETRYLIST = MAKECHUNKID(rwVENDORID_CORE
    0x1A) = auto()

    rwID_ANIMANIMATION = MAKECHUNKID(rwVENDORID_CORE
    0x1B) = auto()
    # < RtAnimAnimation chunk. See \ref RtAnimAnimationStreamRead.
    rwID_HANIMANIMATION = MAKECHUNKID(rwVENDORID_CORE
    0x1B) = auto()
    # < RtAnimAnimation chunk. For backwards compatibility. See \ref rwID_ANIMANIMATION.

    rwID_TEAM = MAKECHUNKID(rwVENDORID_CORE
    0x1C) = auto()
    # < \ref RpTeam chunk. See \ref RpTeamStreamRead
    rwID_CROWD = MAKECHUNKID(rwVENDORID_CORE
    0x1D) = auto()

    rwID_DMORPHANIMATION = MAKECHUNKID(rwVENDORID_CORE
    0x1E) = auto()
    # < RpDMorphAnimation - delta morph animation chunk. See \ref RpDMorphAnimationStreamRead

    rwID_RIGHTTORENDER = MAKECHUNKID(rwVENDORID_CORE
    0x1f) = auto()

    rwID_MTEFFECTNATIVE = MAKECHUNKID(rwVENDORID_CORE
    0x20) = auto()
    # < \if xbox RpMTEffect - multi-texture effect chunk. See \ref RpMTEffectStreamRead \endif
    # < \if gcn  RpMTEffect - multi-texture effect chunk. See \ref RpMTEffectStreamRead \endif

    rwID_MTEFFECTDICT = MAKECHUNKID(rwVENDORID_CORE
    0x21) = auto()
    # < \if xbox RpMTEffectDict - multi-texture effect dictionary chunk. See \ref RpMTEffectDictStreamRead \endif
    # < \if gcn  RpMTEffectDict - multi-texture effect dictionary chunk. See \ref RpMTEffectDictStreamRead \endif

    rwID_TEAMDICTIONARY = MAKECHUNKID(rwVENDORID_CORE
    0x22) = auto()
    # < \ref RpTeamDictionary chunk. See \ref RpTeamDictionaryStreamRead

    rwID_PITEXDICTIONARY = MAKECHUNKID(rwVENDORID_CORE
    0x23) = auto()
    # < RwTexDictionary - platform independent texture dictionary. See \ref RtPITexDictionaryStreamRead.

    rwID_TOC = MAKECHUNKID(rwVENDORID_CORE
    0x24) = auto()
    # < RtTOC chunk. See \ref RtTOCStreamRead

    rwID_PRTSTDGLOBALDATA = MAKECHUNKID(rwVENDORID_CORE
    0x25) = auto()
    # < RpPrtStdEmitterClass, RpPrtStdParticleClass and RpPrtStdPropertyTable chunks.
    # See \ref RpPrtStdEClassStreamRead, \ref RpPrtStdPClassStreamRead
    # \ref RpPrtStdPropTabStreamRead and \ref RpPrtStdGlobalDataStreamRead

    rwID_ALTPIPE = MAKECHUNKID(rwVENDORID_CORE
    0x26) = auto()
    rwID_PIPEDS = MAKECHUNKID(rwVENDORID_CORE
    0x27) = auto()
    rwID_PATCHMESH = MAKECHUNKID(rwVENDORID_CORE
    0x28) = auto()
    # < RpPatchMesh chunk. See \ref RpPatchMeshStreamRead

    rwID_CHUNKGROUPSTART = MAKECHUNKID(rwVENDORID_CORE
    0x29) = auto()
    rwID_CHUNKGROUPEND = MAKECHUNKID(rwVENDORID_CORE
    0x2A) = auto()

    rwID_UVANIMDICT = MAKECHUNKID(rwVENDORID_CORE
    0x2B) = auto()
    # < UV anim dictionary chunk. See \ref RpUVAnimGetDictSchema

    rwID_COLLTREE = MAKECHUNKID(rwVENDORID_CORE
    0x2C) = auto()

    rwID_ENVIRONMENT = MAKECHUNKID(rwVENDORID_CORE
    0x2D) = auto()
    # < RpEnvironment chunk is used internally to convey art package background
    # < settings to the Visualizer.

    # Insert before MAX and increment MAX
    rwID_COREPLUGINIDMAX = MAKECHUNKID(rwVENDORID_CORE
    0x2E) = auto()
    rwCOREPLUGINIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCorePluginID = enum RwCorePluginID
# #endif /* RWADOXYGENEXTERNAL */

#
# These are the Criterion internal plugin extensions.  Use with rwVENDORID_CRITERIONINT.
#
# IMPORTANT NOTE: DO NOT UNDER ANY CIRCUMSTANCES CHANGE THESE VALUES. IF
# YOU ARE ADDING A NEW ONE, APPEND IT!

class RwCriterionPluginID(IntEnum):
    rwID_COREPLUGIN = 0x01
    rwID_WORLDPLUGIN = 0x02
    rwID_TOOLPLUGIN = 0x03
    rwID_TOOL2PLUGIN = 0x04
    rwCRITERIONPLUGINIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCriterionPluginID = enum RwCriterionPluginID

#
# \ingroup rwengine
# The Core Library is consisted from a collection of plugins that constitute
# it. This is a list of the pluginIDs that belong to the Core. See
# \ref RwEngineRegisterPlugin
class RwCriterionCoreID(IntEnum):
    # Guard value that should not be used.
    rwID_NACOREID = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x00) = auto()

    # The valid plugin IDs
    # Vector module pluginID. See \ref rwv2d and \ref rwv3d
    rwID_VECTORMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x01) = auto()
    # Matrix module pluginID. See \ref rwmatrix
    rwID_MATRIXMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x02) = auto()
    # Frame module pluginID. See \ref rwframe
    rwID_FRAMEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x03) = auto()
    # Stream module pluginID. See \ref rwstream
    rwID_STREAMMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x04) = auto()
    # Camera module pluginID. See \ref rwcamera
    rwID_CAMERAMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x05) = auto()
    # Image module pluginID. See \ref rwimage
    rwID_IMAGEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x06) = auto()
    # Raster module pluginID. See \ref rwraster
    rwID_RASTERMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x07) = auto()
    # Texture module pluginID. See \ref rwtexture
    rwID_TEXTUREMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x08) = auto()
    # Pipeline module pluginID. See \ref RxPipeline
    rwID_PIPEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x09) = auto()
    # Immediate module pluginID. See \ref rwim3d
    rwID_IMMEDIATEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0A) = auto()
    # Resource module pluginID. See \ref rwresources
    rwID_RESOURCESMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0B) = auto()
    # Device module pluginID
    rwID_DEVICEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0C) = auto()
    # Color module pluginID. See \ref rwrgba
    rwID_COLORMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0D) = auto()
    # Not used
    rwID_POLYPIPEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0E) = auto()
    # Error module pluginID. See \ref rwerror
    rwID_ERRORMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0F) = auto()
    # Metrics module pluginID. See \ref RwMetrics
    rwID_METRICSMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x10) = auto()
    # Driver module pluginID
    rwID_DRIVERMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x11) = auto()
    # Chunk group module pluginID. See \ref rwchunkgroup
    rwID_CHUNKGROUPMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x12) = auto()
    rwCRITERIONCOREIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCriterionCoreID = enum RwCriterionCoreID

#
# These are the Criterion internal platform identifies.
#
# IMPORTANT NOTE: DO NOT UNDER ANY CIRCUMSTANCES CHANGE THESE VALUES. IF
# YOU ARE ADDING A NEW ONE, APPEND IT!
class RwPlatformID(IntEnum):
    rwID_PCD3D7 = 1
    rwID_PCOGL = auto()
    rwID_MAC = auto()
    rwID_PS2 = auto()
    rwID_XBOX = auto()
    rwID_GAMECUBE = auto()
    rwID_SOFTRAS = auto()
    rwID_PCD3D8 = auto()
    rwID_PCD3D9 = auto()
    rwPLATFROMIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwPlatformID = enum RwPlatformID

# RWPUBLICEND

# RWPUBLIC

#
# Global Types

RwObject = struct RwObject
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwobject
# \struct RwObject
# This should be considered an opaque type. Use
# the RwObject API functions to access.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwObject:
    self.type: "RwUInt8" = None
    /**< Internal Use */
    self.subType: "RwUInt8" = None
    /**< Internal Use */
    self.flags: "RwUInt8" = None
    /**< Internal Use */
    self.privateFlags: "RwUInt8" = None
    /**< Internal Use */
    self.parent: "void" = None
    /**< Internal Use */
    # Often a Frame
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwobject
# \ref RwObjectCallBack
# callback function supplied for object callback functions.
#
# \param  object   Pointer to the current object, supplied by
# iterator.
# \param  data     Pointer to developer-defined data structure.
#
# \return Pointer to the current object
#
# \see RwFrameForAllObjects
#
# #endif /* RWADOXYGENEXTERNAL */
# typedef RwObject *(*RwObjectCallBack)(RwObject *object, void *data)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # TYPE METHODS

    # Creation/cloning

    rwObjectCopy = lambda d,s: None
    MACRO_START \
    { \
    ((d)).type = \
    ((s)).type; \
    ((d)).subType = \
    ((s)).subType; \
    ((d)).flags = \
    ((s)).flags; \
    ((d)).privateFlags = \
    ((s)).privateFlags; \
    ((d)).parent = \
    None
    \
\
MACRO_STOP

rwObjectInitialize = lambda o, t, s: None
MACRO_START \
{ \
((o)).type = (t); \
((o)).subType = (s); \
((o)).flags = 0; \
((o)).privateFlags = 0; \
((o)).parent = None; \
\
MACRO_STOP

# Debug
RwObjectGetType = lambda o: (((o)).type)

rwObjectSetType = lambda o, t: (((o)).type) = (t)

# Sub type
rwObjectGetSubType = lambda o: (((o)).subType)
rwObjectSetSubType = lambda o, t: (((o)).subType) = (t)

# Flags
rwObjectGetFlags = lambda o: (((o)).flags)
rwObjectSetFlags = lambda o, f: (((o)).flags) = (f)
rwObjectTestFlags = lambda o, f: ((((o)).flags) & (f))

# Private flags
rwObjectGetPrivateFlags = lambda c: (((c)).privateFlags)
rwObjectSetPrivateFlags = lambda c,f: (((c)).privateFlags) = (f)
rwObjectTestPrivateFlags = lambda c,flag: ((((c)).privateFlags) & (flag))

# Hierarchy
rwObjectGetParent = lambda object: (((object)).parent)
rwObjectSetParent = lambda c,p: (((c)).parent) = (p)

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWTYPE_H */
