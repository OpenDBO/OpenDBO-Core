# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/IntegritySys.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/IntegritySys.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: IntegritySys.h
# Author		:
# Copyright	: (주)NTL
# Date			:
# Abstract		:
#
# Desc         :
#


# pragma once: Python only imports a module once, so this is now a feature


from NtlMD5CheckSum import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CIntegritySys
#
#////////////////////////////////////////////////////////////////////////


class CIntegritySys(CNtlMD5CheckSum):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def IsSkipFileOnChecksumBuild(self, szFileName, bFolder) -> "bool": ...
    def OnEvent_ChecksumBuild(self, szFileName, returnCode) -> "bool": ...
