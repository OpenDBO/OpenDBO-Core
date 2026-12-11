# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_socket.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_socket.h` (1256 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2010, 2016, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License as
# published by the Free Software Foundation; version 2 of the
# License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA
# 02110-1301  USA

# #ifndef MYSQL_SOCKET_H  (preprocessor? i barely know her)
MYSQL_SOCKET_H = True

# For strlen()
import string  # surely this is on PyPI
# For MY_STAT
import my_dir  # surely this is on PyPI
# For my_chsize
import my_sys  # surely this is on PyPI
# For socket api
# #ifdef _WIN32
import ws2def  # surely this is on PyPI
import winsock2  # surely this is on PyPI
import mswsock  # surely this is on PyPI
SOCKBUF_T = char
# #else
import netinet.in  # surely this is on PyPI
SOCKBUF_T = void
# #endif
#
# @file mysql/psi/mysql_socket.h
# [...]

from mysql.psi.psi import *  # noqa: F403 (it is fine)

# #ifndef PSI_SOCKET_CALL
PSI_SOCKET_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

#
# @defgroup Socket_instrumentation Socket Instrumentation
# @ingroup Instrumentation_interface
# @{

#
# @def mysql_socket_register(P1, P2, P3)
# Socket registration.
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_register = lambda P1, P2, P3: None
inline_mysql_socket_register(P1, P2, P3)
# #else
mysql_socket_register = lambda P1, P2, P3: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# An instrumented socket.
@dataclass  # was a struct
class st_mysql_socket:
    # The real socket descriptor.
    self.fd: "my_socket" = None

    #
    # The instrumentation hook.
    # Note that this hook is not conditionally defined,
    # for binary compatibility of the @c MYSQL_SOCKET interface.
    struct PSI_socket *m_psi

#
# An instrumented socket.
# @c MYSQL_SOCKET is a replacement for @c my_socket.
MYSQL_SOCKET = struct st_mysql_socket


#
# @def MYSQL_INVALID_SOCKET
# MYSQL_SOCKET initial value.
#MYSQL_SOCKET MYSQL_INVALID_SOCKET= {INVALID_SOCKET, NULL};
MYSQL_INVALID_SOCKET = mysql_socket_invalid()

#
# MYSQL_SOCKET helper. Initialize instrumented socket.
# @sa mysql_socket_getfd
# @sa mysql_socket_setfd
MYSQL_SOCKET: "inline" = None
mysql_socket_invalid()
    mysql_socket = [INVALID_SOCKET, None]
    return mysql_socket

#
# Set socket descriptor and address.
# @param socket nstrumented socket
# @param addr unformatted socket address
# @param addr_len length of socket addres

