# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/TestBedUserData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/TestBedUserData.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef TEST_BED_USER_DATA_INCLUDED  (preprocessor? i barely know her)
TEST_BED_USER_DATA_INCLUDED = True

from LineCollidesWithTriangle import *  # noqa: F403 (it is fine)
from common.interface.iUserData import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cMeshRenderInfo = object  # forward declaration (python: "what is a forward declaration")
cGraphicsInterfaceRecorder = object  # forward declaration (python: "what is a forward declaration")
cObstacleRenderInfo = object  # forward declaration (python: "what is a forward declaration")
class cTestBedUserData(iUserData):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    self._meshRenderInfo: "cMeshRenderInfo" = None
    self._baseCircuitsRecorder: "cGraphicsInterfaceRecorder" = None
    self._obstacleRednerInfo: "cObstacleRenderInfo" = None
    self._losPreprocess: "list" = None

# #endif
