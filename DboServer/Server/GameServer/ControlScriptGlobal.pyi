# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptGlobal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptGlobal.h` (1143 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _CONTROLSCRIPTGLOBALDEFINE_H_  (preprocessor? i barely know her)
_CONTROLSCRIPTGLOBALDEFINE_H_ = True

from NtlVector import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

from AISDefine import *  # noqa: F403 (it is fine)
from WPSDefine import *  # noqa: F403 (it is fine)
from SPSDefine import *  # noqa: F403 (it is fine)
from TQSDefine import *  # noqa: F403 (it is fine)



class eSSD_VARIABLE_TYPE(IntEnum):
    SSD_VARIABLE_INTEGER = auto()
    SSD_VARIABLE_FLOAT = auto()
    SSD_VARIABLE_VECTOR = auto()
    SSD_VARIABLE_NIL = 0xFF

class eSSD_VARIABLE_RESULT(IntEnum):
    SSD_VARIABLE_RESULT_SUCCESS = auto()
    SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH = auto()
    SSD_VARIABLE_RESULT_CAN_NOT_DIVIDE_ZERO = auto()
    SSD_VARIABLE_RESULT_DECLARATION_IS_NOT_VALID = auto()
    SSD_VARIABLE_RESULT_VARIABLE_IS_NOT_VECTOR = auto()
    SSD_VARIABLE_RESULT_VARIABLE_IS_ALREADY_EXIST = auto()
    SSD_VARIABLE_RESULT_VARIABLE_NOT_EXIST = auto()
    SSD_VARIABLE_RESULT_TYPE_COUNT = auto()

def GetSSD_VARIABLE_RESULT_STRING(eResult) -> "char":
    match eResult:
        case SSD_VARIABLE_RESULT_SUCCESS:
            return "success"
            break
        case SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH:
            return "The resulttype mismatch"
            break
        case SSD_VARIABLE_RESULT_CAN_NOT_DIVIDE_ZERO:
            return "You can not divide by zero"
            break
        case SSD_VARIABLE_RESULT_DECLARATION_IS_NOT_VALID:
            return "The declaration is not valid"
            break
        case SSD_VARIABLE_RESULT_VARIABLE_IS_NOT_VECTOR:
            return "The variable is not vector"
            break
        case SSD_VARIABLE_RESULT_VARIABLE_IS_ALREADY_EXIST:
            return "The variable already exist"
            break
        case SSD_VARIABLE_RESULT_VARIABLE_NOT_EXIST:
            return "Variable does not exist"
            break
        case _:
            return "NULL"
            break

    return "NULL"


class eSSD_COMPARE_RESULT(IntEnum):
    SSD_COMPARE_TRUE = auto()
    SSD_COMPARE_FALSE = auto()
    SSD_COMPARE_CANNOT_COMPARE = auto()

class eSSD_VARIABLE_COMPARE_TYPE(IntEnum):
    SSD_VARIABLE_COMPARE_OPERATOR_BIG = auto()
    SSD_VARIABLE_COMPARE_OPERATOR_EQUAL = auto()
    SSD_VARIABLE_COMPARE_OPERATOR_SMALL = auto()
    SSD_VARIABLE_COMPARE_OPERATOR_BIG_EQUAL = auto()
    SSD_VARIABLE_COMPARE_OPERATOR_SMALL_EQUAL = auto()
    SSD_VARIABLE_COMPARE_OPERATOR_NOT_EQUAL = auto()

    MAX_SSD_VARIABLE_COMPARE_OPERATOR_TYPE = auto()
    INVALID_SSD_VARIABLE_COMPARE_OPERATOR_TYPE = 0xFF

class eSSD_FORMULA_FUNCTION_TYPE(IntEnum):
    SSD_FORMULA_FUNCTION_VECTOR = auto()
    SSD_FORMULA_FUNCTION_RANDOMRANGE = auto()
    SSD_FORMULA_FUNCTION_RELATIVECOORD = auto()

    MAX_SSD_FORMULA_FUNCTION = auto()
    INVALID_SSD_FORMULA_FUNCTION = 0xFF

class eSSD_FORMULA_ENTITY_TYPE(IntEnum):
    SSD_FORMULA_ENTITY_CONSTANT = auto()
    SSD_FORMULA_ENTITY_VARNAME = auto()
    SSD_FORMULA_ENTITY_ARITHMETIC = auto()
    SSD_FORMULA_ENTITY_FUNCTION = auto()

    MAX_SSD_FORMULA_ENTITY_TYPE = auto()
    INVALID_SSD_FORMULA_ENTITY_TYPE = 0xFF

