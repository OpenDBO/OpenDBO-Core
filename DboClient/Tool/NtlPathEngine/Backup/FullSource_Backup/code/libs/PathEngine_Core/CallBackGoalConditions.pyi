# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/CallBackGoalConditions.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/CallBackGoalConditions.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PATHENGINE_CORE__CALL_BACK_GOAL_CONDITIONS_INCLUDED  (preprocessor? i barely know her)
PATHENGINE_CORE__CALL_BACK_GOAL_CONDITIONS_INCLUDED = True

from PointsOfVisibilityState import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

# template <class tBase>  (duck typing has entered the chat)
class cCallBackGoalConditions:
    self._base: "tBase" = None
    self._callBack: "iQueryCallBack" = None
    self._callBackFrequency: "tSigned32" = None
    self._callBackCount: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self, base, callBack):
        _base(base),
    def _callBack(self, callBack):
        _callBackFrequency = _callBack.desiredCallBackFrequency()
        assertR(_callBackFrequency >= 1)
        _callBackCount = _callBackFrequency

    # goal conditions interface

    bool
    def isGoal(self, state):
        _callBackCount -= 1
        if _callBackCount == 0:
            _callBackCount = _callBackFrequency
            if _callBack.abort():
                return True
        return _base.isGoal(state)
    tUnsigned32
    def minimumCostToGoal(self, pointIndex):
        return _base.minimumCostToGoal(pointIndex)

# #endif
