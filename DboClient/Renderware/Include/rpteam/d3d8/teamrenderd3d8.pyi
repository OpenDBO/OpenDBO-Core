# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamrenderd3d8.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamrenderd3d8.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMRENDERD3D8_H  (preprocessor? i barely know her)
TEAMRENDERD3D8_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Private Variables -----------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================
extern const RpTeam *
_rpTeamRender(const RpTeam *team)

extern RpAtomic *
_rpTeamShadowRenderAtomic( RpAtomic *atomic, RpTeamPlayer *player )

# #endif /* TEAMRENDERD3D8_H */
