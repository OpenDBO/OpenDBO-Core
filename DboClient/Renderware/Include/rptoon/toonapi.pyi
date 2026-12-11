# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/toonapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rptoon/toonapi.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   toonapi.h                                                  -*
# -                                                                         -*
# -  Purpose :   Contains a list of files to parse to build documentation.  -*
# -                                                                         -*
# ===========================================================================

# RWPUBLIC
# #ifndef RPTOON_H  (preprocessor? i barely know her)
RPTOON_H = True

#
# \defgroup rptoon RpToon
# \ingroup fxpack
#
# Toon Plugin for RenderWare.

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from toonink import *  # noqa: F403 (it is fine)
from toonpaint import *  # noqa: F403 (it is fine)
from toonmaterial import *  # noqa: F403 (it is fine)
from toongeo import *  # noqa: F403 (it is fine)
from toon import *  # noqa: F403 (it is fine)

# Platform specific
from toonplatform import *  # noqa: F403 (it is fine)

# #endif /* RPTOON_H */
# RWPUBLICEND
