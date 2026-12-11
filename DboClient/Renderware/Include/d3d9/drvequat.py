# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d9/drvequat.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/d3d9/drvequat.c` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from drvmodel import *  # noqa: F403 (it is fine)

im2dvertex_screenx = offsetof(RwIm2DVertex, x)
im2dvertex_screeny = offsetof(RwIm2DVertex, y)
im2dvertex_screenz = offsetof(RwIm2DVertex, z)
im2dvertex_rhw = offsetof(RwIm2DVertex, rhw)
emissiveColor = offsetof(RwIm2DVertex, emissiveColor)
im2dvertex_texu = offsetof(RwIm2DVertex, u)
im2dvertex_texv = offsetof(RwIm2DVertex, v)