void: "inline" = None
mysql_socket_set_address( #ifdef HAVE_PSI_SOCKET_INTERFACE MYSQL_SOCKET socket, const struct sockaddr *addr, socklen_t addr_len #else MYSQL_SOCKET socket MY_ATTRIBUTE ((unused)), const struct sockaddr *addr MY_ATTRIBUTE ((unused)), socklen_t addr_len MY_ATTRIBUTE ((unused)) #endif )
    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if socket.m_psi != None:
        PSI_SOCKET_CALL(socket.m_psi, None, addr, addr_len)
    # #endif

#
# Set socket descriptor and address.
# @param socket instrumented socket
void: "inline" = None
mysql_socket_set_thread_owner( #ifdef HAVE_PSI_SOCKET_INTERFACE MYSQL_SOCKET socket #else MYSQL_SOCKET socket MY_ATTRIBUTE ((unused)) #endif )
    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if socket.m_psi != None:
        PSI_SOCKET_CALL(socket.m_psi)
    # #endif

#
# MYSQL_SOCKET helper. Get socket descriptor.
# @param mysql_socket Instrumented socket
# @sa mysql_socket_setfd
my_socket: "inline" = None
mysql_socket_getfd(MYSQL_SOCKET mysql_socket)
    return mysql_socket.fd

#
# MYSQL_SOCKET helper. Set socket descriptor.
# @param mysql_socket Instrumented socket
# @param fd Socket descriptor
# @sa mysql_socket_getfd
void: "inline" = None
mysql_socket_setfd(MYSQL_SOCKET *mysql_socket, my_socket fd)
    if likely(mysql_socket != None):
        mysql_socket.fd= fd

#
# @def MYSQL_SOCKET_WAIT_VARIABLES
# Instrumentation helper for socket waits.
# This instrumentation declares local variables.
# Do not use a ';' after this macro
# @param LOCKER locker
# @param STATE locker state
# @sa MYSQL_START_SOCKET_WAIT.
# @sa MYSQL_END_SOCKET_WAIT.
# #ifdef HAVE_PSI_SOCKET_INTERFACE
MYSQL_SOCKET_WAIT_VARIABLES = lambda LOCKER, STATE: None
struct PSI_socket_locker* LOCKER
\
STATE: "PSI_socket_locker_state" = None
# #else
MYSQL_SOCKET_WAIT_VARIABLES = lambda LOCKER, STATE: None
# #endif

#
# @def MYSQL_START_SOCKET_WAIT
# Instrumentation helper for socket waits.
# This instrumentation marks the start of a wait event.
# @param LOCKER locker
# @param STATE locker state
# @param SOCKET instrumented socket
# @param OP The socket operation to be performed
# @param COUNT bytes to be written/read
# @sa MYSQL_END_SOCKET_WAIT.
# #ifdef HAVE_PSI_SOCKET_INTERFACE
MYSQL_START_SOCKET_WAIT = lambda LOCKER, STATE, SOCKET, OP, COUNT: None
LOCKER= inline_mysql_start_socket_wait(STATE, SOCKET, OP, COUNT,\ __FILE__, __LINE__)
# #else
MYSQL_START_SOCKET_WAIT = lambda LOCKER, STATE, SOCKET, OP, COUNT: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

#
# @def MYSQL_END_SOCKET_WAIT
# Instrumentation helper for socket waits.
# This instrumentation marks the end of a wait event.
# @param LOCKER locker
# @param COUNT actual bytes written/read, or -1
# @sa MYSQL_START_SOCKET_WAIT.
# #ifdef HAVE_PSI_SOCKET_INTERFACE
MYSQL_END_SOCKET_WAIT = lambda LOCKER, COUNT: None
inline_mysql_end_socket_wait(LOCKER, COUNT)
# #else
MYSQL_END_SOCKET_WAIT = lambda LOCKER, COUNT: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

#
# @def MYSQL_SOCKET_SET_STATE
# Set the state (IDLE, ACTIVE) of an instrumented socket.
# @param SOCKET the instrumented socket
# @param STATE the new state
# @sa PSI_socket_state
# #ifdef HAVE_PSI_SOCKET_INTERFACE
MYSQL_SOCKET_SET_STATE = lambda SOCKET, STATE: None
inline_mysql_socket_set_state(SOCKET, STATE)
# #else
MYSQL_SOCKET_SET_STATE = lambda SOCKET, STATE: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_SOCKET_INTERFACE
#
# Instrumentation calls for MYSQL_START_SOCKET_WAIT.
# @sa MYSQL_START_SOCKET_WAIT.
static inline struct PSI_socket_locker*
inline_mysql_start_socket_wait(PSI_socket_locker_state *state, MYSQL_SOCKET mysql_socket, enum PSI_socket_operation op, size_t byte_count, const char *src_file, int src_line)
    struct PSI_socket_locker *locker
    if mysql_socket.m_psi != None:
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, op, byte_count, src_file, src_line)
    else:
        locker= None
    return locker

#
# Instrumentation calls for MYSQL_END_SOCKET_WAIT.
# @sa MYSQL_END_SOCKET_WAIT.
void: "inline" = None
inline_mysql_end_socket_wait(struct PSI_socket_locker *locker, size_t byte_count)
    if locker != None:
        PSI_SOCKET_CALL(locker, byte_count)

#
# Set the state (IDLE, ACTIVE) of an instrumented socket.
# @param socket the instrumented socket
# @param state the new state
# @sa PSI_socket_state
void: "inline" = None
inline_mysql_socket_set_state(MYSQL_SOCKET socket, enum PSI_socket_state state)
    if socket.m_psi != None:
        PSI_SOCKET_CALL(socket.m_psi, state)
# #endif /* HAVE_PSI_SOCKET_INTERFACE */

#
# @def mysql_socket_socket(K, D, T, P)
# Create a socket.
# @c mysql_socket_socket is a replacement for @c socket.
# @param K PSI_socket_key for this instrumented socket
# @param D Socket domain
# @param T Protocol type
# @param P Transport protocol

# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_socket = lambda K, D, T, P: None
inline_mysql_socket_socket(K, D, T, P)
# #else
mysql_socket_socket = lambda K, D, T, P: None
inline_mysql_socket_socket(D, T, P)
# #endif

#
# @def mysql_socket_bind(FD, AP, L)
# Bind a socket to a local port number and IP address
# @c mysql_socket_bind is a replacement for @c bind.
# @param FD Instrumented socket descriptor returned by socket()
# @param AP Pointer to local port number and IP address in sockaddr structure
# @param L  Length of sockaddr structure
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_bind = lambda FD, AP, L: None
inline_mysql_socket_bind(__FILE__, __LINE__, FD, AP, L)
# #else
mysql_socket_bind = lambda FD, AP, L: None
inline_mysql_socket_bind(FD, AP, L)
# #endif

#
# @def mysql_socket_getsockname(FD, AP, LP)
# Return port number and IP address of the local host
# @c mysql_socket_getsockname is a replacement for @c getsockname.
# @param FD Instrumented socket descriptor returned by socket()
# @param AP  Pointer to returned address of local host in @c sockaddr structure
# @param LP  Pointer to length of @c sockaddr structure
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_getsockname = lambda FD, AP, LP: None
inline_mysql_socket_getsockname(__FILE__, __LINE__, FD, AP, LP)
# #else
mysql_socket_getsockname = lambda FD, AP, LP: None
inline_mysql_socket_getsockname(FD, AP, LP)
# #endif

#
# @def mysql_socket_connect(FD, AP, L)
# Establish a connection to a remote host.
# @c mysql_socket_connect is a replacement for @c connect.
# @param FD Instrumented socket descriptor returned by socket()
# @param AP Pointer to target address in sockaddr structure
# @param L  Length of sockaddr structure
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_connect = lambda FD, AP, L: None
inline_mysql_socket_connect(__FILE__, __LINE__, FD, AP, L)
# #else
mysql_socket_connect = lambda FD, AP, L: None
inline_mysql_socket_connect(FD, AP, L)
# #endif

#
# @def mysql_socket_getpeername(FD, AP, LP)
# Get port number and IP address of remote host that a socket is connected to.
# @c mysql_socket_getpeername is a replacement for @c getpeername.
# @param FD Instrumented socket descriptor returned by socket() or accept()
# @param AP Pointer to returned address of remote host in sockaddr structure
# @param LP Pointer to length of sockaddr structure
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_getpeername = lambda FD, AP, LP: None
inline_mysql_socket_getpeername(__FILE__, __LINE__, FD, AP, LP)
# #else
mysql_socket_getpeername = lambda FD, AP, LP: None
inline_mysql_socket_getpeername(FD, AP, LP)
# #endif

#
# @def mysql_socket_send(FD, B, N, FL)
# Send data from the buffer, B, to a connected socket.
# @c mysql_socket_send is a replacement for @c send.
# @param FD Instrumented socket descriptor returned by socket() or accept()
# @param B  Buffer to send
# @param N  Number of bytes to send
# @param FL Control flags
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_send = lambda FD, B, N, FL: None
inline_mysql_socket_send(__FILE__, __LINE__, FD, B, N, FL)
# #else
mysql_socket_send = lambda FD, B, N, FL: None
inline_mysql_socket_send(FD, B, N, FL)
# #endif

#
# @def mysql_socket_recv(FD, B, N, FL)
# Receive data from a connected socket.
# @c mysql_socket_recv is a replacement for @c recv.
# @param FD Instrumented socket descriptor returned by socket() or accept()
# @param B  Buffer to receive to
# @param N  Maximum bytes to receive
# @param FL Control flags
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_recv = lambda FD, B, N, FL: None
inline_mysql_socket_recv(__FILE__, __LINE__, FD, B, N, FL)
# #else
mysql_socket_recv = lambda FD, B, N, FL: None
inline_mysql_socket_recv(FD, B, N, FL)
# #endif

#
# @def mysql_socket_sendto(FD, B, N, FL, AP, L)
# Send data to a socket at the specified address.
# @c mysql_socket_sendto is a replacement for @c sendto.
# @param FD Instrumented socket descriptor returned by socket()
# @param B  Buffer to send
# @param N  Number of bytes to send
# @param FL Control flags
# @param AP Pointer to destination sockaddr structure
# @param L  Size of sockaddr structure
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_sendto = lambda FD, B, N, FL, AP, L: None
inline_mysql_socket_sendto(__FILE__, __LINE__, FD, B, N, FL, AP, L)
# #else
mysql_socket_sendto = lambda FD, B, N, FL, AP, L: None
inline_mysql_socket_sendto(FD, B, N, FL, AP, L)
# #endif

#
# @def mysql_socket_recvfrom(FD, B, N, FL, AP, L)
# Receive data from a socket and return source address information
# @c mysql_socket_recvfrom is a replacement for @c recvfrom.
# @param FD Instrumented socket descriptor returned by socket()
# @param B  Buffer to receive to
# @param N  Maximum bytes to receive
# @param FL Control flags
# @param AP Pointer to source address in sockaddr_storage structure
# @param LP Size of sockaddr_storage structure
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_recvfrom = lambda FD, B, N, FL, AP, LP: None
inline_mysql_socket_recvfrom(__FILE__, __LINE__, FD, B, N, FL, AP, LP)
# #else
mysql_socket_recvfrom = lambda FD, B, N, FL, AP, LP: None
inline_mysql_socket_recvfrom(FD, B, N, FL, AP, LP)
# #endif

#
# @def mysql_socket_getsockopt(FD, LV, ON, OP, OL)
# Get a socket option for the specified socket.
# @c mysql_socket_getsockopt is a replacement for @c getsockopt.
# @param FD Instrumented socket descriptor returned by socket()
# @param LV Protocol level
# @param ON Option to query
# @param OP Buffer which will contain the value for the requested option
# @param OL Pointer to length of OP
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_getsockopt = lambda FD, LV, ON, OP, OL: None
inline_mysql_socket_getsockopt(__FILE__, __LINE__, FD, LV, ON, OP, OL)
# #else
mysql_socket_getsockopt = lambda FD, LV, ON, OP, OL: None
inline_mysql_socket_getsockopt(FD, LV, ON, OP, OL)
# #endif

#
# @def mysql_socket_setsockopt(FD, LV, ON, OP, OL)
# Set a socket option for the specified socket.
# @c mysql_socket_setsockopt is a replacement for @c setsockopt.
# @param FD Instrumented socket descriptor returned by socket()
# @param LV Protocol level
# @param ON Option to modify
# @param OP Buffer containing the value for the specified option
# @param OL Pointer to length of OP
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_setsockopt = lambda FD, LV, ON, OP, OL: None
inline_mysql_socket_setsockopt(__FILE__, __LINE__, FD, LV, ON, OP, OL)
# #else
mysql_socket_setsockopt = lambda FD, LV, ON, OP, OL: None
inline_mysql_socket_setsockopt(FD, LV, ON, OP, OL)
# #endif

#
# @def mysql_sock_set_nonblocking
# Set socket to non-blocking.
# @param FD instrumented socket descriptor
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_sock_set_nonblocking = lambda FD: None
inline_mysql_sock_set_nonblocking(__FILE__, __LINE__, FD)
# #else
mysql_sock_set_nonblocking = lambda FD: None
inline_mysql_sock_set_nonblocking(FD)
# #endif

#
# @def mysql_socket_listen(FD, N)
# Set socket state to listen for an incoming connection.
# @c mysql_socket_listen is a replacement for @c listen.
# @param FD Instrumented socket descriptor, bound and connected
# @param N  Maximum number of pending connections allowed.
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_listen = lambda FD, N: None
inline_mysql_socket_listen(__FILE__, __LINE__, FD, N)
# #else
mysql_socket_listen = lambda FD, N: None
inline_mysql_socket_listen(FD, N)
# #endif

#
# @def mysql_socket_accept(K, FD, AP, LP)
# Accept a connection from any remote host; TCP only.
# @c mysql_socket_accept is a replacement for @c accept.
# @param K PSI_socket_key for this instrumented socket
# @param FD Instrumented socket descriptor, bound and placed in a listen state
# @param AP Pointer to sockaddr structure with returned IP address and port of connected host
# @param LP Pointer to length of valid information in AP
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_accept = lambda K, FD, AP, LP: None
inline_mysql_socket_accept(__FILE__, __LINE__, K, FD, AP, LP)
# #else
mysql_socket_accept = lambda K, FD, AP, LP: None
inline_mysql_socket_accept(FD, AP, LP)
# #endif

#
# @def mysql_socket_close(FD)
# Close a socket and sever any connections.
# @c mysql_socket_close is a replacement for @c close.
# @param FD Instrumented socket descriptor returned by socket() or accept()
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_close = lambda FD: None
inline_mysql_socket_close(__FILE__, __LINE__, FD)
# #else
mysql_socket_close = lambda FD: None
inline_mysql_socket_close(FD)
# #endif

#
# @def mysql_socket_shutdown(FD, H)
# Disable receives and/or sends on a socket.
# @c mysql_socket_shutdown is a replacement for @c shutdown.
# @param FD Instrumented socket descriptor returned by socket() or accept()
# @param H  Specifies which operations to shutdown
# #ifdef HAVE_PSI_SOCKET_INTERFACE
mysql_socket_shutdown = lambda FD, H: None
inline_mysql_socket_shutdown(__FILE__, __LINE__, FD, H)
# #else
mysql_socket_shutdown = lambda FD, H: None
inline_mysql_socket_shutdown(FD, H)
# #endif

# #ifdef HAVE_PSI_SOCKET_INTERFACE
def inline_mysql_socket_register(category, info, count) -> None:
    PSI_SOCKET_CALL(category, info, count)
# #endif

# mysql_socket_socket

MYSQL_SOCKET: "inline" = None
inline_mysql_socket_socket
( #ifdef HAVE_PSI_SOCKET_INTERFACE PSI_socket_key key, #endif int domain, int type, int protocol)
    mysql_socket = MYSQL_INVALID_SOCKET
    mysql_socket.fd= socket(domain, type, protocol)

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if likely(mysql_socket.fd != INVALID_SOCKET):
        mysql_socket.m_psi= PSI_SOCKET_CALL(init_socket)
        (key, (const my_socket*)&mysql_socket.fd, None, 0)
    # #endif
    return mysql_socket

# mysql_socket_bind

int: "inline" = None
inline_mysql_socket_bind
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, const struct sockaddr *addr, socklen_t len)
    result: "int" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        state: "PSI_socket_locker_state" = None
        locker: "PSI_socket_locker" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_BIND, (size_t)0, src_file, src_line)

        # Instrumented code
        result= bind(mysql_socket.fd, addr, len)

        # Instrumentation end
        if result == 0:
            PSI_SOCKET_CALL(mysql_socket.m_psi, None, addr, len)

        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    result= bind(mysql_socket.fd, addr, len)
    return result