class eSSD_FORMULA_ARITHMETIC_TYPE(IntEnum):
    SSD_FORMULA_ARITHMETIC_PLUS = auto()
    SSD_FORMULA_ARITHMETIC_MINUS = auto()
    SSD_FORMULA_ARITHMETIC_MULTIPLE = auto()
    SSD_FORMULA_ARITHMETIC_DIVIDE = auto()
    SSD_FORMULA_ARITHMETIC_BRACKET_OPEN = auto()
    SSD_FORMULA_ARITHMETIC_BRACKET_CLOSE = auto()
    SSD_FORMULA_ARITHMETIC_EQUAL = auto()
    SSD_FORMULA_ARITHMETIC_COMMA = auto()

    MAX_SSD_FORMULA_ARITHMETIC_TYPE = auto()
    INVALID_SSD_FORMULA_ARITHMETIC_TYPE = 0xFF

class eSSD_SCRIPT_TYPE(IntEnum):
    SSD_SCRIPT_TYPE_TS = auto()
    SSD_SCRIPT_TYPE_SPS = auto()
    SSD_SCRIPT_TYPE_TQS = auto()
    SSD_SCRIPT_TYPE_WPS = auto()
    SSD_SCRIPT_TYPE_AIS = auto()
    SSD_SCRIPT_TYPE_NPCSYSTEM = auto()
    INVALID_SSD_SCRIPT_TYPE = 0xFF

class eSSD_EVENT_TYPE(IntEnum):
    SSD_EVENT_MOB_FIGHT_START = 0x0
    SSD_EVENT_MOB_FIGHT_END = 0x0
    SSD_EVENT_NPC_FIGHT_START = 0x0
    SSD_EVENT_NPC_FIGHT_END = 0x0
    INVALID_SSD_EVENT_TYPE = 0xFF

class eSSD_MOB_PAIR_TYPE(IntEnum):
    SSD_MOB_PAIR_TBLIDX = auto()
    SSD_MOB_PAIR_LIST_INDEX = auto()

class eSSD_TARGET_TYPE(IntEnum):
    SSD_TARGET_SELF = auto()
    SSD_TARGET_NPC = auto()
    SSD_TARGET_MOB = auto()
    SSD_TARGET_TRIGGER_OBJECT = auto()

    INVALID_SSD_TARGET_TYPE = 0xFF

class eSSD_TSEVENT_APPLY_TYPE(IntEnum):
    SSD_TSEVENT_APPLY_TYPE_REGISTER_ALL = auto()
    SSD_TSEVENT_APPLY_TYPE_REGISTER_POINT_AREA = auto()
    SSD_TSEVENT_APPLY_TYPE_REGISTER_OBJECT_AREA = auto()
    SSD_TSEVENT_APPLY_TYPE_ALL_POINT_AREA = auto()
    SSD_TSEVENT_APPLY_TYPE_ALL_OBJECT_AREA = auto()

    INVALID_SSD_TSEVENT_APPLY_TYPE = 0xFF


