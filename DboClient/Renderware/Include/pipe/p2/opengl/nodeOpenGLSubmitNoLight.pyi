# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/opengl/nodeOpenGLSubmitNoLight.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/opengl/nodeOpenGLSubmitNoLight.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:
#
# Purpose:
#

# #if !defined( NODEOPENGLSUBMITNOLIGHT_H )  (preprocessor? i barely know her)
NODEOPENGLSUBMITNOLIGHT_H = True

# =====================================================================
# Includes
# =====================================================================
from p2core import *  # noqa: F403 (it is fine)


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

# RWPUBLIC

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    # RWPUBLICEND

    void: "extern" = None
    _rwOpenGLApplyRwMatrix( RwMatrix *matrix )

    # RWPUBLIC

    extern RxNodeDefinition *
    RxNodeDefinitionGetOpenGLImmInstance( void )

    extern RxNodeDefinition *
    RxNodeDefinitionGetOpenGLSubmitNoLight( void )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# RWPUBLICEND

# #endif /* !defined( NODEOPENGLSUBMITNOLIGHT_H ) */
