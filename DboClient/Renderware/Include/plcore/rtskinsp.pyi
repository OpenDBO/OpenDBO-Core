# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtskinsp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtskinsp.h` (58 lines of C++)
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
# Module  :                                                               *
# *
# Purpose :                                                               *
# *

# RWPUBLIC

# #ifndef RTSKINSP_H  (preprocessor? i barely know her)
RTSKINSP_H = True

#
# \defgroup rtskinsplit RtSkinSplit
# \ingroup skinning
#
# Skin Splitting Toolkit for RenderWare Graphics.

#
# Includes
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

#
# Defines

#
# Global Types

#
# Global variables (across program)

#
# Function prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cpluscplus */

    extern RpAtomic *
    RtSkinSplitAtomicSplitGeometry( RpAtomic *atomic, RwUInt32 boneLimit )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* RTSKINSP_H */

# RWPUBLICEND
