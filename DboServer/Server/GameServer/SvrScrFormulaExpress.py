# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrFormulaExpress.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SvrScrFormulaExpress.cpp` (539 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SvrScrFormulaExpress import *  # noqa: F403 (it is fine)
from SvrScrFormulaToken import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this



def Create(self) -> "bool":
    m_mapStr2Arithmetic.insert(std.make_pair("+", SSD_FORMULA_ARITHMETIC_PLUS))
    m_mapStr2Arithmetic.insert(std.make_pair("-", SSD_FORMULA_ARITHMETIC_MINUS))
    m_mapStr2Arithmetic.insert(std.make_pair("*", SSD_FORMULA_ARITHMETIC_MULTIPLE))
    m_mapStr2Arithmetic.insert(std.make_pair("/", SSD_FORMULA_ARITHMETIC_DIVIDE))
    m_mapStr2Arithmetic.insert(std.make_pair("(", SSD_FORMULA_ARITHMETIC_BRACKET_OPEN)); m_mapStr2Arithmetic.insert(std.make_pair(")", SSD_FORMULA_ARITHMETIC_BRACKET_CLOSE))
    m_mapStr2Arithmetic.insert(std.make_pair("=", SSD_FORMULA_ARITHMETIC_EQUAL))
    m_mapStr2Arithmetic.insert(std.make_pair(",", SSD_FORMULA_ARITHMETIC_COMMA))

    m_mapPriority.insert(std.make_pair(SSD_FORMULA_ARITHMETIC_PLUS, 0))
    m_mapPriority.insert(std.make_pair(SSD_FORMULA_ARITHMETIC_MINUS, 0))
    m_mapPriority.insert(std.make_pair(SSD_FORMULA_ARITHMETIC_MULTIPLE, 1))
    m_mapPriority.insert(std.make_pair(SSD_FORMULA_ARITHMETIC_DIVIDE, 1))
    m_mapPriority.insert(std.make_pair(SSD_FORMULA_ARITHMETIC_BRACKET_OPEN, 2))
    m_mapPriority.insert(std.make_pair(SSD_FORMULA_ARITHMETIC_BRACKET_CLOSE, 2))
    m_mapPriority.insert(std.make_pair(SSD_FORMULA_ARITHMETIC_EQUAL, 3))
    m_mapPriority.insert(std.make_pair(SSD_FORMULA_ARITHMETIC_COMMA, 3))


    funcVector: "sFUNC_INFO" = None
    funcVector.eFuncType = SSD_FORMULA_FUNCTION_VECTOR
    funcVector.vecParameter.push_back(SSD_VARIABLE_VECTOR)
    funcVector.vecParameter.push_back(SSD_VARIABLE_VECTOR)
    funcVector.vecParameter.push_back(SSD_VARIABLE_VECTOR)
    m_mapStr2Func.insert(std.make_pair("Vector", funcVector))
    m_mapFuncInfo.insert(std.make_pair(SSD_FORMULA_FUNCTION_VECTOR, funcVector))

    funcRel: "sFUNC_INFO" = None
    funcRel.eFuncType = SSD_FORMULA_FUNCTION_RELATIVECOORD
    funcRel.vecParameter.push_back(SSD_VARIABLE_VECTOR)
    funcRel.vecParameter.push_back(SSD_VARIABLE_VECTOR)
    funcRel.vecParameter.push_back(SSD_VARIABLE_INTEGER)
    funcRel.vecParameter.push_back(SSD_VARIABLE_FLOAT)
    m_mapStr2Func.insert(std.make_pair("RelativeCoord", funcRel))
    m_mapFuncInfo.insert(std.make_pair(SSD_FORMULA_FUNCTION_RELATIVECOORD, funcRel))

    funcRand: "sFUNC_INFO" = None
    funcRand.eFuncType = SSD_FORMULA_FUNCTION_RANDOMRANGE
    funcRand.vecParameter.push_back(SSD_VARIABLE_INTEGER)
    funcRand.vecParameter.push_back(SSD_VARIABLE_INTEGER)
    m_mapStr2Func.insert(std.make_pair("RandomRange", funcRand))
    m_mapFuncInfo.insert(std.make_pair(SSD_FORMULA_FUNCTION_RANDOMRANGE, funcRand))

    memset(m_szMsg, None, len(m_szMsg))

    return True

