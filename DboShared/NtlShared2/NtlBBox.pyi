# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlBBox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlBBox.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlBBox.h
#
#	Begin		:	2008-01-08
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Jeong Ho, Rho   ( lleo52@ntl-inc.com )
#
#	Desc		:	BBox Class
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

# #pragma warning(disable : 4201)

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

import float  # surely this is on PyPI
import math  # surely this is on PyPI
import crtdbg  # surely this is on PyPI


class CNtlBBox:
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def __init__(self, rVal): ...

    def __init__(self, rCenter, rXAxis, rYAxis, rZAxis, fXExtent, fYExtent, fZExtent): ...


    # public:  (we are all consenting adults here)
    self.m_rCenter: "CNtlVector" = None
    self.m_rXAxis: "CNtlVector" = None
    self.m_rYAxis: "CNtlVector" = None
    self.m_rZAxis: "CNtlVector" = None
    self.m_fXExtents: "float" = None
    self.m_fYExtents: "float" = None
    self.m_fZExtents: "float" = None
