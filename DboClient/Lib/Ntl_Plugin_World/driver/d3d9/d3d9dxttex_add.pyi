# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9dxttex_add.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9dxttex_add.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d9dxttex.h                                                  *
# *
# Purpose : D3D9 DXT texture support                                      *
# *

# #ifndef D3D9DXTTEX_ADD_H  (preprocessor? i barely know her)
D3D9DXTTEX_ADD_H = True

#
# Includes
from ......os.win.ostypes import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

#
# Global variables (across program)
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    g_DXT1AlphaChecker: "RwBool" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */



# #endif /* D3D9DXTTEX_H */
