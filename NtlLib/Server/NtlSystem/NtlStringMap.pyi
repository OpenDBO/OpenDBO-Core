# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlStringMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlStringMap.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlStringMap.h
#
#	Begin		:	2006-01-10
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	String Map Utility Class ( Not Stable )
#
#***********************************************************************************

# #ifndef __NTLSTRINGMAP_H__  (preprocessor? i barely know her)
__NTLSTRINGMAP_H__ = True


##include <ext/hash_map>
##include <ext/stl_hash_fun.h>
import map  # surely this is on PyPI
from NtlString import *  # noqa: F403 (it is fine)

# template<class TYPE> class NtlStringMap  (duck typing has entered the chat)
if True:  # scoped block (python does not have those, so here is an if)
    # public:  (we are all consenting adults here)
    #	struct eqstr
    #	{
    #		bool operator()(const char* s1, const char* s2) const
    #		{
    #			return strcmp(s1, s2) == 0;
    #		}
    #	};


    MAP = dict
    MAPVALUE = MAP.value_type
    MAPIT = MAP.iterator


    # public:  (we are all consenting adults here)

    def NtlStringMap():
        pass
    virtual ~NtlStringMap()


    # public:  (we are all consenting adults here)

    bool Add(const char * strName, TYPE t)

    TYPE Find(const char * strFind)

    void Remove(const char * strName)


    # private:  (we are all consenting adults here)

    m_strMap: "MAP" = None



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template<class TYPE>  (duck typing has entered the chat)
inline bool NtlStringMap<TYPE>.Add(const char * strName, TYPE t)
    if False == m_strMap.insert( MAPVALUE(CNtlString(strName), t)).second:
        return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template<class TYPE>  (duck typing has entered the chat)
inline TYPE NtlStringMap<TYPE>.Find(const char * strFind)
    it = m_strMap.find( CNtlString(strFind) )
    if it == m_strMap.end():
        return None

    return it.second


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template<class TYPE>  (duck typing has entered the chat)
void NtlStringMap<TYPE>.Remove(const char * strName)
    m_strMap.erase( CNtlString(strName) )


# #endif // __NTLSTRINGMAP_H__
