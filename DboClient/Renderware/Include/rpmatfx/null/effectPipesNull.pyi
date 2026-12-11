# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/null/effectPipesNull.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/null/effectPipesNull.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# effectPipesNull.h
#
# Note that this is included from nullgcn, nullsky, nullxbox.

# #ifndef EFFECTPIPESNULL_H  (preprocessor? i barely know her)
EFFECTPIPESNULL_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Types -----------------------------------------------------------------*
# ===========================================================================
@dataclass  # was a struct
class MatFXDualData:
    self.texture: "RwTexture" = None
    self.srcBlendMode: "RwBlendFunction" = None
    self.dstBlendMode: "RwBlendFunction" = None
    # --- device specific ---

@dataclass  # was a struct
class MatFXBumpMapData:
    self.frame: "RwFrame" = None
    self.texture: "RwTexture" = None
    self.bumpTexture: "RwTexture" = None
    self.coef: "RwReal" = None
    self.invBumpWidth: "RwReal" = None

# #endif /* EFFECTPIPESNULL_H */
