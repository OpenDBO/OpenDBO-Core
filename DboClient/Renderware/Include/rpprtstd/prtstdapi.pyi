# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/prtstdapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/prtstdapi.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# prtstdapi.h :
#
# This header is exclusively for generation of the rpprtstd.h API header
# using the inline tool.

# RWPUBLIC

# #ifndef RPPRTSTD_H  (preprocessor? i barely know her)
RPPRTSTD_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)


from prtstd import *  # noqa: F403 (it is fine)

from prtstdplatform import *  # noqa: F403 (it is fine)

# #endif /* RPPRTSTD_H */

# RWPUBLICEND
