# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlFileSerializer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlFileSerializer.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFileSerializer.h
# Author		:
# Copyright	: (주)NTL
# Date			: 2007. 02. 06
# Abstract		:
#
# Desc         :
#

# pragma once: Python only imports a module once, so this is now a feature

from NtlSerializer import *  # noqa: F403 (it is fine)

class CNtlFileSerializer(CNtlSerializer):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iBufferSize, iGlowSize): ...

    def __init__(self, pszFullPath): ...
    def __init__(self, pwszFullPath): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def SaveFile(self, pszFullPathFileName, bCrypt=False, szCryptPassword=None) -> "bool": ...
    def SaveFile(self, pwszFullPathFileName, bCrypt=False, szCryptPassword=None) -> "bool": ...

    def LoadFile(self, pszFullPathFileName, bCrypt=False, szCryptPassword=None) -> "bool": ...
    def LoadFile(self, pszBuffer, nSize, bCrypt=False, szCryptPassword=None) -> "bool": ...

    def LoadFile(self, pwszFullPathFileName, bCrypt=False, szCryptPassword=None) -> "bool": ...
