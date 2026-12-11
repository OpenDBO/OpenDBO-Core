# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtskinsp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtskinsp.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
