# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlRandomGenerator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlRandomGenerator.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlRandomGenerator.h
#
#	Begin		:	2007-02-01
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


#-----------------------------------------------------------------------------------
#		Random Generator Class
#-----------------------------------------------------------------------------------
#	A simple pseudorandom number generator.  It's not that great, but at least it
#	generates 32 bit random numbers (most rand()'s generate 15 bits).
#	If no seed is given in the constructor, the state is set to a fixed value.
#	This can be useful for reproducing a stream of random numbers.
#	Adapted from the book "Inner Loops" by Rick Booth (Addison-Wesley: 1997).
#-----------------------------------------------------------------------------------


class CNtlRandomGenerator:
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __init__(self, seed): ...

    self.operator = (CNtlRandomGenerator & rRandGenerator)

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Generate(self) -> "int": ...

    def Reset(self) -> None: ...


    # protected:  (we are all consenting adults here)

    class AnonymousEnum838(IntEnum):
        TABLE_SIZE = 250


    def Init(self, seed) -> None: ...


    def GenerateSeeds(self) -> None: ...


    def GenerateSimple(self) -> "int": ...



    # private:  (we are all consenting adults here)


    self.m_nState: "int" = None

    self.m_nIndex1: "int" = None

    self.m_nIndex2: "int" = None

    self.m_seed: "int" = None

    self.m_table = [None] * TABLE_SIZE  # was int[TABLE_SIZE]
