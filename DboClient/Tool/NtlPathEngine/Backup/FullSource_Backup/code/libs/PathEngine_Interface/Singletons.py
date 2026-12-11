# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/Singletons.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/Singletons.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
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
from common.interface.Assert import *  # noqa: F403 (it is fine)
from interface.Singletons import *  # noqa: F403 (it is fine)
from interface.cPathEngine import *  # noqa: F403 (it is fine)

class nSingletons:  # namespace (namespaces are just classes if you squint)

    _pathEngine = 0

    void
    init_StandAlone()
        assertD(_pathEngine == 0)
        _pathEngine = cPathEngine
        _pathEngine.stage2Initialisation()
    void
    shutDown_StandAlone()
        assertD(_pathEngine != 0)
        del _pathEngine
        _pathEngine = 0
    def isInitialised_StandAlone() -> "bool":
        return _pathEngine != 0

    def pathEngine() -> "cPathEngine":
        assertD(_pathEngine)
        return *_pathEngine
    def pathEngineI() -> "iPathEngine":
        assertD(_pathEngine)
        return *_pathEngine
