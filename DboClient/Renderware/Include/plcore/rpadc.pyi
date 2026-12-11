# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rpadc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rpadc.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# INDENT-OFF

# RWPUBLIC

#
#
# File: rwg/rwsdk/plugin/adc/rpadc.h
#
# Copyright (C) 2002 Criterion Technologies.
#
# Purpose: RenderWare ADC flag generation plugin
#

# #if (!defined(_RP_ADC_H))  (preprocessor? i barely know her)
_RP_ADC_H = True

#
# \defgroup rpadc RpADC
# \ingroup basicgeometry
#
# Address Control flag generation plugin for RenderWare Graphics.


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

#
# \ingroup rpadc
# \struct RpADCDataTag
# A structure that handles an object ADC support information.
@dataclass  # was a struct
class RpADCDataTag:
    self.adcFormatted: "RwBool" = None
    /**< ADC support flag */
    self.adcBits: "RwInt8" = None
    /**< Pointer to the object ADC flag array */
    self.numBits: "RwInt32" = None
    /**< Number of Bits used for streaming */

#
# \ingroup rpadc
# \ref RpADCMeshCallback
# Optional per-mesh callback, allowing the application to opt out of
# conversion of specific meshes by returning FALSE.
#
# \param mesh Pointer to the mesh.
#
# \return TRUE to generate ADC flags.
# typedef RwBool (* RpADCMeshCallback)(RpMesh *mesh)

# RWPUBLICEND

# ===========================================================================
# --- Private Variables -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

# RWPUBLIC

# #if (defined(__cplusplus))
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* (defined(__cplusplus)) */

    RwBool: "extern" = None
    RpADCPluginAttach(void)

    RwBool: "extern" = None
    RpADCGeometryConvertIgnoreWinding(RpGeometry *geometry)

    RwBool: "extern" = None
    RpADCWorldSectorConvertIgnoreWinding(RpWorldSector *sector)

    RwBool: "extern" = None
    RpADCGeometryConvertPreserveWinding(RpGeometry *geometry)

    RwBool: "extern" = None
    RpADCWorldSectorConvertPreserveWinding(RpWorldSector *sector)

    extern RwInt8 *
    RpADCGeometryGetADCSupport(RpGeometry *geometry)

    extern RwInt8 *
    RpADCWorldSectorGetADCSupport(RpWorldSector *sector)

    RpADCMeshCallback: "extern" = None
    RpADCGetMeshCallback(void)

    void: "extern" = None
    RpADCSetMeshCallback(RpADCMeshCallback callback)

    # #if (defined(__cplusplus))
# #endif /* (defined(__cplusplus)) */

# #endif /* (!defined(_RP_ADC_H)) */

# RWPUBLICEND

# INDENT-ON
