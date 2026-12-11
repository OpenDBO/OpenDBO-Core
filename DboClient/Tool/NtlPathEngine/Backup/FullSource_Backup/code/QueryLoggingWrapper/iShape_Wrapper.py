# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iShape_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iShape_Wrapper.cpp` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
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

from iShape_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(1, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(1, 0, queryCount, self)
    gLogger.methodExit_Completed()

tSigned32
def size(self):
    queryCount = gLogger.methodEntry(1, 1, self)
    gLogger.methodEntry_Completed()
    result = _target.size()
    gLogger.methodExit(1, 1, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def vertex(self, index, x, y):
    queryCount = gLogger.methodEntry(1, 2, self)
    gLogger.log(index)
    gLogger.methodEntry_Completed()
    _target.vertex(index, x, y)
    gLogger.methodExit(1, 2, queryCount, self)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodExit_Completed()
def destroy_APIObjectWrapper(self) -> None:
    del self