@dataclass  # was a struct
class sSSD_VARIABLE:
    def __init__(self, sVec):
        eType = SSD_VARIABLE_VECTOR
        eResult = SSD_VARIABLE_RESULT_SUCCESS
        sVector.x = sVec.x
        sVector.y = sVec.y
        sVector.z = sVec.z
        nInteger = 0
        fFloat = 0.
    def __init__(self, x, y, z):
        eType = SSD_VARIABLE_VECTOR
        eResult = SSD_VARIABLE_RESULT_SUCCESS
        sVector.x = x
        sVector.y = y
        sVector.z = z
        fFloat = 0.
        nInteger = 0
    def __init__(self, fValue):
        eType = SSD_VARIABLE_FLOAT
        eResult = SSD_VARIABLE_RESULT_SUCCESS
        fFloat = fValue
        nInteger = 0
        sVector.x = 0.
        sVector.y = 0.
        sVector.z = 0.
    def __init__(self, nValue):
        eType = SSD_VARIABLE_INTEGER
        eResult = SSD_VARIABLE_RESULT_SUCCESS
        nInteger = nValue
        fFloat = 0.0
        sVector.x = 0.
        sVector.y = 0.
        sVector.z = 0.
    def __init__(self):
        eType = SSD_VARIABLE_NIL
        eResult = SSD_VARIABLE_RESULT_DECLARATION_IS_NOT_VALID
        nInteger = 0
        fFloat = 0.0
        sVector.x = 0.
        sVector.y = 0.
        sVector.z = 0.

    self.operator = (const sSSD_VARIABLE& variable)
        match eType:
            case SSD_VARIABLE_INTEGER:
                if variable.eType == SSD_VARIABLE_INTEGER:
                    nInteger = variable.nInteger
                elif variable.eType == SSD_VARIABLE_FLOAT:
                    nInteger = floor(variable.fFloat)
                else:
                    eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
            break
            case SSD_VARIABLE_FLOAT:
                if variable.eType == SSD_VARIABLE_INTEGER:
                    fFloat = variable.nInteger
                elif variable.eType == SSD_VARIABLE_FLOAT:
                    fFloat = variable.fFloat
                else:
                    eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
            break
            case SSD_VARIABLE_VECTOR:
                if variable.eType == SSD_VARIABLE_VECTOR:
                    sVector = variable.sVector
                else:
                    eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
            break
            case SSD_VARIABLE_NIL:
                eType = variable.eType

                if eType == SSD_VARIABLE_INTEGER:
                    nInteger = variable.nInteger
                elif eType == SSD_VARIABLE_FLOAT:
                    fFloat = variable.fFloat
                elif eType == SSD_VARIABLE_VECTOR:
                    sVector = variable.sVector
                else:
                    eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
            break

            case _:
                eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
            break

        return *self

    self.operator = (CNtlVector& rValue)
        eType = SSD_VARIABLE_VECTOR
        eResult = SSD_VARIABLE_RESULT_SUCCESS
        sVector.x = rValue.x
        sVector.y = rValue.y
        sVector.z = rValue.z
        return True
    self.operator = (sVECTOR3& sVec)
        eType = SSD_VARIABLE_VECTOR
        eResult = SSD_VARIABLE_RESULT_SUCCESS
        sVector.x = sVec.x
        sVector.y = sVec.y
        sVector.z = sVec.z
        return True
    self.operator = (float fValue)
        eType = SSD_VARIABLE_FLOAT
        eResult = SSD_VARIABLE_RESULT_SUCCESS
        fFloat = fValue
        return True
    self.operator = (int nValue)
        eType = SSD_VARIABLE_INTEGER
        eResult = SSD_VARIABLE_RESULT_SUCCESS
        nInteger = nValue
        return True

    def Declare(self, sVariable) -> None:
        memcpy(self, sVariable, len(sSSD_VARIABLE))

    def Declare(self, type) -> None:
        eType = type
        eResult = SSD_VARIABLE_RESULT_SUCCESS

        if eType == SSD_VARIABLE_INTEGER:
            nInteger = 0
        elif eType == SSD_VARIABLE_FLOAT:
            fFloat = 0.0
        elif eType == SSD_VARIABLE_VECTOR:
            sVector.x = 0.0
            sVector.y = 0.0
            sVector.z = 0.0
        else:
            eType = SSD_VARIABLE_NIL
            eResult = SSD_VARIABLE_RESULT_DECLARATION_IS_NOT_VALID

    def Vector(self, rX, rY, rZ) -> "eSSD_VARIABLE_RESULT":
        if eType != SSD_VARIABLE_VECTOR:
            return SSD_VARIABLE_RESULT_VARIABLE_IS_NOT_VECTOR

        if rX.eType > SSD_VARIABLE_FLOAT:
            return SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
        if rY.eType > SSD_VARIABLE_FLOAT:
            return SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
        if rZ.eType > SSD_VARIABLE_FLOAT:
            return SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH

        sVector.x = (rX.eType == SSD_VARIABLE_INTEGER) ? rX.nInteger : rX.fFloat
        sVector.y = (rY.eType == SSD_VARIABLE_INTEGER) ? rY.nInteger : rY.fFloat
        sVector.z = (rZ.eType == SSD_VARIABLE_INTEGER) ? rZ.nInteger : rZ.fFloat

        return SSD_VARIABLE_RESULT_SUCCESS

    def Compare(self, left, eCompareType, right) -> "eSSD_COMPARE_RESULT":
        fLeft = 0.0
        bResult = False
        fRight = 0.0

        #left
        if left.eType == SSD_VARIABLE_INTEGER:
            fLeft = left.nInteger
        elif left.eType == SSD_VARIABLE_FLOAT:
            fLeft = left.fFloat
        else:
            return SSD_COMPARE_CANNOT_COMPARE
        #right
        if right.eType == SSD_VARIABLE_INTEGER:
            fRight = right.nInteger
        elif right.eType == SSD_VARIABLE_FLOAT:
            fRight = right.fFloat
        else:
            return SSD_COMPARE_CANNOT_COMPARE

        #compare left and right fFloat
        match eCompareType:
            case SSD_VARIABLE_COMPARE_OPERATOR_BIG:
                bResult = fLeft > fRight
                return (bResult == True) ? SSD_COMPARE_TRUE : SSD_COMPARE_FALSE
            break
            case SSD_VARIABLE_COMPARE_OPERATOR_EQUAL:
                bResult = fLeft == fRight
                return (bResult == True) ? SSD_COMPARE_TRUE : SSD_COMPARE_FALSE
            break
            case SSD_VARIABLE_COMPARE_OPERATOR_SMALL:
                bResult = fLeft < fRight
                return (bResult == True) ? SSD_COMPARE_TRUE : SSD_COMPARE_FALSE
            break
            case SSD_VARIABLE_COMPARE_OPERATOR_BIG_EQUAL:
                bResult = fLeft >= fRight
                return (bResult == True) ? SSD_COMPARE_TRUE : SSD_COMPARE_FALSE
            break
            case SSD_VARIABLE_COMPARE_OPERATOR_SMALL_EQUAL:
                bResult = fLeft <= fRight
                return (bResult == True) ? SSD_COMPARE_TRUE : SSD_COMPARE_FALSE
            break
            case SSD_VARIABLE_COMPARE_OPERATOR_NOT_EQUAL:
                bResult = fLeft != fRight
                return (bResult == True) ? SSD_COMPARE_TRUE : SSD_COMPARE_FALSE
            break

            case _:
                break

        return SSD_COMPARE_CANNOT_COMPARE

    def __operator__2b__(self, rVar) -> "sSSD_VARIABLE":
        sTemp: "sSSD_VARIABLE" = None
        sTemp.eType = SSD_VARIABLE_NIL
        sTemp.eResult = SSD_VARIABLE_RESULT_SUCCESS

        match eType:
            case SSD_VARIABLE_INTEGER:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        sTemp.eType = SSD_VARIABLE_INTEGER
                        sTemp.nInteger = nInteger + rVar.nInteger
                    break
                    case SSD_VARIABLE_FLOAT:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = nInteger + rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break
            break

            case SSD_VARIABLE_FLOAT:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = fFloat + rVar.nInteger
                    break
                    case SSD_VARIABLE_FLOAT:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = fFloat + rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break
            break

            case SSD_VARIABLE_VECTOR:
                match rVar.eType:
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_VECTOR
                        sTemp.sVector.x = sVector.x + rVar.sVector.x
                        sTemp.sVector.y = sVector.y + rVar.sVector.y
                        sTemp.sVector.z = sVector.z + rVar.sVector.z
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case _:
                sTemp.eType = SSD_VARIABLE_NIL
                sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                break

        return sTemp

    def __operator__2d__(self, rVar) -> "sSSD_VARIABLE":
        sTemp: "sSSD_VARIABLE" = None
        sTemp.eType = SSD_VARIABLE_NIL
        sTemp.eResult = SSD_VARIABLE_RESULT_SUCCESS

        match eType:
            case SSD_VARIABLE_INTEGER:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        sTemp.eType = SSD_VARIABLE_INTEGER
                        sTemp.nInteger = nInteger - rVar.nInteger
                    break
                    case SSD_VARIABLE_FLOAT:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = nInteger - rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case SSD_VARIABLE_FLOAT:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = fFloat - rVar.nInteger
                    break
                    case SSD_VARIABLE_FLOAT:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = fFloat - rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case SSD_VARIABLE_VECTOR:
                match rVar.eType:
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_VECTOR
                        sTemp.sVector.x = sVector.x - rVar.sVector.x
                        sTemp.sVector.y = sVector.y - rVar.sVector.y
                        sTemp.sVector.z = sVector.z - rVar.sVector.z
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case _:
                sTemp.eType = SSD_VARIABLE_NIL
                sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                break

        return sTemp

    def __operator__2a__(self, rVar) -> "sSSD_VARIABLE":
        sTemp: "sSSD_VARIABLE" = None
        sTemp.eType = SSD_VARIABLE_NIL
        sTemp.eResult = SSD_VARIABLE_RESULT_SUCCESS

        match eType:
            case SSD_VARIABLE_INTEGER:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        sTemp.eType = SSD_VARIABLE_INTEGER
                        sTemp.nInteger = nInteger * rVar.nInteger
                    break
                    case SSD_VARIABLE_FLOAT:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = nInteger * rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_VECTOR
                        sTemp.sVector.x = nInteger * rVar.sVector.x
                        sTemp.sVector.y = nInteger * rVar.sVector.y
                        sTemp.sVector.z = nInteger * rVar.sVector.z
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case SSD_VARIABLE_FLOAT:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = fFloat * rVar.nInteger
                    break
                    case SSD_VARIABLE_FLOAT:
                        sTemp.eType = SSD_VARIABLE_FLOAT
                        sTemp.fFloat = fFloat * rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_VECTOR
                        sTemp.sVector.x = fFloat * rVar.sVector.x
                        sTemp.sVector.y = fFloat * rVar.sVector.y
                        sTemp.sVector.z = fFloat * rVar.sVector.z
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case SSD_VARIABLE_VECTOR:
                match rVar.eType:
                    case SSD_VARIABLE_FLOAT:
                        sTemp.eType = SSD_VARIABLE_VECTOR
                        sTemp.sVector.x = sVector.x * rVar.fFloat
                        sTemp.sVector.y = sVector.y * rVar.fFloat
                        sTemp.sVector.z = sVector.z * rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_VECTOR
                        sTemp.sVector.x = sVector.x * rVar.sVector.x
                        sTemp.sVector.y = sVector.y * rVar.sVector.y
                        sTemp.sVector.z = sVector.z * rVar.sVector.z
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case _:
                sTemp.eType = SSD_VARIABLE_NIL
                sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                break

        return sTemp

    def __operator__2f__(self, rVar) -> "sSSD_VARIABLE":
        sTemp: "sSSD_VARIABLE" = None
        sTemp.eType = SSD_VARIABLE_NIL
        sTemp.eResult = SSD_VARIABLE_RESULT_SUCCESS

        match eType:
            case SSD_VARIABLE_INTEGER:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        if rVar.nInteger:
                            sTemp.eType = SSD_VARIABLE_FLOAT
                            sTemp.fFloat = nInteger / rVar.nInteger
                        else:
                            sTemp.eType = SSD_VARIABLE_NIL
                            sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break
                    case SSD_VARIABLE_FLOAT:
                        if rVar.fFloat == 0.0:
                            sTemp.eType = SSD_VARIABLE_NIL
                            sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        else:
                            sTemp.eType = SSD_VARIABLE_FLOAT
                            sTemp.fFloat = nInteger / rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        if rVar.sVector.x != 0.0 and rVar.sVector.y != 0.0 and rVar.sVector.z != 0.0:
                            sTemp.eType = SSD_VARIABLE_VECTOR
                            sTemp.sVector.x = nInteger / rVar.sVector.x
                            sTemp.sVector.y = nInteger / rVar.sVector.y
                            sTemp.sVector.z = nInteger / rVar.sVector.z
                        else:
                            sTemp.eType = SSD_VARIABLE_NIL
                            sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case SSD_VARIABLE_FLOAT:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        if rVar.nInteger:
                            sTemp.eType = SSD_VARIABLE_FLOAT
                            sTemp.fFloat = fFloat / rVar.nInteger
                        else:
                            sTemp.eType = SSD_VARIABLE_NIL
                            sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break
                    case SSD_VARIABLE_FLOAT:
                        if rVar.fFloat == 0.0:
                            sTemp.eType = SSD_VARIABLE_NIL
                            sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        else:
                            sTemp.eType = SSD_VARIABLE_FLOAT
                            sTemp.fFloat = fFloat / rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        if rVar.sVector.x != 0.0 and rVar.sVector.y != 0.0 and rVar.sVector.z != 0.0:
                            sTemp.eType = SSD_VARIABLE_VECTOR
                            sTemp.sVector.x = fFloat / rVar.sVector.x
                            sTemp.sVector.y = fFloat / rVar.sVector.y
                            sTemp.sVector.z = fFloat / rVar.sVector.z
                        else:
                            sTemp.eType = SSD_VARIABLE_NIL
                            sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case SSD_VARIABLE_VECTOR:
                match rVar.eType:
                    case SSD_VARIABLE_INTEGER:
                        if rVar.nInteger:
                            sTemp.eType = SSD_VARIABLE_VECTOR
                            sTemp.sVector.x = sVector.x / rVar.nInteger
                            sTemp.sVector.y = sVector.y / rVar.nInteger
                            sTemp.sVector.z = sVector.z / rVar.nInteger
                        else:
                            sTemp.eType = SSD_VARIABLE_NIL
                            sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break
                    case SSD_VARIABLE_FLOAT:
                        if rVar.fFloat == 0.0:
                            sTemp.eType = SSD_VARIABLE_NIL
                            sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        else:
                            sTemp.eType = SSD_VARIABLE_VECTOR
                            sTemp.sVector.x = sVector.x / rVar.fFloat
                            sTemp.sVector.y = sVector.y / rVar.fFloat
                            sTemp.sVector.z = sVector.z / rVar.fFloat
                    break
                    case SSD_VARIABLE_VECTOR:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                    break

                    case _:
                        sTemp.eType = SSD_VARIABLE_NIL
                        sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                        break
            break

            case _:
                sTemp.eType = SSD_VARIABLE_NIL
                sTemp.eResult = SSD_VARIABLE_RESULT_TYPE_IS_MISMATCH
                break

        return sTemp

    self.eType: "eSSD_VARIABLE_TYPE" = None
    self.eResult: "eSSD_VARIABLE_RESULT" = None

    union
        nInteger: "int" = None
        fFloat: "float" = None
        sVector: "sVECTOR3" = None

