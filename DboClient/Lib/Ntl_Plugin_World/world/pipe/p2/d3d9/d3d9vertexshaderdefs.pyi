# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/d3d9vertexshaderdefs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/d3d9vertexshaderdefs.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef D3D9VERTEXSHADERDEFS_H  (preprocessor? i barely know her)
D3D9VERTEXSHADERDEFS_H = True

# For use in the vertex shader descriptor
VSD_REG_POS = 0
VSD_REG_WEIGHTS = 1
VSD_REG_INDICES = 2
VSD_REG_NORMAL = 3
VSD_REG_COLOR = 4
VSD_REG_TEXCOORD0 = 5
VSD_REG_TEXCOORD1 = 6
VSD_REG_TEXCOORD2 = 7
VSD_REG_TEXCOORD3 = 8
VSD_REG_TEXCOORD4 = 9
VSD_REG_TEXCOORD5 = 10
VSD_REG_TEXCOORD6 = 11
VSD_REG_TEXCOORD7 = 12
VSD_REG_TANGENT = 13
VSD_REG_POS2 = 14
VSD_REG_NORMAL2 = 15

# Input register - For use in the vertex shader code
VSIN_REG_POS = v0
VSIN_REG_WEIGHTS = v1
VSIN_REG_INDICES = v2
VSIN_REG_NORMAL = v3
VSIN_REG_COLOR = v4
VSIN_REG_TEXCOORD0 = v5
VSIN_REG_TEXCOORD1 = v6
VSIN_REG_TEXCOORD2 = v7
VSIN_REG_TEXCOORD3 = v8
VSIN_REG_TEXCOORD4 = v9
VSIN_REG_TEXCOORD5 = v10
VSIN_REG_TEXCOORD6 = v11
VSIN_REG_TEXCOORD7 = v12
VSIN_REG_TANGENT = v13
VSIN_REG_POS2 = v14
VSIN_REG_NORMAL2 = v15

# Temporary register - For use in the vertex shader code

# (keep r1 free for pairing up ILU instructions!)
VSTMP_REG_ILU_TMP = r1
VSTMP_REG_POS_TMP = r2
VSTMP_REG_POS_ACCUM = r3
VSTMP_REG_NORMAL_TMP = r4
VSTMP_REG_NORMAL_ACCUM = r5
VSTMP_REG_CLAMP_TMP = r6
VSTMP_REG_DIST_TMP = r7
VSTMP_REG_ATTEN_TMP = r8
VSTMP_REG_BUMPDIR_TMP = r9
VSTMP_REG_TEX = r10
VSTMP_REG_COLOR_TMP = r11

# Vertex shader defines

# bone uses 3 constants slots
SHADERCONSTS_PER_BONE = 3

# Always need a transform
VSCONST_REG_TRANSFORM_SIZE = 4

# always need an ambient light
VSCONST_REG_AMBIENT_SIZE = 1

# optionally need some lights
VSCONST_REG_DIR_LIGHT_SIZE = 2

VSCONST_REG_PNT_LIGHT_SIZE = 2

VSCONST_REG_SPOT_LIGHT_SIZE = 4

# always need a material color
VSCONST_REG_MAT_COLOR_SIZE = 1

# sometimes need some env map coefficients
VSCONST_REG_ENV_SIZE = 2

# world transform used for bump mapping
VSCONST_REG_BUMP_SIZE = 2

# Texture transform matrices
VSCONST_REG_TEXTRANS_SIZE = 4

# #endif /* D3D9VERTEXSHADERDEFS_H */
