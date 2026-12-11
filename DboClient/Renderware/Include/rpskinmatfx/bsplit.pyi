# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfx/bsplit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfx/bsplit.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef BSPLIT_H  (preprocessor? i barely know her)
BSPLIT_H = True

#
# Includes
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI


from skin import *  # noqa: F403 (it is fine)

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

    extern RwStream *
    _rpSkinSplitDataStreamWrite( RwStream * stream, const RpSkin *skin )

    extern RwStream *
    _rpSkinSplitDataStreamRead( RwStream * stream, RpSkin *skin )

    RwInt32: "extern" = None
    _rpSkinSplitDataStreamGetSize( const RpSkin *skin )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* BSPLIT_H */