@dataclass  # was a struct
class sSSD_MESSAGE:
    class eDEFINE(IntEnum):
        MAX_MESSAGE_LENGTH = 0x400

    def maxlength(self) -> "int":
        return MAX_MESSAGE_LENGTH

    def buffersize(self) -> "int":
        return 0

    self.szMsg = [None] * MAX_MESSAGE_LENGTH + 1  # was char[MAX_MESSAGE_LENGTH + 1]

@dataclass  # was a struct
class sSSD_VARNAME:
    def __init__(self):
        memset(self, None, len(sSSD_VARNAME))

    self.operator = (const char *szSrc)
        memset(szVarName, None, 32 + 1)
        strncpy_s(szVarName, 32 + 1, szSrc, 32)
        return self

    def str(self) -> "char const":
        return szVarName
    self.szVarName = [None] * 32 + 1  # was char[32 + 1]

@dataclass  # was a struct
class sSSD_FORMULA_DECLARE:
    self.sName: "sSSD_VARNAME" = None
    self.sVariable: "sSSD_VARIABLE" = None

sSSD_FORMULA_ENTITY = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sSSD_FORMULA_FUNCTION:
    self.eFuncType: "eSSD_FORMULA_FUNCTION_TYPE" = None
    self.vecParam: "list" = None

