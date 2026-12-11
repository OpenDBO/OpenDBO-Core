# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/skindefs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/skindefs.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef SKIN_DEFS_H  (preprocessor? i barely know her)
SKIN_DEFS_H = True

# For use in the vertex shader descriptor
VSD_REG_POS = 0
VSD_REG_WEIGHTS = 1
VSD_REG_INDICES = 2
VSD_REG_NORMAL = 3
VSD_REG_COLOR = 4
VSD_REG_TEXCOORDS = 5
VSD_REG_TEXCOORDS2 = 6


# Input register - For use in the vertex shader code
VSIN_REG_POS = v0
VSIN_REG_WEIGHTS = v1
VSIN_REG_INDICES = v2
VSIN_REG_NORMAL = v3
VSIN_REG_COLOR = v4
VSIN_REG_TEXCOORDS = v5
VSIN_REG_TEXCOORDS2 = v6


# Temporary register - For use in the vertex shader code
VSTMP_REG_POS_TMP = r0
VSTMP_REG_POS_ACCUM = r1
VSTMP_REG_NORMAL_TMP = r2
VSTMP_REG_NORMAL_ACCUM = r3
VSTMP_REG_SKIN_TRANS_0 = r6
VSTMP_REG_SKIN_TRANS_1 = r7
VSTMP_REG_SKIN_TRANS_2 = r8
VSTMP_REG_COLOR_TMP = r10

# Vertex shader defines

# always need a transform so start him on top
VSCONST_REG_TRANSFORM_OFFSET = 0
VSCONST_REG_TRANSFORM_SIZE = 4

# optionally need an ambient light
VSCONST_REG_AMBIENT_OFFSET = 4
VSCONST_REG_AMBIENT_SIZE = 1

# optionally need some directional lights
VSCONST_REG_DIR_LIGHT_OFFSET = 5
VSCONST_REG_DIR_LIGHT_SIZE = 2

# Envmap texture matrix transform
VSCONST_REG_ENV_OFFSET = 7
VSCONST_REG_ENV_SIZE = 2

# grow bone matrices upwards from bottom in vertex shader constants
VSCONST_REG_MATRIX_OFFSET = 9

# Constant register - For use in the vertex shader code
VSCONST_REG_TRANSFORM_X = c[0 + VSCONST_REG_TRANSFORM_OFFSET]
VSCONST_REG_TRANSFORM_Y = c[1 + VSCONST_REG_TRANSFORM_OFFSET]
VSCONST_REG_TRANSFORM_Z = c[2 + VSCONST_REG_TRANSFORM_OFFSET]
VSCONST_REG_TRANSFORM_W = c[3 + VSCONST_REG_TRANSFORM_OFFSET]

VSCONST_REG_AMBIENT = c[VSCONST_REG_AMBIENT_OFFSET]

VSCONST_REG_LIGHT_DIR = c[VSCONST_REG_DIR_LIGHT_OFFSET]
VSCONST_REG_LIGHT_COLOR = c[1 + VSCONST_REG_DIR_LIGHT_OFFSET]

# #endif
