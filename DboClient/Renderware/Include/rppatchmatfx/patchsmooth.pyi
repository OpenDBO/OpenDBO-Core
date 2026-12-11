# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/patchsmooth.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/patchsmooth.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHSMOOTH_H  (preprocessor? i barely know her)
PATCHSMOOTH_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpdbgerr import *  # noqa: F403 (it is fine)
from rppatch import *  # noqa: F403 (it is fine)

from patchmesh import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
PATCHSMOOTHVERTPOSTOL = ((1.0e-4))
PATCHSMOOTHVERTNRMTOL = ((0.5))

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern PatchMesh *
    _rpPatchSmoothNormal( PatchMesh *patchMesh, RwReal vertPosTol, RwReal vertNrmTol, RwV3d *sourceNormals, RwV3d *targetNormals )


    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHSMOOTH_H */
