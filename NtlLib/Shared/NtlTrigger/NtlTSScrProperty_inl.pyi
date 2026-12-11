# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrProperty_inl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrProperty.inl` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




#
# Script property


def Begin(self) -> "CNtlTSScrProperty.PROP_IT":
    return m_defProperty.begin()

def End(self) -> "CNtlTSScrProperty.PROP_IT":
    return m_defProperty.end()

def Begin(self) -> "CNtlTSScrProperty.PROP_CIT":
    return m_defProperty.begin()

def End(self) -> "CNtlTSScrProperty.PROP_CIT":
    return m_defProperty.end()

def IsExist(self, strPropertyName) -> "bool":
    return ( m_defProperty.find( strPropertyName ) != m_defProperty.end() )

def GetCount(self, strPropertyName) -> "int":
    return m_defProperty.count( strPropertyName )

def GetValue(self, strPropertyName, nOffset) -> "str":
    strBlank: "str" = None

    cIt = m_defProperty.find( strPropertyName )

    if cIt == m_defProperty.end():
        print( "Can not seek this property name. Info[%s]. [%s]", strPropertyName.c_str(), TS_CODE_TRACE() )
        return strBlank

    while True:  # was: for(; nOffset > 0; --nOffset)  TODO(snake): figure out what this loop does
        cIt += 1
        if cIt == m_defProperty.end():
            print( "Can not seek this entity property. Info[%s]. [%s]", strPropertyName.c_str(), TS_CODE_TRACE() )
            return strBlank

    return (*cIt).second

def GetValueAsInt(self, strPropertyName, nOffset) -> "int":
    val = GetValue( strPropertyName, nOffset )
    return atoi( val.c_str() )


def GetValueAsBool(self, strPropertyName, nOffset) -> "bool":
    val = GetValue( strPropertyName, nOffset )

    if val == "yes" or val == "true" or val == "on" or val == "1":
        return True
    elif val == "no" or val == "false" or val == "off" or val == "0":
        return False

    return False

def AddProperty(self, strPropertyName, strPropertyValue) -> None:
    m_defProperty.insert( hashdef_PROPERTY.value_type( strPropertyName, strPropertyValue ) )

def RemoveProperty(self, strPropertyName) -> None:
    it = m_defProperty.find( strPropertyName )
    while it != m_defProperty.end():
        if it.first != strPropertyName:
            break

        it2 = it
        it += 1

        m_defProperty.erase( it2 )

def Clear(self) -> None:
    m_defProperty.clear()

inline const str& CNtlTSScrProperty.operator[]( const str& strPropertyName ) const
    return GetValue( strPropertyName, 0 )
