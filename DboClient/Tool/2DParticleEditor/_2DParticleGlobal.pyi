# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleGlobal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleGlobal.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _2DPARTICLE_GLOBAL_H_  (preprocessor? i barely know her)
_2DPARTICLE_GLOBAL_H_ = True

#/< Particle Defines
GUIFONT_SCRIPT_FILE = ".\\gui\\GuiFont.def"
METATAG_SCRIPT_FILE = ".\\script\\metatag.htm"
FLASHFONT_SCRIPT_FILE = ".\\gui\\FlashFont.def"

PARTICLE_RESOURCE_FILE = "Game.rsr"
PARTICLE_SURFACE_FILE = "DBO_2DParticle.srf"

import string  # surely this is on PyPI

#/< Global Data
g_tcharWorkPath = [None] * 256  # was TCHAR[256]

# 마우스의 상태를 정의한다.
class eMouseMode(IntEnum):
    MOUSE_MODE_MOVED = auto()  #/< 마우스로 무엇을 선택해서 이동을 하는 상태

    MOUSE_MODE_NUMS = auto()
    MOUSE_MODE_INVALID = 0xFF

#/ Global API's...

# #endif
