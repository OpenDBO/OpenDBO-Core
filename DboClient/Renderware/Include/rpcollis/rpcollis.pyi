# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcollis/rpcollis.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpcollis/rpcollis.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    rpcollis.h
# Purpose: Top level file for SDK header generation using inline tool

# RWPUBLIC

#
#
# File :     rpcollis.h
#
# Abstract : Renderware Graphics Collision Plugin.
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2003 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #ifndef RPCOLLIS_H  (preprocessor? i barely know her)
RPCOLLIS_H = True

#
# Include files

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpcollis.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

from ctdata import *  # noqa: F403 (it is fine)
from ctbuild import *  # noqa: F403 (it is fine)
from ctquery import *  # noqa: F403 (it is fine)

from colldata import *  # noqa: F403 (it is fine)
from collbuild import *  # noqa: F403 (it is fine)
from collquery import *  # noqa: F403 (it is fine)

# #endif /* RPCOLLIS_H */

# RWPUBLICEND
