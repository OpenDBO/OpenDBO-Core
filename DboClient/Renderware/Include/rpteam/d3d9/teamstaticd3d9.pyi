# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d9/teamstaticd3d9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d9/teamstaticd3d9.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMSTATICD3D9_H  (preprocessor? i barely know her)
TEAMSTATICD3D9_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# internal driver functions; c.f
# rwsdk/plugin/matfx/effectPipes.h

# #if (defined(__cplusplus))
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* (defined(__cplusplus)) */

    extern RwBool _rwD3D9RenderStateVertexAlphaEnable(RwBool enable)
    extern RwBool _rwD3D9RenderStateIsVertexAlphaEnable(void)

    extern RwBool _rwD3D9RenderStateSrcBlend(RwBlendFunction srcBlend)
    extern RwBool _rwD3D9RenderStateDestBlend(RwBlendFunction dstBlend)

    extern RwBool _rwD3D9TextureHasAlpha(const RwTexture *texture)

    # #if (defined(__cplusplus))
# #endif /* (defined(__cplusplus)) */


# #endif /* TEAMSTATICD3D9_H */
