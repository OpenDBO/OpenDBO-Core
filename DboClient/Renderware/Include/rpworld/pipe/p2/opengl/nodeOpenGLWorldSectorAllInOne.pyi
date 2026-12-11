# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/opengl/nodeOpenGLWorldSectorAllInOne.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/opengl/nodeOpenGLWorldSectorAllInOne.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  nodeOpenGLWorldSectorAllInOne.h
#
# Purpose: OpenGL All-In-One world sector pipelines
#

# #if !defined( NODEOPENGLWORLDSECTORALLINONE_H )  (preprocessor? i barely know her)
NODEOPENGLWORLDSECTORALLINONE_H = True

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

# RWPUBLIC

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    extern RxNodeDefinition *
    RxNodeDefinitionGetOpenGLWorldSectorAllInOne( void )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# RWPUBLICEND

# #endif /* !defined( NODEOPENGLWORLDSECTORALLINONE_H ) */
