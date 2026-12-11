# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/Helper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/Helper.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : Helper.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __HELPER_H__  (preprocessor? i barely know her)
__HELPER_H__ = True

from BaseType import *  # noqa: F403 (it is fine)

def CreateCone(pRenderInfo, pSize, iDirection=1) -> "RwBool": ...
def RenderCone(pRenderInfo, pMatrix) -> "RwBool": ...

# #endif //__HELPER_H__

#*****************************************************************************
#
# End of File : Helper.h
#
#*****************************************************************************
