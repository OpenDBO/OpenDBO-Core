# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Expat/ascii.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Expat/ascii.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 1998, 1999 Thai Open Source Software Center Ltd
# See the file COPYING for copying permission.

ASCII_A = 0x41
ASCII_B = 0x42
ASCII_C = 0x43
ASCII_D = 0x44
ASCII_E = 0x45
ASCII_F = 0x46
ASCII_G = 0x47
ASCII_H = 0x48
ASCII_I = 0x49
ASCII_J = 0x4A
ASCII_K = 0x4B
ASCII_L = 0x4C
ASCII_M = 0x4D
ASCII_N = 0x4E
ASCII_O = 0x4F
ASCII_P = 0x50
ASCII_Q = 0x51
ASCII_R = 0x52
ASCII_S = 0x53
ASCII_T = 0x54
ASCII_U = 0x55
ASCII_V = 0x56
ASCII_W = 0x57
ASCII_X = 0x58
ASCII_Y = 0x59
ASCII_Z = 0x5A

ASCII_a = 0x61
ASCII_b = 0x62
ASCII_c = 0x63
ASCII_d = 0x64
ASCII_e = 0x65
ASCII_f = 0x66
ASCII_g = 0x67
ASCII_h = 0x68
ASCII_i = 0x69
ASCII_j = 0x6A
ASCII_k = 0x6B
ASCII_l = 0x6C
ASCII_m = 0x6D
ASCII_n = 0x6E
ASCII_o = 0x6F
ASCII_p = 0x70
ASCII_q = 0x71
ASCII_r = 0x72
ASCII_s = 0x73
ASCII_t = 0x74
ASCII_u = 0x75
ASCII_v = 0x76
ASCII_w = 0x77
ASCII_x = 0x78
ASCII_y = 0x79
ASCII_z = 0x7A

ASCII_0 = 0x30
ASCII_1 = 0x31
ASCII_2 = 0x32
ASCII_3 = 0x33
ASCII_4 = 0x34
ASCII_5 = 0x35
ASCII_6 = 0x36
ASCII_7 = 0x37
ASCII_8 = 0x38
ASCII_9 = 0x39

ASCII_TAB = 0x09
ASCII_SPACE = 0x20
ASCII_EXCL = 0x21
ASCII_QUOT = 0x22
ASCII_AMP = 0x26
ASCII_APOS = 0x27
ASCII_MINUS = 0x2D
ASCII_PERIOD = 0x2E
ASCII_COLON = 0x3A
ASCII_SEMI = 0x3B
ASCII_LT = 0x3C
ASCII_EQUALS = 0x3D
ASCII_GT = 0x3E
ASCII_LSQB = 0x5B
ASCII_RSQB = 0x5D
ASCII_UNDERSCORE = 0x5F
