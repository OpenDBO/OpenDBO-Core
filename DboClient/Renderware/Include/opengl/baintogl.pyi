# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/baintogl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/opengl/baintogl.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baintogl.h                                                    *
# *
# Purpose : OpenGL device handling                                        *
# *

# #if !defined(RWINTOGL_H)  (preprocessor? i barely know her)
RWINTOGL_H = True

#
# Includes
from badevice import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)

#
# Defines
# Z buffer near and far values
rwOGLNEARSCREENZ = ((0.0))
rwOGLFARSCREENZ = ((-65535.0))


#
# Global Types

# #if defined(__cplusplus)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined(__cplusplus) */

    #
    # Globals


    #
    # Function prototypes

    # Opening/Closing
    void: "extern" = None
    _rwOpenGLClose( void )

    RwBool: "extern" = None
    _rwOpenGLOpen( void )

    # #if defined(__cplusplus)
# #endif /* defined(__cplusplus) */

# #endif /* !defined(RWINTOGL_H) */
