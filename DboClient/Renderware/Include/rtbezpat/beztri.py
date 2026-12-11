# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtbezpat/beztri.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtbezpat/beztri.c` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# topic Bezier patch library
#
# This library provides effcient evaluation of
# Cubic Bezier patches

import stdarg  # surely this is on PyPI
import stddef  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpdbgerr  # surely this is on PyPI

from rtbezpat import *  # noqa: F403 (it is fine)
from beztri import *  # noqa: F403 (it is fine)

#
# \ingroup rtbezpatch
# \ref RtBezierTriangleControlFit3d returns the control points
# for a Bezier triangle fitted to pass through the supplied
# sample points,
# addressing x, y, and z coordinates.
#
# \param T    Output Bezier control point matrix
# \param P    Input sample point matrix
void
def RtBezierTriangleControlFit3d(T, P):
    RWAPIFUNCTION(RWSTRING("RtBezierTriangleControlFit3d"))
    RtBezierTriangleControlFit3dMacro(T, P)
    RWRETURNVOID()
