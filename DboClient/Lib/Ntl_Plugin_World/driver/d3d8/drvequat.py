# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d8/drvequat.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d8/drvequat.c` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
