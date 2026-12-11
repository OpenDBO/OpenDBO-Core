# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/null/drvfns.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/null/drvfns.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : drvfns.h (null)                                               *
# *
# Purpose : Driver functionality                                          *
# *

# #ifndef DRVFNS_H  (preprocessor? i barely know her)
DRVFNS_H = True

from batypes import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Called from RwEngineInit to give the driver a chance to register plugins
    extern RwBool _rwDeviceRegisterPlugin(void)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* DRVFNS_H */
