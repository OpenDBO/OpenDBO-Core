# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpltmap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpltmap.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# \defgroup rpltmap RpLtMap
# \ingroup lighting
#
# Lightmap Plugin for RenderWare Graphics.

# #ifndef RPLTMAP_H  (preprocessor? i barely know her)
RPLTMAP_H = True

# ===========================================================================
# --- Includes --------------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)


# Used during lightmap illumination (sliver triangles are skipped
# (their texels should be filled by dilate()), because their normals
# can't be accurately calculated)
rpLTMAPDEFAULTSLIVERAREATHRESHOLD = (0.001)

# Used during lightmap UV calculation (polySets may be
# joined on the basis of vertices with equal positions)
rpLTMAPDEFAULTVERTEXWELDTHRESHOLD = (0.1)

rpLTMAPDEFAULTLIGHTMAPSIZE = 128
rpLTMAPMINLIGHTMAPSIZE = 16
rpLTMAPMAXLIGHTMAPSIZE = 512/*?? any better way of determining self ??*/

rpLTMAPMAXPREFIXSTRINGLENGTH = 4

rpLTMAPDEFAULTMAXAREALIGHTSAMPLESPERMESH = 256
# The default tolerance for errors induced by area light ROIs is 1
# (being the smallest difference in lightmap colour values)
rpLTMAPDEFAULTAREALIGHTROICUTOFF = (1.0)


# Misc flags for used in the world plugin data.
rpLTMAPWORLDFLAGLIGHTMAP = 0x01



#
# \ingroup rpltmap
# \ref RpLtMapStyle
# Flags specifying the rendering style of the lightmap plugin.
#
# \see RpLtMapGetRenderStyle
# \see RpLtMapSetRenderStyle
class RpLtMapStyle(IntEnum):
    rpLTMAPSTYLENASTYLE = 0x0

    rpLTMAPSTYLERENDERBASE = 0x1
    /**< The base texture should be rendered */ = auto()
    rpLTMAPSTYLERENDERLIGHTMAP = 0x2
    /**< The lightmap should be rendered */ = auto()
    rpLTMAPSTYLEPOINTSAMPLE = 0x4
    /**< The lightmap should be point-sampled */ = auto()

    rpLTMAPSTYLEFORCEENUMSIZEINT = 0x7FFFFFFF
RpLtMapStyle = enum RpLtMapStyle

# #if (!defined(DOXYGEN))
rpLtMapSampleMap = struct rpLtMapSampleMap
@dataclass  # was a struct
class rpLtMapSampleMap:
    self.refCount: "RwUInt32" = None
    self.samplePixels: "RwUInt8" = None
# #endif /* (!defined(DOXYGEN)) */


# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */


    RwBool: "extern" = None
    RpLtMapPluginAttach(void)

    extern RxPipeline *
    RpLtMapGetPlatformAtomicPipeline(void)
    extern RxPipeline *
    RpLtMapGetPlatformWorldSectorPipeline(void)

    RwBool: "extern" = None
    RpLtMapSetRenderStyle(RpLtMapStyle style, RpWorld *world)
    RpLtMapStyle: "extern" = None
    RpLtMapGetRenderStyle(void)

    RwUInt32: "extern" = None
    RpLtMapWorldLightMapsQuery(RpWorld *world)

    extern RwTexture *
    RpLtMapWorldSectorGetLightMap(RpWorldSector *sector)
    extern RpWorldSector *
    RpLtMapWorldSectorSetLightMap(RpWorldSector *sector, RwTexture *lightMap)
    extern RwTexture *
    RpLtMapAtomicGetLightMap(RpAtomic *atomic)
    extern RpAtomic *
    RpLtMapAtomicSetLightMap(RpAtomic *atomic, RwTexture *lightMap)

    extern RwUInt32 RpLtMapGetRasterFormat(void)
    extern RwBool RpLtMapSetRasterFormat(RwUInt32 format)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* RPLTMAP_H */