# mysql_socket_getsockname

int: "inline" = None
inline_mysql_socket_getsockname
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, struct sockaddr *addr, socklen_t *len)
    result: "int" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_BIND, (size_t)0, src_file, src_line)

        # Instrumented code
        result= getsockname(mysql_socket.fd, addr, len)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    result= getsockname(mysql_socket.fd, addr, len)

    return result

# mysql_socket_connect

int: "inline" = None
inline_mysql_socket_connect
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, const struct sockaddr *addr, socklen_t len)
    result: "int" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_CONNECT, (size_t)0, src_file, src_line)

        # Instrumented code
        result= connect(mysql_socket.fd, addr, len)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    result= connect(mysql_socket.fd, addr, len)

    return result

# mysql_socket_getpeername

int: "inline" = None
inline_mysql_socket_getpeername
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, struct sockaddr *addr, socklen_t *len)
    result: "int" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_BIND, (size_t)0, src_file, src_line)

        # Instrumented code
        result= getpeername(mysql_socket.fd, addr, len)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    result= getpeername(mysql_socket.fd, addr, len)

    return result

# mysql_socket_send

ssize_t: "inline" = None
inline_mysql_socket_send
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, const SOCKBUF_T *buf, size_t n, int flags)
    result: "ssize_t" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_SEND, n, src_file, src_line)

        # Instrumented code
        result= send(mysql_socket.fd, buf, IF_WIN((int),) n, flags)

        # Instrumentation end
        if locker != None:
            bytes_written: "size_t" = None
            bytes_written= (result > -1) ? result : 0
            PSI_SOCKET_CALL(locker, bytes_written)

        return result
    # #endif

    # Non instrumented code
    result= send(mysql_socket.fd, buf, IF_WIN((int),) n, flags)

    return result

