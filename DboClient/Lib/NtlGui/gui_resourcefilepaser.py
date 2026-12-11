# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_resourcefilepaser.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_resourcefilepaser.cpp` (371 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_resourcefilepaser import *  # noqa: F403 (it is fine)
from gui_componenttokenizer import *  # noqa: F403 (it is fine)
from gui_componenttype import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, filename):
    CComponentTokenizer lexer(filename)
    if not lexer.IsSuccess():
        m_strError = "["+filename+"]"+" exist not file"
        return

    strError: "str" = None
    stlNAMED_COMPONENT_PAIR = std.pair<str,ComponentInfo>
    stlCompStack: "std.stack<stlNAMED_COMPONENT_PAIR>" = None
    dict stlCompEnumerator

    class EParseState(IntEnum):
        PARSE_GLOBAL = auto()  # 전체 frame
        PARSE_RESOURCE_TYPE = auto()  # component type
        PARSE_RESOURCE_NAME = auto()  # component name
        PARSE_RESOURCE = auto()  # component
        PARSE_VARIABLE_NAME = auto()  # variable name
        PARSE_VARIABLE_VALUE = auto()  # variable value

    State = PARSE_GLOBAL
    PrevState = PARSE_GLOBAL
    strComponentType: "str" = None
    strComponentName: "str" = None
    strVariableName: "str" = None
    stlVariableValue: "list" = None
    strToplevelStyle = ""

    while True:
        # determine current state by peeking the next token in the input stream
        token = lexer.PeekNextToken()
        if token == "":
            break

        pCompType = None
        match State:
            # We're in the global scope of the .gui file.
            # Look for 'style', and component declarations
            case PARSE_GLOBAL:
                if token == "style":
                    if lexer.PeekNextToken() != "=":
                        m_strError = "Missing '=' following global style-declaration"
                        return
                    PrevState = PARSE_GLOBAL
                    State = PARSE_VARIABLE_VALUE
                    strVariableName = token
            else:
                # an existing component type is being declared.
                State = PARSE_RESOURCE_TYPE
                strComponentType = token
                strComponentName = ""

                Info: "ComponentInfo" = None
                Info.type = token
                stlCompStack.push(stlNAMED_COMPONENT_PAIR("", Info))
            break
            case PARSE_RESOURCE_TYPE:
                if token == "{":
                    # no-named component, create default name (button01 etc)
                    nNextID = stlCompEnumerator[strComponentType]++
                    buf = [None] * 20  # was char[20]
                    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
                    sprintf_s(buf, 20, "%d", nNextID)
                    # #else
                    sprintf(buf, "%d", nNextID)
                    # #endif
                    if strlen(buf) == 1:
                        strComponentName = strComponentType+"0"+buf
                    else:
                        strComponentName = strComponentType+buf
                    stlCompStack.top().first = strComponentName

                    State = PARSE_RESOURCE
            else:
                # register component name
                if m_stlCompMap.find(token) != m_stlCompMap.end():
                    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                    buf = [None] * 1024  # was char[1024]
                    sprintf_s(buf, 1024, "Error ==>  gui resource file에 동일한 이름 존재. [ %s ]",token.c_str())
                    # #else
                    sprintf(buf, "Error ==>  gui resource file에 동일한 이름 존재. [ %s ]",token.c_str())
                    # #endif
                    m_strError = buf
                    return
                strComponentName = token
                stlCompStack.top().first = strComponentName
                State = PARSE_RESOURCE_NAME
            break
            case PARSE_RESOURCE_NAME:
                if token != "{":
                    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                    buf = [None] * 1024  # was char[1024]
                    sprintf_s(buf, 1024, "Missing '{' following declaration of component '%s'", strComponentName.c_str())
                    # #else
                    buf = [None] * 1024  # was char[1024]
                    sprintf(buf, "Missing '{' following declaration of component '%s'", strComponentName.c_str())
                    # #endif
                    m_strError = buf
                    return
            State = PARSE_RESOURCE
            break
            case PARSE_RESOURCE:
                if token == "}":
                    # declaration of current component is finished

                    if stlCompStack.empty():
                        m_strError = "Found '}' outside component"
                        return
                    comp = stlCompStack.top()
                    stlCompStack.pop()

                    # assign name to component info.
                    comp.second.name = comp.first

                    # insert created component into component map
                    std.pair<dict.iterator, bool> it =
                    m_stlCompMap.insert( std.make_pair(comp.first, comp.second))

                    if not it.second:
                        m_strError = "All component names must be unique"
                        return

                    # This creation map is used to make sure that components get
                    # pointers to their parent upon creation.
                    # This map controls the ordering of component-creations using
                    # component-nesting level as sort criteria.
                    m_stlCompSortMap.insert(std.make_pair(stlCompStack.size(), &(*it.first).second))

                    if not stlCompStack.empty():
                        # the component being finalized is the child of another component
                        # add finalized component to parent's child list.
                        # frame component에 button등의 component를 child로 등록한다...
                        parent_comp = stlCompStack.top()
                        parent_comp.second.m_stlChildren.push_back(&(*it.first).second)
                    else:
                        # parsing of a global component is finished - return to global parse state
                        State = PARSE_GLOBAL
            elif token.length() == 1 and lexer.IsOperator(token[0]):
                m_strError = "All component names must be unique"
                return
            else:
                # we've entered the declaration of a component option
                PrevState = PARSE_RESOURCE
                State = PARSE_VARIABLE_NAME
                strVariableName = token
                stlVariableValue.clear()
            break
            case PARSE_VARIABLE_NAME:
                if token == "=":
                    # a component option with a value is being declared
                    State = PARSE_VARIABLE_VALUE
            elif token == ";":
                stlCompStack.top().second.Options.m_stlOptions.insert(std.make_pair(strVariableName, ""))
                strVariableName = ""
                stlVariableValue.clear()
                State = PrevState
            else:
                m_strError = "Expected '
                ' following variable declaration"
                return
            break
            case PARSE_VARIABLE_VALUE:
                if token != ";":
                    if token == "=":
                        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
                        buf = [None] * 1024  # was char[1024]
                        sprintf_s(buf, 1024, "Error ==>  ; missing [ resource name = %s , resource variable = %s ]",strComponentName.c_str(),strVariableName.c_str())
                        # #else
                        buf = [None] * 1024  # was char[1024]
                        sprintf(buf, "Error ==>  ; missing [ resource name = %s , resource variable = %s ]",strComponentName.c_str(),strVariableName.c_str())
                        # #endif
                        m_strError = buf
                        return
                    else:
                        stlVariableValue.push_back(token)
            else:
                if stlCompStack.empty():
                    # the value declared is not a component option, but a global option value
                    m_stlGlobals.push_back(stlVARIABLE_PAIR(strVariableName, EvaluateExpression(stlVariableValue)))
                else:
                    # add option to current component's option list
                    stlCompStack.top().second.Options.m_stlOptions.insert(std.make_pair(strVariableName, EvaluateExpression(stlVariableValue)))
                strVariableName = ""
                stlVariableValue.clear()
                State = PrevState
            break

        lexer.PopToPeek()