@dataclass  # was a struct
class sSSD_FORMULA_ENTITY:
    self.eEntityType: "eSSD_FORMULA_ENTITY_TYPE" = None
    self.sConstant: "sSSD_VARIABLE" = None
    self.sVarName: "sSSD_VARNAME" = None
    self.eArithmetic: "eSSD_FORMULA_ARITHMETIC_TYPE" = None
    self.sFunction: "sSSD_FORMULA_FUNCTION" = None

@dataclass  # was a struct
class sSSD_FORMULA:
    self.operator = (const sSSD_FORMULA& __that)
        sResult = __that.sResult
        vecEntities = __that.vecEntities
        return (*self)

    self.sResult: "sSSD_VARNAME" = None
    self.vecEntities: "list" = None


@dataclass  # was a struct
class sSSD_MOB_PAIR:
    self.tblidx: "TBLIDX" = None
    self.ePairType: "eSSD_MOB_PAIR_TYPE" = None

    union
        pairTblidx: "TBLIDX" = None
        pairIndex: "BYTE" = None

def GetSSD_VARIABLEString(rVariable, nBufferSize, szBuffer) -> None:
    match rVariable.eType:
        case SSD_VARIABLE_INTEGER:
            sprintf_s(szBuffer, nBufferSize, "%d", rVariable.nInteger)
            break
        case SSD_VARIABLE_FLOAT:
            sprintf_s(szBuffer, nBufferSize, "%f", rVariable.fFloat)
            break
        case SSD_VARIABLE_VECTOR:
            sprintf_s(szBuffer, nBufferSize, "(%f,%f,%f)", rVariable.sVector.x, rVariable.sVector.y, rVariable.sVector.z)
            break

        case _:
            sprintf_s(szBuffer, nBufferSize, "error state : %d", rVariable.eType)
            break

