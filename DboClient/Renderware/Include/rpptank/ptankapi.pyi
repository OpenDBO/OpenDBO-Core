# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpptank/ptankapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpptank/ptankapi.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# ptankapi.h :
#
# This header is exclusively for generation of the rpptank.h API header
# using the inline tool.

# RWPUBLIC

# #ifndef RPPTANK_H  (preprocessor? i barely know her)
RPPTANK_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from ptank import *  # noqa: F403 (it is fine)

from ptankplatform import *  # noqa: F403 (it is fine)

# #endif /* RPPTANK_H */

# RWPUBLICEND
