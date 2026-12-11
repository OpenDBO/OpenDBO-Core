# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamstatic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamstatic.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMSTATIC_H  (preprocessor? i barely know her)
TEAMSTATIC_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Variables -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
extern RpAtomic *
_rpTeamStaticAttachCustomPipeline(RpAtomic *atomic)

RwBool: "extern" = None
_rpTeamStaticCustomPipelineCreate(void)

void: "extern" = None
_rpTeamStaticCustomPipelineDestroy(void)

extern RxPipeline *
_rpTeamStaticGetCustomPipeline(void)

# #endif /* TEAMSTATIC_H */
