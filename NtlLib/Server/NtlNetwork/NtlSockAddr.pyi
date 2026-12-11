# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSockAddr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSockAddr.h` (227 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSockAddr.h
#
#	Begin		:	2005-12-13
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Socke Address Class
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


from NtlString import *  # noqa: F403 (it is fine)

class CNtlSockAddr:
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_bInit(false)


        def __init__(self, addr, port):
            super().__init__()  # was a C++ initializer list: m_bInit(false)
            m_sockAddr.sin_family = AF_INET
            m_sockAddr.sin_port = port
            m_sockAddr.sin_addr.s_addr = addr


    def __init__(self, addr, port):
        super().__init__()  # was a C++ initializer list: m_bInit(false)
        m_sockAddr.sin_family = AF_INET
        m_sockAddr.sin_port = port

        struct hostent *remoteHost = gethostbyname(addr)
        if None == remoteHost:
            m_sockAddr.sin_addr.s_addr = inet_addr(addr)
        else:
            # #if defined(_WIN32)  (preprocessor? i barely know her)
            m_sockAddr.sin_addr.s_addr = *remoteHost.h_addr_list[0]
            # #else
            # Linux: u_long is 8 bytes; copy exactly the 4-byte IPv4 address
            memcpy( m_sockAddr.sin_addr.s_addr, remoteHost.h_addr_list[0], len(m_sockAddr.sin_addr.s_addr) )
            # #endif


    def __init__(self, sockAddr):
        super().__init__()  # was a C++ initializer list: m_sockAddr(sockAddr.m_sockAddr), m_bInit(false)


        def __init__(self, sockAddr):
            super().__init__()  # was a C++ initializer list: m_sockAddr(*(sockaddr_in*)&sockAddr), m_bInit(false)


            def __init__(self, sockAddr):
                super().__init__()  # was a C++ initializer list: m_sockAddr(sockAddr), m_bInit(false)


                def __del__(self):
                    pass



                # public:  (we are all consenting adults here)


    # Operation

    #
    def SetSockAddr(self, addr, port) -> None:
        m_sockAddr.sin_family = AF_INET
        m_sockAddr.sin_port = port
        m_sockAddr.sin_addr.s_addr = inet_addr(addr)


    #
    def Clear(self) -> None:
        memset(m_sockAddr, '\0', len(sockaddr_in))
        m_bInit = False
        m_strAddr.clear()


    #
    def GetPort(self) -> "short":
        return ntohs(m_sockAddr.sin_port)


    #
    def SetPort(self, port) -> None:
        m_sockAddr.sin_port = htons(port)


    #
    def GetAddr(self) -> "int":
        return m_sockAddr.sin_addr.s_addr


    #
    def GetDottedAddr(self) -> "char":
        if not m_bInit:
            m_strAddr = InetNtoA()
            m_bInit = True

        return m_strAddr.c_str()


    #
    def SetAddr(self, addr) -> None:
        m_sockAddr.sin_addr.s_addr = htonl(addr)


    #
    def InetNtoA(self) -> "char":
        return inet_ntoa(m_sockAddr.sin_addr)


    #
    self.operator = (const CNtlSockAddr & rhs)
        if self != rhs:
            m_sockAddr = rhs.m_sockAddr
            m_bInit = rhs.m_bInit
            m_strAddr = rhs.m_strAddr

        return *self


    #
    self.operator = (sockaddr & sockAddr)
        m_sockAddr = *(sockaddr_in*)&sockAddr
        m_bInit = False
        m_strAddr.clear()

        return *self


    #
    self.operator = (sockaddr_in & sockAddr)
        m_sockAddr = sockAddr
        m_bInit = False
        m_strAddr.clear()

        return *self


    #
    operator sockaddr()
        return *((sockaddr *)&m_sockAddr)


    #
    operator sockaddr_in()
        return *((sockaddr_in *)&m_sockAddr)


    #
    operator sockaddr*()
        return (sockaddr *)&m_sockAddr


    #
    operator sockaddr_in*()
        return (sockaddr_in *)&m_sockAddr


    #operator SOCKADDR() { return *((sockaddr *)&m_sockAddr); }


    #operator SOCKADDR_IN() { return *((sockaddr_in *)&m_sockAddr); }


    # private:  (we are all consenting adults here)

    self.m_sockAddr: "sockaddr_in" = None  # real socket address

    self.m_strAddr: "str" = None

    self.m_bInit: "bool" = None
