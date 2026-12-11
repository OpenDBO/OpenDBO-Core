# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/bastdogl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/opengl/bastdogl.c` (145 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bastdogl.c                                                    *
# *
# Purpose : Standard function handling                                    *
# *

#
# Includes

from barwtyp import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)

# This file's header
from bastdogl import *  # noqa: F403 (it is fine)


#
# Local (static) Globals

# Standard functions
static RwStandard StandardFuncs[] =
    # Camera ops

    # Raster/Pixel operations

    # Raster creation and destruction

    # Finding about a raster type

    # Texture operations

    # Locking and releasing

    # Raster operations

    # Setting the context

    # Creating sub rasters

    # Render order hint

    # Native texture serialisation

    # Raster mip levels


#
# OpenGLNullStandard
#
# On entry   : pOut
# : pInOut
# : nIn
# On exit    : FALSE

RwBool: "static" = None
def OpenGLNullStandard(out, inOut, in):
    RWFUNCTION(RWSTRING("OpenGLNullStandard"))

    # Stop warnings
    out = out
    inOut = inOut
    in = in

    RWRETURN(False)


#
# _rwOpenGLSetStandards
#
# On entry   : Standard functions
# : Space
# : Standards
# : Amount of standards
# On exit    :
void
_rwOpenGLSetStandards(RwStandardFunc *funcs, RwInt32 numFuncs)
    i: "RwInt32" = None
    standards = StandardFuncs
    numStandards = len(StandardFuncs) / len(RwStandard)

    RWFUNCTION(RWSTRING("_rwOpenGLSetStandards"))

    # Clear out all of the standards initially
    for i in range(0, numFuncs):
        funcs[i] = OpenGLNullStandard

    # Fill in all of the standards
    while numStandards -= 1:
        if (standards.nStandard < numFuncs) and (standards.nStandard >= 0):
            funcs[standards.nStandard] = standards.fpStandard

        standards += 1

    RWRETURNVOID()
