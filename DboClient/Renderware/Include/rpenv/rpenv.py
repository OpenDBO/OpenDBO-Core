# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpenv/rpenv.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpenv/rpenv.c` (235 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare environment plugin
#
# \ingroup rpenv
# \page rpenvoverview RpEnv Plugin Overview
#
# The RpEnvironment plugin can be used by tools to set a background color
# to assets.
#
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpenv import *  # noqa: F403 (it is fine)

# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
rpEnvironmentStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

#
# \ingroup rpenv
# \ref RpEnvironmentCreate
# creates and returns a standard RpEnvironment. The RpEnvironment created will
# initialize the corresponding background color to the following values:
# \li red   = 0
# \li green = 0
# \li blue  = 0
# \li alpha = 255
#
# \return A pointer to the new RpEnvironment if successful, NULL otherwise.
#
# \see RpEnvironmentDestroy
# \see RpEnvironmentStreamGetSize
# \see RpEnvironmentStreamRead
# \see RpEnvironmentStreamWrite
#
RpEnvironment *
def RpEnvironmentCreate():
    environment = None

    RWAPIFUNCTION(RWSTRING("RpEnvironmentCreate"))

    environment = RwMalloc(len(RpEnvironment), rwMEMHINTDUR_EVENT | rwID_ENVIRONMENTPLUGIN)

    environment.bgColor.red = 0
    environment.bgColor.green = 0
    environment.bgColor.blue = 0
    environment.bgColor.alpha = 255

    RWRETURN((environment))

#
# \ingroup rpenv
# \ref RpEnvironmentDestroy
# destroys a RpEnvironment setting.
#
# \param environment   A pointer to the RpEnvironment settings to destroy
#
# \see RpEnvironmentCreate
# \see RpEnvironmentStreamGetSize
# \see RpEnvironmentStreamRead
# \see RpEnvironmentStreamWrite
#
void
def RpEnvironmentDestroy(environment):
    RWAPIFUNCTION(RWSTRING("RpEnvironmentDestroy"))

    RwFree(environment)
    environment = None

    RWRETURNVOID()

#
# \ingroup rpenv
# \ref RpEnvironmentStreamGetSize
# returns the size of an RpEnvironment object.
# \param environment   A pointer to the RpEnvironment settings to get
# the size from.
#
# \return The size of the stream
# \see RpEnvironmentCreate
# \see RpEnvironmentDestroy
# \see RpEnvironmentStreamRead
# \see RpEnvironmentStreamWrite
#
RwInt32
def RpEnvironmentStreamGetSize(__RWUNUSED__):
    size = 0

    RWAPIFUNCTION(RWSTRING("RpEnvironmentStreamGetSize"))

    size += len(RpEnvironment) + rwCHUNKHEADERSIZE

    RWRETURN(size)

#
# \ingroup rpenv
# \ref RpEnvironmentStreamRead
# reads the RpEnvironment chunk from a Renderware stream.
#
# \param stream The stream to read the RpEnvironment object from.
#
# \return The RpEnvironment object within the stream.
#
# \see RpEnvironmentCreate
# \see RpEnvironmentDestroy
# \see RpEnvironmentStreamGetSize
# \see RpEnvironmentStreamWrite
#
RpEnvironment *
def RpEnvironmentStreamRead(stream):
    environment = RpEnvironmentCreate()
    _environment: "RpEnvironment" = None
    length: "RwUInt32" = None
    ver: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpEnvironmentStreamRead"))

    if not RwStreamFindChunk(stream, rwID_STRUCT, length, ver):
        RpEnvironmentDestroy(environment)
        RWRETURN(None)
    RwStreamRead(stream, _environment, len(_environment))

    environment.bgColor = _environment.bgColor

    RWRETURN((environment))

#
# \ingroup rpenv
# \ref RpEnvironmentStreamWrite
# streams out an RpEnvironment object to a RenderWare stream.
#
# \param environment   A pointer to the RpEnvironment settings to write out.
# \param stream        A pointer to the stream to write the RpEnvironment to.
#
# \return A pointer to the RpEnvironment writen out.
# \see RpEnvironmentCreate
# \see RpEnvironmentDestroy
# \see RpEnvironmentStreamGetSize
# \see RpEnvironmentStreamRead
#
RpEnvironment *
def RpEnvironmentStreamWrite(environment, stream):
    _environment: "RpEnvironment" = None

    RWAPIFUNCTION(RWSTRING("RpEnvironmentStreamWrite"))

    RwStreamWriteChunkHeader(stream, rwID_ENVIRONMENT, RpEnvironmentStreamGetSize(environment))

    RwStreamWriteChunkHeader(stream, rwID_STRUCT, len(RpEnvironment))

    _environment.bgColor = environment.bgColor

    RwStreamWrite(stream, _environment, len(_environment))

    RWRETURN((environment))

#
# \ingroup rpenv
# \ref RpEnvironmentSetBackground
# sets the background color for a specific RpEnvironment.
#
# \param environment   A pointer to the RpEnvironment object to set the color
# for.
# \param color         The new background color.
#
# \see RpEnvironmentCreate
# \see RpEnvironmentDestroy
# \see RpEnvironmentStreamGetSize
# \see RpEnvironmentStreamRead
#
void
def RpEnvironmentSetBackground(environment, color):
    RWAPIFUNCTION(RWSTRING("RpEnvironmentSetBackground"))
    RWASSERT(environment)

    environment.bgColor = color

    RWRETURNVOID()

#
# \ingroup rpenv
# \ref RpEnvironmentGetBackground
# returns the current background color for a specific RpEnvironment object.
#
# \param environment   A pointer to the RpEnvironment object to get the color
# from.
#
# \return              A pointer to the background color of the specified
# RpEnvironment.
#
# \see RpEnvironmentCreate
# \see RpEnvironmentDestroy
# \see RpEnvironmentStreamGetSize
# \see RpEnvironmentStreamRead
#
RwRGBA *
def RpEnvironmentGetBackground(environment):
    RWAPIFUNCTION(RWSTRING("RpEnvironmentGetBackground"))
    RWASSERT(environment)
    RWRETURN(environment.bgColor)
