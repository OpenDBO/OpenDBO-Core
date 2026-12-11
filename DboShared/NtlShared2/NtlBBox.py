# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlBBox.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlBBox.cpp` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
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

from stdafx import *  # noqa: F403 (it is fine)
from NtlBBox import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this
    # 초기화를 하지 않는다


def __init__(self, rVal):
    m_rCenter = rVal.m_rCenter
    m_rXAxis = rVal.m_rXAxis
    m_rYAxis = rVal.m_rYAxis
    m_rZAxis = rVal.m_rZAxis
    m_fXExtents = rVal.m_fXExtents
    m_fYExtents = rVal.m_fYExtents
    m_fZExtents = rVal.m_fZExtents


def __init__(self, rCenter, rXAxis, rYAxis, rZAxis, fXExtent, fYExtent, fZExtent):
    m_rCenter = rCenter
    m_rXAxis = rXAxis
    m_rYAxis = rYAxis
    m_rZAxis = rZAxis
    m_fXExtents = fXExtent
    m_fYExtents = fYExtent
    m_fZExtents = fZExtent
