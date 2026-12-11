# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpenv/rpenv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpenv/rpenv.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: rwg/rwsdk/plugin/adc/rpenv.h
#
# Copyright (C) 2003 Criterion Technologies.
#
# Purpose: RenderWare environment plugin.
#
# RWPUBLIC

# #ifndef _RPENV_H_  (preprocessor? i barely know her)
_RPENV_H_ = True

#
# \defgroup rpenv RpEnvironment
# \ingroup cameras
#
# Environment Plug-In for RenderWare.

RpEnvironment = struct RpEnvironment

#
# \ingroup rpenv
# \struct RpEnvironment
# Environment settings.
@dataclass  # was a struct
class RpEnvironment:
    self.bgColor: "RwRGBA" = None
    /**< The background color for self RpEnvironment
    setting. */

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */


    extern RpEnvironment *
    RpEnvironmentCreate(void)

    void: "extern" = None
    RpEnvironmentDestroy(RpEnvironment *environment)

    RwInt32: "extern" = None
    RpEnvironmentStreamGetSize(RpEnvironment *environment)

    extern RpEnvironment *
    RpEnvironmentStreamRead(RwStream *stream)

    extern RpEnvironment *
    RpEnvironmentStreamWrite(RpEnvironment *environment, RwStream *stream)

    void: "extern" = None
    RpEnvironmentSetBackground(RpEnvironment *environment, RwRGBA color)

    extern RwRGBA *
    RpEnvironmentGetBackground(RpEnvironment *environment)


    # #ifdef __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* _RPENV_H_ */

# RWPUBLICEND
