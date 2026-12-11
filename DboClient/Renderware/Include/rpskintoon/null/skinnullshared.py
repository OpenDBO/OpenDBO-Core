# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/null/skinnullshared.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/null/skinnullshared.c` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)


# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

SkinGlobals _rpSkinGlobals =
    0,
    0,
    0,
    0,
    None,
        { /* SkinGlobalPlatform platform */
        None, /* rpSKINNULLPIPELINEGENERIC */
        None, /* rpSKINNULLPIPELINEMATFX */
        None, /* rpSKINNULLPIPELINETOON */
        None /* rpSKINNULLPIPELINEMATFXTOON */
,
None

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpSkinInitialize
#
# Initialise an atomic's matrix-blending skin data.
#
# Inputs :   RpGeometry * - Pointer to a skinned geometry.
# Outputs:   RpGeometry * - Pointer to the skinned geometry on success.
RpGeometry *
_rpSkinInitialize(RpGeometry *geometry)
    RWFUNCTION(RWSTRING("_rpSkinInitialize"))
    RWASSERT(None != geometry)
    RWRETURN(geometry)


#
# _rpSkinDeinitialize
#
# Platform specific deinitialize function for skinned geometry's.
#
# Inputs :  *geometry    - Pointer to the skinned geometry.
# Outputs:  RpGeometry * - The geometry which has been deinitialized.
RpGeometry *
_rpSkinDeinitialize(RpGeometry *geometry)
    RWFUNCTION(RWSTRING("_rpSkinDeinitialize"))
    RWASSERT(None != geometry)
    RWRETURN(geometry)

# ===========================================================================
# --- Plugin Native Serialization Functions ---------------------------------*
# ===========================================================================

#
# _rpSkinGeometryNativeSize
RwInt32
_rpSkinGeometryNativeSize(const RpGeometry *geometry __RWUNUSEDRELEASE__)
    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeSize"))
    RWASSERT(geometry)

    RWRETURN(0)

#
# _rpSkinGeometryNativeWrite
RwStream *
_rpSkinGeometryNativeWrite(RwStream *stream, const RpGeometry *geometry __RWUNUSEDRELEASE__)
    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeWrite"))
    RWASSERT(stream)
    RWASSERT(geometry)

    RWRETURN(stream)

#
# _rpSkinGeometryNativeRead
RwStream *
_rpSkinGeometryNativeRead(RwStream *stream, RpGeometry *geometry __RWUNUSEDRELEASE__)
    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeRead"))
    RWASSERT(stream)
    RWASSERT(geometry)

    RWRETURN(stream)
