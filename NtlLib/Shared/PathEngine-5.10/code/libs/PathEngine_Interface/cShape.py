# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/cShape.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/cShape.cpp` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.cShape import *  # noqa: F403 (it is fine)
from interface.cPathEngine import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from interface.Singletons import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

def __init__(self, cs, heldNode):
    _heldNode(heldNode)
    _wrapper = 0
    incRef()
    cs.normalise(_shape)
    _preprocessIndex = -1

def __del__(self):
    assertD(not _heldNode.valid())

# called externally
void
def destroy(self):
    if _wrapper:
        _wrapper.destroy_APIObjectWrapper()
    INTERFACE_ASSERT(_heldNode.valid())
    nSingletons.pathEngine().lockHeldShapes()
    _heldNode.eraseAndSetInvalid()
    nSingletons.pathEngine().unlockHeldShapes()
    decRef()

tSigned32
def size(self):
    return _shape.sides()
void
def vertex(self, index, x, y):
    v = _shape.vertex(index)
    x = v.getX()
    y = v.getY()

void
def declareWillBePreprocessed(self):
    if _preprocessIndex == -1:
        _preprocessIndex = nSingletons.pathEngine().allocateIndexForPreprocessShape(_shape)
