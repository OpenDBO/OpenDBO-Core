# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/opengl/patchopenglskin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/opengl/patchopenglskin.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopenglskin.h
#
# Purpose:
#

# #if !defined( PATCHOPENGLSKIN_H )  (preprocessor? i barely know her)
PATCHOPENGLSKIN_H = True

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Extern variables
# =====================================================================


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    extern RxPipeline *
    _rpSkinOpenGLPipelineCreate( const RpSkinType type, RxOpenGLAllInOneRenderCallBack renderCB )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( PATCHOPENGLSKIN_H ) */
