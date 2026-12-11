# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/prtchain.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/prtchain.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     prtchain.h
#
# Abstract : Basic Particle Engine in RenderWare
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

import rpplugin  # surely this is on PyPI
import rpdbgerr  # surely this is on PyPI

from rpprtstd import *  # noqa: F403 (it is fine)
from rpprtadv import *  # noqa: F403 (it is fine)

from prtadvvars import *  # noqa: F403 (it is fine)


#
#
#
#


#
#
#
#


#
#
#
#


#
#
#
#


#
#
#
#

extern RpPrtStdParticleBatch *
def RpPrtAdvParticleChainUpdateCB(emt, prtBatch, data): ...

extern RpPrtStdEmitter *
def RpPrtAdvEmitterChainEmitCB(atomic, emt, data): ...

extern RpPrtStdEmitter *
def RpPrtAdvEmitterChainCreateCB(atomic, emt, data): ...

#
#
#
#

extern RpPrtStdEmitter *
def RpPrtAdvEmitterChainBeginUpdateCB(atomic, emt, data): ...

extern RpPrtStdEmitter *
def RpPrtAdvEmitterChainEndUpdateCB(atomic, emt, data): ...


#
#
#
#

extern RpPrtStdParticleClass *
def RpPrtAdvPClassChainCreate(dataFlag): ...

extern RpPrtStdPropertyTable *
_rpPrtAdvEmitterChainPropTabCreate( void )

extern RpPrtStdPropertyTable *
_rpPrtAdvParticleChainPropTabCreate( void )



#
#
#
#
