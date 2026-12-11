# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/toonapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/toonapi.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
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
