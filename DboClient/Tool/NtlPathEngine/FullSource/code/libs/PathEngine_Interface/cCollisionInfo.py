# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/cCollisionInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/cCollisionInfo.cpp` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.cCollisionInfo import *  # noqa: F403 (it is fine)
from Pool import *  # noqa: F403 (it is fine)
from interface.cMesh import *  # noqa: F403 (it is fine)
from interface.Singletons import *  # noqa: F403 (it is fine)
from interface.cPathEngine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

def __init__(self):
    _wrapper = 0  # if logging is on then this will always be reset after init
    _poolIndex = -1
    _nodeForThis.setInvalid()
    _mesh = 0

def __del__(self):
    assertD(_poolIndex == -1)  # assert not held by pool
    assertD(not _nodeForThis.valid())

void
def init(self, mesh, collidingLine, collidingAgent, node):
    _mesh = mesh
    _collidingLine = collidingLine
    _collidingAgent = collidingAgent
    _nodeForThis = node

void
def init(self, mesh, collidingAgent, node):
    _mesh = mesh
    _collidingLine = tLine(tPoint(0,0,0), tPoint(0,0,0))
    _collidingAgent = collidingAgent
    _nodeForThis = node

# iCollisionInfo

void
def destroy(self):
    if _wrapper:
        _wrapper.destroy_APIObjectWrapper()
    _wrapper = 0
    _mesh.detachCollisionInfo(_nodeForThis)
    _nodeForThis.setInvalid()
    nSingletons.pathEngine().refCollisionInfoPool().release(self)

void
def getCollidingLine(self, coords):
    coords[0]=_collidingLine.start().getX()
    coords[1]=_collidingLine.start().getY()
    coords[2]=_collidingLine.end().getX()
    coords[3]=_collidingLine.end().getY()
iAgent*
def getCollidingAgent(self):
    return _collidingAgent
