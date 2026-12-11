# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iQueryCallBack_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iQueryCallBack_Wrapper.cpp` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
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

from iQueryCallBack_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
tSigned32
def desiredCallBackFrequency(self):
    queryCount = gLogger.methodEntry(9, 0, _target)
    gLogger.methodEntry_Completed()
    result = _target.desiredCallBackFrequency()
    gLogger.methodExit(9, 0, queryCount, _target)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def abort(self):
    queryCount = gLogger.methodEntry(9, 1, _target)
    gLogger.methodEntry_Completed()
    result = _target.abort()
    gLogger.methodExit(9, 1, queryCount, _target)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result
def destroy_APIObjectWrapper(self) -> None:
    del self
