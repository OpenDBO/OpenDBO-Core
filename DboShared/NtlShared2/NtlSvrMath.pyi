# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlSvrMath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlSvrMath.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSvrMath.h
#
#	Begin		:	2008-01-08
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Jeong Ho, Rho   ( lleo52@ntl-inc.com )
#
#	Desc		:	Mathmatics Class
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

# #pragma warning(disable : 4201)

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlLine import *  # noqa: F403 (it is fine)
from NtlSphere import *  # noqa: F403 (it is fine)
from NtlBBox import *  # noqa: F403 (it is fine)

import float  # surely this is on PyPI
import math  # surely this is on PyPI


class CNtlSvrMath:

    # public:  (we are all consenting adults here)

    def Line2DSphere2DTest(self, rLine, rSphere) -> "bool": ...

    # rLine 에서 y 값은 무시된다.
    # rBBox 에서 y 값 및 y 축값은 무시된다.
    def Line2DBBox2DTest(self, rLine, rBBox) -> "bool": ...
    def CalculateObjectRadius(self, vMax, vMin, fObjectScale, fscale=1) -> "float": ...
