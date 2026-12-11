# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/prtadvapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/prtadvapi.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# prtadvapi.h :
#
# This header is exclusively for generation of the rpprtstd.h API header
# using the inline tool.

# RWPUBLIC

# #ifndef RPPRTADV_H  (preprocessor? i barely know her)
RPPRTADV_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)


from prtadv import *  # noqa: F403 (it is fine)

from prtadvplatform import *  # noqa: F403 (it is fine)

# #endif /* RPPRTADV_H */

# RWPUBLICEND
