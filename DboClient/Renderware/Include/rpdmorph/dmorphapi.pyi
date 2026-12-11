# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdmorph/dmorphapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpdmorph/dmorphapi.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   dmorphapi.h                                                -*
# -                                                                         -*
# -  Purpose :   Contains a list of files to parse to build documentation.  -*
# -                                                                         -*
# ===========================================================================

# RWPUBLIC
# #ifndef RPDMORPH_H  (preprocessor? i barely know her)
RPDMORPH_H = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

# #if ((defined(GCN_DRVMODEL_H) || \
defined(XBOX_DRVMODEL_H)))
from dmorphplatformapi import *  # noqa: F403 (it is fine)
# #endif

from dmorph import *  # noqa: F403 (it is fine)
from dmphanim import *  # noqa: F403 (it is fine)
from dmphintp import *  # noqa: F403 (it is fine)
from dmphgeom import *  # noqa: F403 (it is fine)

# #endif /* RPDMORPH_H */
# RWPUBLICEND
