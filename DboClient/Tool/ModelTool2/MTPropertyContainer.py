# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTPropertyContainer.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/MTPropertyContainer.cpp` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from MTPropertyContainer import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Load(self) -> "RwBool":
    NTL_FUNCTION("__FUNCTION__")

    #////////////////////////////////////////////////////////////////////////
    # 월드용 로드
    if not LoadNtlWorld(""):
        NTL_RETURN(False)

    if not LoadWater(".\\script\\waterproperty.xml"):
        NTL_RETURN(False)

    if not LoadShoreLine(".\\script\\ShoreLineProp.xml"):
        NTL_RETURN(False)
    #////////////////////////////////////////////////////////////////////////

    if not LoadEffect(".\\Effect\\visualeffect_01.eff"):
        NTL_RETURN(False)
    if not LoadEffect(".\\Effect\\visualeffect_02.eff"):
        NTL_RETURN(False)

    NTL_RETURN(True)
