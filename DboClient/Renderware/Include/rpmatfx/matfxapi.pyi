# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/matfxapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/matfxapi.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# matfxapi.h :
#
# This header is exclusively for generation of the rpmatfx.h API header
# using the inline tool.

# RWPUBLIC

# #ifndef RPMATFX_H  (preprocessor? i barely know her)
RPMATFX_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from matfx import *  # noqa: F403 (it is fine)

from matfxplatform import *  # noqa: F403 (it is fine)

# #endif /* RPMATFX_H */

# RWPUBLICEND
