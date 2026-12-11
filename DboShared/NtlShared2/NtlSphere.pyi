# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlSphere.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlSphere.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSphere.h
#
#	Begin		:	2008-01-08
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Jeong Ho, Rho   ( lleo52@ntl-inc.com )
#
#	Desc		:	Sphere Class
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

# #pragma warning(disable : 4201)

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

import float  # surely this is on PyPI
import math  # surely this is on PyPI
import crtdbg  # surely this is on PyPI


class CNtlSphere:
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def __init__(self, rCenter, fRadius): ...


    # public:  (we are all consenting adults here)
    self.m_rCenter: "CNtlVector" = None

    self.m_fRadius: "float" = None