def Analyze(self, rFormula, rToken) -> "bool":
    eState = STATE_START

    for n in :TOKEN_IT it = rToken.Begin(); it != rToken.End(); it += 1:
        rSrc = *it

        sEntity: "sSSD_FORMULA_ENTITY" = None

        if not GetEntity(sEntity, rSrc):
            return False

        match eState:
            case STATE_START:
                if sEntity.eEntityType != SSD_FORMULA_ENTITY_VARNAME:
                    sprintf_s(m_szMsg, len(m_szMsg), "'%s' is not variable name.", rSrc.c_str())
                    return False

                rFormula.sResult = sEntity.sVarName.str()

                eState = STATE_VAR_NAME
            break

            case STATE_VAR_NAME:
                if sEntity.eEntityType != SSD_FORMULA_ENTITY_ARITHMETIC or sEntity.eArithmetic != SSD_FORMULA_ARITHMETIC_EQUAL:
                    sprintf_s(m_szMsg, len(m_szMsg), "before '%s' '=' must come.", rSrc.c_str())
                    return False

                eState = STATE_EQUAL
            break

            case STATE_EQUAL:
                if AnalyzeExpress(rFormula, rToken, it):
                    return True
                print("AnalyzeExpress fail \n")
                return False
            break

            case _:
                sprintf_s(m_szMsg, len(m_szMsg), "invalid state type. state[%d]", eState)
                return False

    return True


