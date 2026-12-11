# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d9/teamrenderd3d9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d9/teamrenderd3d9.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMRENDERD3D9_H  (preprocessor? i barely know her)
TEAMRENDERD3D9_H = True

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

# #endif /* TEAMRENDERD3D9_H */