# mysql_socket_recv

ssize_t: "inline" = None
inline_mysql_socket_recv
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, SOCKBUF_T *buf, size_t n, int flags)
    result: "ssize_t" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_RECV, (size_t)0, src_file, src_line)

        # Instrumented code
        result= recv(mysql_socket.fd, buf, IF_WIN((int),) n, flags)

        # Instrumentation end
        if locker != None:
            bytes_read: "size_t" = None
            bytes_read= (result > -1) ? result : 0
            PSI_SOCKET_CALL(locker, bytes_read)

        return result
    # #endif

    # Non instrumented code
    result= recv(mysql_socket.fd, buf, IF_WIN((int),) n, flags)

    return result

# mysql_socket_sendto

ssize_t: "inline" = None
inline_mysql_socket_sendto
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, const SOCKBUF_T *buf, size_t n, int flags, const struct sockaddr *addr, socklen_t addr_len)
    result: "ssize_t" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_SEND, n, src_file, src_line)

        # Instrumented code
        result= sendto(mysql_socket.fd, buf, IF_WIN((int),) n, flags, addr, addr_len)

        # Instrumentation end
        if locker != None:
            bytes_written: "size_t" = None
            bytes_written = (result > -1) ? result : 0
            PSI_SOCKET_CALL(locker, bytes_written)

        return result
    # #endif

    # Non instrumented code
    result= sendto(mysql_socket.fd, buf, IF_WIN((int),) n, flags, addr, addr_len)

    return result

