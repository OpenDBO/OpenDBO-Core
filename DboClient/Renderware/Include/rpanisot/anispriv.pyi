# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpanisot/anispriv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpanisot/anispriv.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if (!defined(ANISPRIV_H))  (preprocessor? i barely know her)
ANISPRIV_H = True

# #if defined(XBOX_DRVMODEL_H)

void: "extern" = None
_rwXboxSetTextureAnisotropyOffset(RwInt32 anisotTextureOffset)

# #elif defined(D3D8_DRVMODEL_H)

import d3d8  # surely this is on PyPI

void: "extern" = None
_rwD3D8SetTextureAnisotropyOffset(RwInt32 anisotTextureOffset)

# #elif defined(D3D9_DRVMODEL_H)

import d3d9  # surely this is on PyPI

void: "extern" = None
_rwD3D9SetTextureAnisotropyOffset(RwInt32 anisotTextureOffset)

# #elif defined(OPENGL_DRVMODEL_H)

_rwOpenGLExt: "RwOpenGLExtensions" = None

void: "extern" = None
_rwOpenGLSetTextureAnisotropyOffset(RwInt32 anisotTextureOffset)

# #endif /* !Xbox && !D3D8 && !D3D9 && !OpenGL */

# #endif /* (!defined(ANISPRIV_H)) */