def AnalyzeExpress(self, rFormula, rToken, itRef) -> "bool":
    vecStack: "list" = None
    bArithmeticState = False

    while True:
        if itRef == rToken.End():
            while not vecStack.empty():
                rFormula.vecEntities.push_back(vecStack.back())
                vecStack.pop_back()

            return True


        sMinus = *itRef
        rEntity: "sSSD_FORMULA_ENTITY" = None

        if not GetEntity(rEntity, sMinus):
            return False

        if bArithmeticState == True and rEntity.eEntityType == SSD_FORMULA_ENTITY_ARITHMETIC and (rEntity.eArithmetic == SSD_FORMULA_ARITHMETIC_PLUS or rEntity.eArithmetic == SSD_FORMULA_ARITHMETIC_MINUS):
            eArithmeticType = rEntity.eArithmetic

            itRef += 1

            if itRef == rToken.End():
                sprintf_s(m_szMsg, len(m_szMsg), "This formula did not end normally.")
                return False

            if not GetEntity(rEntity, *itRef):
                return False

            if rEntity.eEntityType:
                sprintf_s(m_szMsg, len(m_szMsg), "It must be followed by a constant.")
                return False

            if eArithmeticType == SSD_FORMULA_ARITHMETIC_MINUS:
                sSSD_VARIABLE rVar(-1)
                rEntity.sConstant = rEntity.sConstant * rVar

        bArithmeticState = rEntity.eEntityType == SSD_FORMULA_ENTITY_ARITHMETIC
        and (rEntity.eArithmetic == SSD_FORMULA_ARITHMETIC_PLUS or rEntity.eArithmetic == SSD_FORMULA_ARITHMETIC_MINUS or rEntity.eArithmetic == SSD_FORMULA_ARITHMETIC_MULTIPLE or rEntity.eArithmetic == SSD_FORMULA_ARITHMETIC_DIVIDE or rEntity.eArithmetic == SSD_FORMULA_ARITHMETIC_BRACKET_OPEN)

        if rEntity.eEntityType < SSD_FORMULA_ENTITY_CONSTANT:
            return False

        if rEntity.eEntityType <= SSD_FORMULA_ENTITY_VARNAME:
            rFormula.vecEntities.push_back(rEntity)

            itRef += 1
            continue

        if rEntity.eEntityType == SSD_FORMULA_ENTITY_ARITHMETIC:
            if rEntity.eArithmetic < SSD_FORMULA_ARITHMETIC_PLUS or rEntity.eArithmetic > SSD_FORMULA_ARITHMETIC_BRACKET_OPEN:
                if rEntity.eArithmetic != SSD_FORMULA_ARITHMETIC_BRACKET_CLOSE:
                    sprintf_s(m_szMsg, len(m_szMsg), "'%s' [", sMinus.c_str())

                    for n in :TOKEN_IT itOut = itRef; itOut != rToken.End(); itOut += 1:
                        sprintf_s(m_szMsg, len(m_szMsg), "%s", m_szMsg)
                        sprintf_s(m_szMsg, len(m_szMsg), "%s", *itOut.c_str())
                        #sprintf_s(m_szMsg, sizeof(m_szMsg), "%s %s", m_szMsg, *itOut->c_str());

                    sprintf_s(m_szMsg, len(m_szMsg), "'%s']", m_szMsg)

                    return False

                bFinedBracketOpen = False
                while not vecStack.empty():
                    if vecStack.back().eEntityType == SSD_FORMULA_ENTITY_ARITHMETIC and vecStack.back().eArithmetic == SSD_FORMULA_ARITHMETIC_BRACKET_OPEN:
                        vecStack.pop_back()
                        bFinedBracketOpen = True
                        break

                    rFormula.vecEntities.push_back(vecStack.back())
                    vecStack.pop_back()

                if not bFinedBracketOpen:
                    sprintf_s(m_szMsg, len(m_szMsg), "can not find '('."); return False; } itRef += 1; continue; } if (vecStack.size() == 0) { vecStack.push_back(rEntity); itRef += 1; continue; } if (vecStack.back().eEntityType == SSD_FORMULA_ENTITY_ARITHMETIC) { if (vecStack.back().eArithmetic != SSD_FORMULA_ARITHMETIC_BRACKET_OPEN and GetPriority(rEntity.eArithmetic) <= GetPriority(vecStack.back().eArithmetic)) { while (not vecStack.empty()) { if (vecStack.back().eArithmetic == SSD_FORMULA_ARITHMETIC_BRACKET_OPEN) break; if (GetPriority(rEntity.eArithmetic) > GetPriority(vecStack.back().eArithmetic)) break; rFormula.vecEntities.push_back(vecStack.back()); vecStack.pop_back(); } } else { vecStack.push_back(rEntity); } } else { sprintf_s(m_szMsg, len(m_szMsg), "stack is not arithmetic type. type[%d]", vecStack.back().eArithmetic); return False; } } if (rEntity.eEntityType != SSD_FORMULA_ENTITY_FUNCTION) { return False; } dict.iterator itFuncInfo = m_mapFuncInfo.find(rEntity.sFunction.eFuncType); if (itFuncInfo == m_mapFuncInfo.end()) { sprintf_s(m_szMsg, len(m_szMsg), "can not find function info. function[%s].", sMinus.c_str()); return False; } itRef += 1; if (not AnalyzeFunction(rEntity.sFunction, itFuncInfo.second, rToken, itRef)) { return False; } rFormula.vecEntities.push_back(rEntity); itRef += 1; } print("omg rFormula.vecEntities size %I64u\n", rFormula.vecEntities.size()); return False; } bool CSvrScrFormulaExpress.AnalyzeFunction(sSSD_FORMULA_FUNCTION& rFunc, sFUNC_INFO& rFuncInfo, CSvrScrFormulaToken& rToken, list.iterator& itRef) { enum eFUNC_STATE { FUNC_STATE_START = 0x0, FUNC_STATE_BRACKET_OPEN = 0x1, FUNC_STATE_PARAM = 0x2, FUNC_STATE_COMMA = 0x3, FUNC_STATE_BRACKET_CLOSE = 0x4, }; eFUNC_STATE eFuncState = FUNC_STATE_START; int nCurParamCount = 0; eSSD_FORMULA_ARITHMETIC_TYPE eArithmeticType = INVALID_SSD_FORMULA_ARITHMETIC_TYPE; if (rToken.End() == itRef) { sprintf_s(m_szMsg, len(m_szMsg), "invalid formula."); return False; } for (; itRef != rToken.End(); itRef += 1) { str& sMinus = *itRef; sSSD_FORMULA_ENTITY sFuncEntitiy; if (not GetEntity(sFuncEntitiy, sMinus)) { return False; } switch (eFuncState) { case FUNC_STATE_START: { if (sFuncEntitiy.eEntityType != SSD_FORMULA_ENTITY_ARITHMETIC or sFuncEntitiy.eArithmetic != SSD_FORMULA_ARITHMETIC_BRACKET_OPEN) { sprintf_s(m_szMsg, len(m_szMsg), "need '(', [%s].", sMinus.c_str()); return False; } eFuncState = FUNC_STATE_BRACKET_OPEN; continue; } break; case FUNC_STATE_BRACKET_OPEN: { if (sFuncEntitiy.eEntityType == SSD_FORMULA_ENTITY_ARITHMETIC and sFuncEntitiy.eArithmetic == SSD_FORMULA_ARITHMETIC_MINUS) { eArithmeticType = SSD_FORMULA_ARITHMETIC_MINUS; continue; } if (sFuncEntitiy.eEntityType) { if (sFuncEntitiy.eEntityType != SSD_FORMULA_ENTITY_VARNAME) { sprintf_s(m_szMsg, len(m_szMsg), "invalid type. [%s].", sMinus.c_str()); return False; } if (eArithmeticType != INVALID_SSD_FORMULA_ARITHMETIC_TYPE) { sprintf_s(m_szMsg, len(m_szMsg), "eArithmeticType != INVALID_SSD_FORMULA_ARITHMETIC_TYPE. [%s].", sMinus.c_str()); return False; } } else if (eArithmeticType == SSD_FORMULA_ARITHMETIC_MINUS) { sSSD_VARIABLE rVar(-1); sFuncEntitiy.sConstant = sFuncEntitiy.sConstant * rVar; eArithmeticType = INVALID_SSD_FORMULA_ARITHMETIC_TYPE; } if (nCurParamCount >= rFuncInfo.vecParameter.size()) { sprintf_s(m_szMsg, len(m_szMsg), "Param Count is over. cur[%d] > max param[%I64u].", nCurParamCount, rFuncInfo.vecParameter.size()); return False; } rFunc.vecParam.push_back(sFuncEntitiy); nCurParamCount += 1; eFuncState = FUNC_STATE_PARAM; continue; } break; case FUNC_STATE_PARAM: { if (nCurParamCount < rFuncInfo.vecParameter.size()) { if (sFuncEntitiy.eEntityType != SSD_FORMULA_ENTITY_ARITHMETIC or sFuncEntitiy.eArithmetic != SSD_FORMULA_ARITHMETIC_COMMA) { sprintf_s(m_szMsg, len(m_szMsg), "need ','. [%s]", sMinus.c_str()); return False; } eFuncState = FUNC_STATE_BRACKET_OPEN; continue; } if (sFuncEntitiy.eEntityType == SSD_FORMULA_ENTITY_ARITHMETIC and sFuncEntitiy.eArithmetic == SSD_FORMULA_ARITHMETIC_BRACKET_CLOSE)
                        return True
                    else:
                        sprintf_s(m_szMsg, len(m_szMsg), "need ')'. [%s]", sMinus.c_str())
                        return False
                break

                case _:
                    sprintf_s(m_szMsg, len(m_szMsg), "invalid function state. func state[%d].", eFuncState)
                    return False
                break
        print("axaxsad \n")
        return False


    def GetEntity(self, rEntity, rSrc) -> "bool":
        if rSrc.size() > 32:
            sprintf_s(m_szMsg, len(m_szMsg), "string length is over 32")
            return False

        dict.iterator itArith = m_mapStr2Arithmetic.find(rSrc)
        if itArith != m_mapStr2Arithmetic.end():
            rEntity.eEntityType = SSD_FORMULA_ENTITY_ARITHMETIC
            rEntity.eArithmetic = itArith.second
            return True

        if *rSrc.c_str() < 48 or *rSrc.c_str() > 57:
            dict.iterator it2 = m_mapStr2Func.find(rSrc)
            if it2 != m_mapStr2Func.end():
                rEntity.eEntityType = SSD_FORMULA_ENTITY_FUNCTION
                rEntity.sFunction.eFuncType = it2.second.eFuncType
            else:
                rEntity.eEntityType = SSD_FORMULA_ENTITY_VARNAME
                rEntity.sVarName = rSrc.c_str()
        else:
            nPointCount = 0
            while True:  # was: for(int j = 1; ; j++)  TODO(snake): figure out what this loop does
                if j >= rSrc.size():
                    break
                if rSrc.c_str()[j] == 46:
                    nPointCount += 1
                else:
                    if rSrc.c_str()[j] < 48 or rSrc.c_str()[j] > 57:
                        sprintf_s(m_szMsg, len(m_szMsg), "'%s' is invalid format.", rSrc.c_str())
                        return False

            if nPointCount:
                if nPointCount != 1:
                    sprintf_s(m_szMsg, len(m_szMsg), "'%s' invalid variable type.", rSrc.c_str())
                    return False

                if rSrc.c_str()[rSrc.size() - 1] == 46:
                    sprintf_s(m_szMsg, len(m_szMsg), "'%s': invalid float type.", rSrc.c_str())
                    return False

                rEntity.eEntityType = SSD_FORMULA_ENTITY_CONSTANT
                rEntity.sConstant.operator=(std.atof(rSrc.c_str()))
            else:
                rEntity.eEntityType = SSD_FORMULA_ENTITY_CONSTANT
                rEntity.sConstant.operator=(std.atoi(rSrc.c_str()))

        return True


    def GetPriority(self, eType) -> "int":
        dict.iterator it = m_mapPriority.find(eType)
        if it == m_mapPriority.end():
            return -1

        return it.second



    def GetMessageA(self) -> "char":
        return m_szMsg