def GetString_SSD_FORMULA_ENTITY(sEntity, nBufferSize, szBuffer) -> None:
    match sEntity.eEntityType:
        case 0:
            GetSSD_VARIABLEString(sEntity.sConstant, nBufferSize, szBuffer)
            break
        case 1:
            sprintf_s(szBuffer, nBufferSize, "%s", sEntity.sVarName.szVarName)
        break
        case 2:
            sprintf_s(szBuffer, nBufferSize, "Arithmetic[%d]", sEntity.eArithmetic)
            break
        case 3:
            sprintf_s(szBuffer, nBufferSize, "Function[%d]", sEntity.sFunction.eFuncType)
            break
        case _:
            sprintf_s(szBuffer, nBufferSize, "error state : %d", sEntity.eEntityType)
            break

#bool GetSvrScrEntity(sSSD_FORMULA_ENTITY& rEntity, std::string& rSrc, sSSD_MESSAGE& errmsg)
#{
#	return false;
#}


class eSSL_TYPE(IntEnum):
    SSL_PRINT = auto()
    SSL_DBGINFO = auto()
    SSL_WARNING = auto()
    SSL_ERROR = auto()
    SSL_SYSTEMERROR = auto()

    SSL_TYPE_COUNT = auto()
    INVALID_SSL_TYPE = 0xFF