def EvaluateExpression(self, expression) -> "str":
    is_expression = True
    result: "str" = None
    it = expression.begin()
    while True:  # was: for(;it!=expression.end();it++)  TODO(snake): figure out what this loop does
        s = *it
        if s == "+" or s == "-" or s == "*" or s == "/" or s == "(" or s == ")":
            continue
        str = s.c_str()
        while True:  # was: for(;*str;str++)  TODO(snake): figure out what this loop does
            if (*str < '0' or *str > '9') and *str != '.':
                break
        if *str:
            is_expression = False
            break

    if not is_expression:
        return ConcatenateStringlist(expression)

    #
    # Please note:
    # This expression evaluation function is NOT FINISHED!
    # This is a totally basic no-operator-precedence implementation
    # that disregards paranthesis and just plain sucks, but
    # I don't have the willpower to complete it - someone else feel free :-)

    op = 0
    result_val = 0.0
    for it in range(expression.begin(), expression.end()):
        s = *it
        if s == "+":
            op = 0
        elif s == "-":
            op = 1
        elif s == "*":
            op = 2
        elif s == "/":
            op = 3
        elif s == "(" or s == ")":
            continue
        else:
            if op == -1:
                assert(0 and "Could not evaluate expresstion")
            val = atof(s.c_str())
            match op:
                case 0:
                    result_val += val
                break
                case 1:
                    result_val -= val
                break
                case 2:
                    result_val *= val
                break
                case 3:
                    result_val /= val
                break
                case _:
                    result_val = val
                break
            op = -1


    str: "str" = None
    buf = [None] * 20  # was char[20]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(buf, 20, "%.2f",result_val)
    # #else
    sprintf(buf, "%.2f",result_val)
    # #endif

    #	int nRVal = (int)(result_val+0.5);
    #
    ##if defined(_MSC_VER) && (_MSC_VER >= 1400)
    #	sprintf_s(buf, 20, "%d",nRVal);
    ##else
    #	sprintf(buf, "%d",nRVal);
    ##endif
    str = buf
    return str

def ConcatenateStringlist(self, expression) -> "str":
    result: "str" = None
    size_list = expression.size()
    it: "list.iterator" = None
    for it in range(expression.begin(), expression.end()):
        result.append(*it)
        size_list -= 1
        if size_list > 0:
            result.append(1, ' ')
    return result

def ReadError(self, strError) -> "VOID":
    strError = m_strError


END_GUI