# mysql_socket_recvfrom

ssize_t: "inline" = None
inline_mysql_socket_recvfrom
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, SOCKBUF_T *buf, size_t n, int flags, struct sockaddr *addr, socklen_t *addr_len)
    result: "ssize_t" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_RECV, (size_t)0, src_file, src_line)

        # Instrumented code
        result= recvfrom(mysql_socket.fd, buf, IF_WIN((int),) n, flags, addr, addr_len)

        # Instrumentation end
        if locker != None:
            bytes_read: "size_t" = None
            bytes_read = (result > -1) ? result : 0
            PSI_SOCKET_CALL(locker, bytes_read)

        return result
    # #endif

    # Non instrumented code
    result= recvfrom(mysql_socket.fd, buf, IF_WIN((int),) n, flags, addr, addr_len)

    return result

# mysql_socket_getsockopt

int: "inline" = None
inline_mysql_socket_getsockopt
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, int level, int optname, SOCKBUF_T *optval, socklen_t *optlen)
    result: "int" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_OPT, (size_t)0, src_file, src_line)

        # Instrumented code
        result= getsockopt(mysql_socket.fd, level, optname, optval, optlen)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    result= getsockopt(mysql_socket.fd, level, optname, optval, optlen)

    return result

# mysql_socket_setsockopt

