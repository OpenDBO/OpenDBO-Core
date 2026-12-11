# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlCCBD.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlCCBD.cpp` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlCCBD import *  # noqa: F403 (it is fine)



def IsCCBDBossStage(byStage) -> "bool":
    match byStage:
        case 5:
            case 10:
                case 15:
                    case 20:
                        case 25:
                            case 30:
                                case 35:
                                    case 40:
                                        case 45:
                                            case 50:
                                                case 55:
                                                    case 60:
                                                        case 65:
                                                            case 70:
                                                                case 75:
                                                                    case 80:
                                                                        case 85:
                                                                            case 90:
                                                                                case 95:
                                                                                    case 100:
                                                                                        case 105:
                                                                                            case 110:
                                                                                                case 115:
                                                                                                    case 120:
                                                                                                        case 125:
                                                                                                            case 130:
                                                                                                                case 135:
                                                                                                                    case 140:
                                                                                                                        case 145:
                                                                                                                            case 150:
                                                                                                                                return True
                                                                                                                                break

        case _:
            return False
            break
