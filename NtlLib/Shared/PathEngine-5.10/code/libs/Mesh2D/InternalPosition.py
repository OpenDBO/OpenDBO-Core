# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/InternalPosition.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/InternalPosition.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from interface.tMesh import *  # noqa: F403 (it is fine)

#cInternalPosition::cInternalPosition(tFace f) :
# f(f),
# p(0, 0, 0)
#{
#    assertD(!f.valid());
#}

bool
def valid(self):
    return f.valid()

void
def setInvalid(self):
    f = tMesh.endFace()

tSigned32
def cell(self):
    if f.valid():
        return f.index()
    return -1