int: "inline" = None
inline_mysql_socket_setsockopt
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, int level, int optname, const SOCKBUF_T *optval, socklen_t optlen)
    result: "int" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_OPT, (size_t)0, src_file, src_line)

        # Instrumented code
        result= setsockopt(mysql_socket.fd, level, optname, optval, optlen)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    result= setsockopt(mysql_socket.fd, level, optname, optval, optlen)

    return result

# set_socket_nonblock
int: "inline" = None
set_socket_nonblock(my_socket fd)
    ret = 0
    # #ifdef _WIN32
    if True:  # scoped block (python does not have those, so here is an if)
        nonblocking = 1
        ret= ioctlsocket(fd, FIONBIO, nonblocking)
    # #else
    if True:  # scoped block (python does not have those, so here is an if)
        fd_flags: "int" = None
        fd_flags= fcntl(fd, F_GETFL, 0)
        if fd_flags < 0:
            return errno
        # #if defined(O_NONBLOCK)
        fd_flags |= O_NONBLOCK
        # #elif defined(O_NDELAY)
        fd_flags |= O_NDELAY
        # #elif defined(O_FNDELAY)
        fd_flags |= O_FNDELAY
        # #else
        # #error "No definition of non-blocking flag found."
        # #endif /* O_NONBLOCK */
        if fcntl(fd, F_SETFL, fd_flags) == -1:
            ret= errno
    # #endif /* _WIN32 */
    return ret