class eBOTCONTROLID(IntEnum):
    BOTCONTROL_ENTER = 0x0
    BOTCONTROL_SPAWN = 0x1
    BOTCONTROL_IDLE = 0x2
    BOTCONTROL_FIGHT = 0x3
    BOTCONTROL_BATTLESCENE = 0x4
    BOTCONTROL_FAINT = 0x5
    BOTCONTROL_TELEPORTING = 0x6
    BOTCONTROL_DESPAWN = 0x7
    BOTCONTROL_LEAVE = 0x8
    BOTCONTROL_RETURN = 0x9
    BOTCONTROL_FIRSTPROC_LIST = 0xA
    BOTCONTROL_ACTION_LEAVE = 0xB
    BOTCONTROL_ACTION_WAIT = 0xC
    BOTCONTROL_ACTION_SITDOWN = 0xD
    BOTCONTROL_ACTION_DESTMOVE = 0xE
    BOTCONTROL_ACTION_NAVMOVE = 0xF
    BOTCONTROL_ACTION_WANDERMOVE = 0x10
    BOTCONTROL_ACTION_ROTATE = 0x11
    BOTCONTROL_ACTION_EMOTION = 0x12
    BOTCONTROL_ACTION_ATTACK = 0x13
    BOTCONTROL_ACTION_CHASE = 0x14
    BOTCONTROL_ACTION_DIALOG = 0x15
    BOTCONTROL_ACTION_DIRECT_PLAY = 0x16
    BOTCONTROL_ACTION_DIRECT_TURNING = 0x17
    BOTCONTROL_ACTION_SET_CHAR_CONDITION = 0x18
    BOTCONTROL_ACTION_SEND_SPS_EVENT = 0x19
    BOTCONTROL_ACTION_ESCORT = 0x1A
    BOTCONTROL_ACTION_SKILL_USE = 0x1B
    BOTCONTROL_RANGED_ATTACK_MOVE = 0x1C
    BOTCONTROL_ACTION_RETREAT = 0x1D
    BOTCONTROL_ACTION_LOOK = 0x1E
    BOTCONTROL_ACTION_TIMID = 0x1F
    BOTCONTROL_ACTION_FLEE = 0x20
    BOTCONTROL_ACTION_TERROR = 0x21
    BOTCONTROL_ACTION_ADDMOB = 0x22
    BOTCONTROL_ACTION_SPSEND = 0x23
    BOTCONTROL_ACTION_TARGETFIXATTACK = 0x24
    BOTCONTROL_ACTION_CHANGEAIBITFLAG = 0x25
    BOTCONTROL_ACTION_CHANGE_TIMID_ATTRIBUTE = 0x26
    BOTCONTROL_ACTION_CHANGE_CHAR_ATTRIBUTE = 0x27
    BOTCONTROL_ACTION_CHANGE_NPC_ATTRIBUTE = 0x28
    BOTCONTROL_ACTION_WANDER = 0x29
    BOTCONTROL_ACTION_FIXLOC = 0x2A
    BOTCONTROL_ACTION_FOLLOW = 0x2B
    BOTCONTROL_ACTION_ESCORT_FOLLOW = 0x2C
    BOTCONTROL_ACTION_SCENE_PLAY = 0x2D
    BOTCONTROL_ACTION_PATROL_WAIT = 0x2E
    BOTCONTROL_ACTION_PET_FOLLOW = 0x2F
    BOTCONTROL_ACTION_PATROL = 0x30
    BOTCONTROL_ACTION_RETURNMOVE = 0x31
    BOTCONTROL_ACTION_FOLLOW_MOVE = 0x32
    BOTCONTROL_ACTION_FUNCTION = 0x33
    BOTCONTROL_ACTION_SEND_ESCORT_EVENT_TO_TS = 0x34
    BOTCONTROL_ACTION_SEND_EVENT_TO_TQS = 0x35
    BOTCONTROL_ACTION_SPS_SEND_EVENT_TO_WPS = 0x36
    BOTCONTROL_ACTION_AIS_SEND_EVENT_TO_WPS = 0x37
    BOTCONTROL_ACTION_AIS_SEND_EVENT_TO_TQS = 0x38
    BOTCONTROL_ACTION_SPS_SEND_EVENT_TO_TS = 0x39
    BOTCONTROL_ACTION_SPS_SEND_EVENT = 0x3A
    BOTCONTROL_ACTION_CLEAR_SPS_EVENT = 0x3B
    BOTCONTROL_ACTION_CALCULATE = 0x3C
    BOTCONTROL_CONDITION_WAIT = 0x3D
    BOTCONTROL_CONDITION_ATTACK_TARGET = 0x3E
    BOTCONTROL_CONDITION_SCAN_TARGET = 0x3F
    BOTCONTROL_CONDITION_FLEE = 0x40
    BOTCONTROL_CONDITION_FACING = 0x41
    BOTCONTROL_CONDITION_SPEECH = 0x42
    BOTCONTROL_CONDITION_COMEBACK = 0x43
    BOTCONTROL_CONDITION_RANGED_ATTACK = 0x44
    BOTCONTROL_CONDITION_SKILL_USE = 0x45
    BOTCONTROL_CONDITION_ALLIANCE_HELPME = 0x46
    BOTCONTROL_CONDITION_RETREAT = 0x47
    BOTCONTROL_CONDITION_TIMID = 0x48
    BOTCONTROL_CONDITION_TERROR = 0x49
    BOTCONTROL_CONDITION_CONFUSION = 0x4A
    BOTCONTROL_CONDITION_FOLLOW_TELEPORT = 0x4B
    BOTCONTROL_CONDITION_PET_FOLLOW = 0x4C
    BOTCONTROL_CONDITION_PET_FOLLOW_TELEPORT = 0x4D
    BOTCONTROL_CONDITION_DEFEND = 0x4E
    BOTCONTROL_CONDITION_HIMSELFCHECK = 0x4F
    BOTCONTROL_CONDITION_NONBATTLEACTIONPATTERNSET = 0x50
    BOTCONTROL_CONDITION_SCAN = 0x51
    BOTCONTROL_CONDITION_CHILD = 0x52
    BOTCONTROL_CONDITION_SPS_RECV_EVENT_FROM_TS = 0x53
    BOTCONTROL_CONDITION_SPS_RECV_EVENT_FROM_WPS = 0x54
    BOTCONTROL_CONDITION_SPS_RECV_EVENT_FROM_ITEM = 0x55
    BOTCONTROL_CONDITION_AIS_RECV_EVENT_FROM_WPS = 0x56
    BOTCONTROL_CONDITION_AIS_RECV_EVENT_FROM_TQS = 0x57
    BOTCONTROL_CONDITION_OUT_OF_NEST = 0x58
    BOTCONTROL_CONDITION_REGISTER_BATTLE_SCENE = 0x59
    BOTCONTROL_CONDITION_BS_CONDITION = 0x5A
    BOTCONTROL_CONDITION_BS_CONDITION_GROUP = 0x5B
    BOTCONTROL_CONDITION_BS_FLOW = 0x5C
    BOTCONTROL_CONDITION_BS_CHECK_LP = 0x5D
    BOTCONTROL_CONDITION_BS_CHECK_MOBGROUP = 0x5E
    BOTCONTROL_CONDITION_BS_CHECK_NPC = 0x5F

    MAX_BOTCONTROLID = 0x60
    INVALID_BOTCONTROLID = 0x60



class eBOT_ACTIONSTATUS(IntEnum):
    BOT_ACTIONSTATUS_PLAYSCENE = 0x0
    BOT_ACTIONSTATUS_WANDER = 0x1
    BOT_ACTIONSTATUS_FIXLOC = 0x2
    BOT_ACTIONSTATUS_PATROL = 0x3
    BOT_ACTIONSTATUS_FOLLOW = 0x4
    BOT_ACTIONSTATUS_FACING = 0x5
    BOT_ACTIONSTATUS_TERROR = 0x6
    BOT_ACTIONSTATUS_CONFUSED = 0x7
    BOT_ACTIONSTATUS_TIMID_MOVE = 0x8
    BOT_ACTIONSTATUS_OUT_OF_NEST = 0x9
    BOT_ACTIONSTATUS_PET_FOLLOW = 0xA
    BOT_ACTIONSTATUS_DOING_BATTLE = 0xB
    BOT_ACTIONSTATUS_DOING_RETURN = 0xC






# #endif
