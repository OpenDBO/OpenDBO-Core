# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/InternalPosition.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/InternalPosition.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
