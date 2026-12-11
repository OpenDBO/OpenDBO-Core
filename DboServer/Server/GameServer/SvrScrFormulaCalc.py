# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrFormulaCalc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SvrScrFormulaCalc.cpp` (343 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SvrScrFormulaCalc import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)


def __init__(self, pControlSate):
    super().__init__()  # was a C++ initializer list: CSvrScrVariableContainer(pControlSate)
    Init()
def __init__(self, pScriptNode):
    super().__init__()  # was a C++ initializer list: CSvrScrVariableContainer(pScriptNode)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this



def Init(self) -> None:
    memset(m_szMsg, 0, len(m_szMsg))

def Calculate(self, rFormula) -> "bool":
    vecStack: "list" = None
    sVariable: "sSSD_VARIABLE" = None

    it = rFormula.vecEntities.begin()
    #	printf("rFormula.vecEntities xsdsfd size %u \n", rFormula.vecEntities.size());
    while True:
        if it == rFormula.vecEntities.end():
            if vecStack.size() != 1 or vecStack[0].eEntityType:
                sprintf_s(m_szMsg, len(m_szMsg), "idk what error. vecStack.size() %I64u, vecStack[0].eEntityType %u", vecStack.size(), vecStack[0].eEntityType)
                return False
            else:
                eResult = UpdateVariable(rFormula.sResult.str(), vecStack[0].sConstant)
                if eResult == SSD_VARIABLE_RESULT_SUCCESS:
                    return True
                else:
                    sprintf_s(m_szMsg, len(m_szMsg), "'%s' eResult: %u %s", rFormula.sResult.str(), eResult, GetSSD_VARIABLE_RESULT_STRING(eResult))
                    return False

        sEntity = *it

        #	printf("adsadsadad sVarName '%s' sEntity.eEntityType %u \n", sEntity.sVarName.str(), sEntity.eEntityType);

        match sEntity.eEntityType:
            case SSD_FORMULA_ENTITY_CONSTANT:
                vecStack.push_back(sEntity)
            break

            case SSD_FORMULA_ENTITY_VARNAME:
                pVar = GetVariable(sEntity.sVarName.str())
                if not pVar:
                    sprintf_s(m_szMsg, len(m_szMsg), "GetVariable is null. VarName '%s'", sEntity.sVarName.str())
                    return False

                sVarEntity: "sSSD_FORMULA_ENTITY" = None
                sVarEntity.eEntityType = SSD_FORMULA_ENTITY_CONSTANT
                sVarEntity.sConstant.Declare(pVar.eType)
                sVarEntity.sConstant = *pVar

                vecStack.push_back(sVarEntity)
            break

            case SSD_FORMULA_ENTITY_ARITHMETIC:
                if vecStack.size() < 2:
                    sprintf_s(m_szMsg, len(m_szMsg), "invalid formula")
                    return False
                match sEntity.eArithmetic:
                    case SSD_FORMULA_ARITHMETIC_PLUS:
                        sVariable.Declare(vecStack[vecStack.size() - 2].sConstant + vecStack[vecStack.size() - 1].sConstant)
                        break

                    case SSD_FORMULA_ARITHMETIC_MINUS:
                        sVariable.Declare(vecStack[vecStack.size() - 2].sConstant - vecStack[vecStack.size() - 1].sConstant)
                        break

                    case SSD_FORMULA_ARITHMETIC_MULTIPLE:
                        sVariable.Declare(vecStack[vecStack.size() - 2].sConstant * vecStack[vecStack.size() - 1].sConstant)
                        break

                    case SSD_FORMULA_ARITHMETIC_DIVIDE:
                        sVariable.Declare(vecStack[vecStack.size() - 2].sConstant / vecStack[vecStack.size() - 1].sConstant)
                        break

                    case _:
                        sprintf_s(m_szMsg, len(m_szMsg), "invalid formula(2)")
                        return False
                    break

                if sVariable.eResult:
                    sprintf_s(m_szMsg, len(m_szMsg), "yy %s", GetSSD_VARIABLE_RESULT_STRING(sVariable.eResult))
                    return False

                vecStack.pop_back()
                vecStack.pop_back()

                sVarEntity: "sSSD_FORMULA_ENTITY" = None
                sVarEntity.eEntityType = SSD_FORMULA_ENTITY_CONSTANT
                sVarEntity.sConstant.Declare(sVariable)

                vecStack.push_back(sVarEntity)
            break

            case SSD_FORMULA_ENTITY_FUNCTION:
                match sEntity.sFunction.eFuncType:
                    case SSD_FORMULA_FUNCTION_VECTOR:
                        if sEntity.sFunction.vecParam.size() != 3:
                            sprintf_s(m_szMsg, len(m_szMsg), "vector parameter is invalid. param count[%I64u]", sEntity.sFunction.vecParam.size())
                            return False

                        rX: "sSSD_VARIABLE" = None
                        rY: "sSSD_VARIABLE" = None
                        rZ: "sSSD_VARIABLE" = None

                        if not ConvertVariable(rX, sEntity.sFunction.vecParam[0]):
                            return False
                        if not ConvertVariable(rY, sEntity.sFunction.vecParam[1]):
                            return False
                        if not ConvertVariable(rZ, sEntity.sFunction.vecParam[2]):
                            return False

                        sVarEntity: "sSSD_FORMULA_ENTITY" = None
                        sVarEntity.eEntityType = SSD_FORMULA_ENTITY_CONSTANT
                        sVarEntity.sConstant.Declare(SSD_VARIABLE_VECTOR)

                        eResult = sVarEntity.sConstant.Vector(rX, rY, rZ)
                        if eResult:
                            sprintf_s(m_szMsg, len(m_szMsg), "vector make is fail.(%s)", GetSSD_VARIABLE_RESULT_STRING(eResult))
                            return False

                        vecStack.push_back(sVarEntity)
                    break

                    case SSD_FORMULA_FUNCTION_RANDOMRANGE:
                        if sEntity.sFunction.vecParam.size() != 2:
                            sprintf_s(m_szMsg, len(m_szMsg), "vector parameter is invalid. param count[%I64u]", sEntity.sFunction.vecParam.size())
                            return False

                        sRelaiveCoord = [None] * 2  # was sSSD_VARIABLE[2]

                        for j in range(0, 2):
                            if not ConvertVariable(sRelaiveCoord[j], sEntity.sFunction.vecParam[j]):
                                return False

                        sVarEntity: "sSSD_FORMULA_ENTITY" = None
                        sVarEntity.eEntityType = SSD_FORMULA_ENTITY_CONSTANT
                        sVarEntity.sConstant.Declare(SSD_VARIABLE_INTEGER)

                        for j in range(0, 2):
                            if &sRelaiveCoord[j] == None:
                                buff = [None] * 129  # was char[129]
                                GetString_SSD_FORMULA_ENTITY(sEntity.sFunction.vecParam[j], 129, buff)

                                sprintf_s(m_szMsg, len(m_szMsg), "o %s", buff)
                                return False

                        sVarEntity.sConstant = RandomRange(sRelaiveCoord[0].nInteger, sRelaiveCoord[1].nInteger)
                        vecStack.push_back(sVarEntity)
                        #	printf("lelele push back random range %i (%i %i)\n", sVarEntity.sConstant.nInteger, sRelaiveCoord[0].nInteger, sRelaiveCoord[1].nInteger);
                    break

                    case SSD_FORMULA_FUNCTION_RELATIVECOORD:
                        if sEntity.sFunction.vecParam.size() != 4:
                            sprintf_s(m_szMsg, len(m_szMsg), "vector parameter is invalid. param count[%I64u]", sEntity.sFunction.vecParam.size())
                            return False

                        sRelaiveCoord = [None] * 4  # was sSSD_VARIABLE[4]

                        for j in range(0, 4):
                            if not ConvertVariable(sRelaiveCoord[j], sEntity.sFunction.vecParam[j]):
                                return False

                        if sRelaiveCoord[0].eType != SSD_VARIABLE_VECTOR:
                            sprintf_s(m_szMsg, len(m_szMsg), "sRelaiveCoord[0].eType %u != SSD_VARIABLE_VECTOR", sRelaiveCoord[0].eType)
                            return False
                        if sRelaiveCoord[1].eType != SSD_VARIABLE_VECTOR:
                            sprintf_s(m_szMsg, len(m_szMsg), "sRelaiveCoord[1].eType %u != SSD_VARIABLE_VECTOR", sRelaiveCoord[1].eType)
                            return False
                        if sRelaiveCoord[2].eType != SSD_VARIABLE_INTEGER:
                            sprintf_s(m_szMsg, len(m_szMsg), "sRelaiveCoord[2].eType %u != SSD_VARIABLE_INTEGER", sRelaiveCoord[2].eType)
                            return False
                        if sRelaiveCoord[3].eType != SSD_VARIABLE_INTEGER and sRelaiveCoord[3].eType != SSD_VARIABLE_FLOAT:
                            sprintf_s(m_szMsg, len(m_szMsg), "sRelaiveCoord[3].eType %u != SSD_VARIABLE_INTEGER || SSD_VARIABLE_FLOAT", sRelaiveCoord[3].eType)
                            return False


                        sVarEntity: "sSSD_FORMULA_ENTITY" = None
                        sVarEntity.eEntityType = SSD_FORMULA_ENTITY_CONSTANT
                        sVarEntity.sConstant.Declare(SSD_VARIABLE_VECTOR)

                        # 0 = vector(loc), 1 = vector(dir), 2 = int(angle), 3 = float
                        CNtlVector vLoc(sRelaiveCoord[0].sVector), vDir(sRelaiveCoord[1].sVector), vNewDir

                        if not vDir.SafeNormalize():
                            vDir.x = 1.0
                            vDir.z = 0

                        sSSD_VARIABLE sVarInt(0)
                        sVarInt = sRelaiveCoord[2].nInteger
                        sSSD_VARIABLE sVarFloat(0.0)
                        sVarFloat = sRelaiveCoord[3].fFloat + sRelaiveCoord[3].nInteger

                        RotateVector(vNewDir, vDir, sVarInt.nInteger)
                        vLoc += vNewDir * sVarFloat.fFloat

                        #	printf("vLoc %f %f %f, vDir %f %f %f, vNewDir %f %f %f \n", vLoc.x, vLoc.y, vLoc.z, vDir.x, vDir.y, vDir.z, vNewDir.x, vNewDir.y, vNewDir.z);

                        sVarEntity.sConstant = vLoc
                        vecStack.push_back(sVarEntity)
                    break

                    case _:
                        sprintf_s(m_szMsg, len(m_szMsg), "not registered function. function type[%d]", sEntity.sFunction.eFuncType)
                        return False
                    break
            break

            case _:
                sprintf_s(m_szMsg, len(m_szMsg), "invalid entitytype. %u", sEntity.eEntityType)
                return False
            break

        it += 1

    return False

def GetMessageA(self) -> "char":
    return m_szMsg


def ConvertVariable(self, sVariable, rFormula) -> "bool":
    if rFormula.eEntityType:
        if rFormula.eEntityType != SSD_FORMULA_ENTITY_VARNAME:
            sprintf_s(m_szMsg, len(m_szMsg), "invalid parameter type. type [%d]", rFormula.eEntityType)
            return False

        rVar = GetVariable(rFormula.sVarName.str())
        if not rVar:
            sprintf_s(m_szMsg, len(m_szMsg), "Could not find %s", rFormula.sVarName.str())
            return False

        sVariable.Declare(*rVar)
    else:
        sVariable.Declare(rFormula.sConstant)

    return True