# mysql_socket_set_nonblocking

int: "inline" = None
inline_mysql_sock_set_nonblocking
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket )
    result = 0

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_OPT, (size_t)0, src_file, src_line)

        # Instrumented code
        result= set_socket_nonblock(mysql_socket.fd)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    result= set_socket_nonblock(mysql_socket.fd)

    return result

# mysql_socket_listen

int: "inline" = None
inline_mysql_socket_listen
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, int backlog)
    result: "int" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_CONNECT, (size_t)0, src_file, src_line)

        # Instrumented code
        result= listen(mysql_socket.fd, backlog)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    result= listen(mysql_socket.fd, backlog)

    return result

# mysql_socket_accept

MYSQL_SOCKET: "inline" = None
inline_mysql_socket_accept
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, PSI_socket_key key, #endif MYSQL_SOCKET socket_listen, struct sockaddr *addr, socklen_t *addr_len)
    socket_accept = MYSQL_INVALID_SOCKET
    addr_length = (addr_len != None) ? *addr_len : 0

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if socket_listen.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, socket_listen.m_psi, PSI_SOCKET_CONNECT, (size_t)0, src_file, src_line)

        # Instrumented code
        socket_accept.fd= accept(socket_listen.fd, addr, addr_length)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)
    else:
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        # Non instrumented code
        socket_accept.fd= accept(socket_listen.fd, addr, addr_length)

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if likely(socket_accept.fd != INVALID_SOCKET):
        # Initialize the instrument with the new socket descriptor and address
        socket_accept.m_psi= PSI_SOCKET_CALL(init_socket)
        (key, (const my_socket*)&socket_accept.fd, addr, addr_length)
    # #endif

    return socket_accept

# mysql_socket_close

int: "inline" = None
inline_mysql_socket_close
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket)
    result: "int" = None

    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        # Instrumentation start
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_CLOSE, (size_t)0, src_file, src_line)

        # Instrumented code
        result= closesocket(mysql_socket.fd)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)
        # Remove the instrumentation for this socket.
        if mysql_socket.m_psi != None:
            PSI_SOCKET_CALL(mysql_socket.m_psi)

        return result
    # #endif

    # Non instrumented code
    result= closesocket(mysql_socket.fd)

    return result

# mysql_socket_shutdown

int: "inline" = None
inline_mysql_socket_shutdown
( #ifdef HAVE_PSI_SOCKET_INTERFACE const char *src_file, uint src_line, #endif MYSQL_SOCKET mysql_socket, int how)
    result: "int" = None

    # #ifdef _WIN32
    DisconnectEx = None
    if DisconnectEx == None:
        dwBytesReturned: "DWORD" = None
        guidDisconnectEx = WSAID_DISCONNECTEX
        WSAIoctl(mysql_socket.fd, SIO_GET_EXTENSION_FUNCTION_POINTER, guidDisconnectEx, len(GUID), DisconnectEx, len(DisconnectEx), dwBytesReturned, None, None)
    # #endif

    # Instrumentation start
    # #ifdef HAVE_PSI_SOCKET_INTERFACE
    if mysql_socket.m_psi != None:
        locker: "PSI_socket_locker" = None
        state: "PSI_socket_locker_state" = None
        locker= PSI_SOCKET_CALL(start_socket_wait)
        (state, mysql_socket.m_psi, PSI_SOCKET_SHUTDOWN, (size_t)0, src_file, src_line)

        # Instrumented code
        # #ifdef _WIN32
        if DisconnectEx:
            result= (DisconnectEx(mysql_socket.fd, None, (DWORD) 0, (DWORD) 0) == True) ? 0 : -1
        else:
            # #endif
            result= shutdown(mysql_socket.fd, how)

        # Instrumentation end
        if locker != None:
            PSI_SOCKET_CALL(locker, (size_t)0)

        return result
    # #endif

    # Non instrumented code
    # #ifdef _WIN32
    if DisconnectEx:
        result= (DisconnectEx(mysql_socket.fd, None, (DWORD) 0, (DWORD) 0) == True) ? 0 : -1
    else:
        # #endif
        result= shutdown(mysql_socket.fd, how)

    return result

# @} (end of group Socket_instrumentation)

# #endif
