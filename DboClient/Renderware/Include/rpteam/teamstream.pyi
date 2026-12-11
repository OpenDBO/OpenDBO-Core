# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamstream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamstream.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMSTREAM_H  (preprocessor? i barely know her)
TEAMSTREAM_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwUInt32: "extern" = None
    _rpTeamStreamGetSize(const RpTeam *team)

    extern RpTeam *
    _rpTeamStreamRead(RwStream *stream, RpTeamDictionary *dictionary)

    extern RwStream *
    _rpTeamStreamWrite(const RpTeam *team, RwStream *stream)

    RwUInt32: "extern" = None
    _rpTeamDictionaryStreamGetSize(const RpTeamDictionary *dictionary)

    extern RpTeamDictionary *
    _rpTeamDictionaryStreamRead(RwStream *stream)

    extern RwStream *
    _rpTeamDictionaryStreamWrite(const RpTeamDictionary *dictionary, RwStream *stream)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* TEAMSTREAM_H */
