# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_ssl_wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_ssl_wrapper.h` (174 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef SSL_WRAPPER_INCLUDED  (preprocessor? i barely know her)
SSL_WRAPPER_INCLUDED = True

# Copyright (c) 2016, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; version 2 of the License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA

from violite import *  # noqa: F403 (it is fine)

class ssl_wrappe_service:  # namespace (namespaces are just classes if you squint)

    def MY_ATTRIBUTE(default) -> "int":
        dummy_function_to_ensure_we_are_linked_into_the_server()

# ssl_wrappe_service

#
# Return version of SSL used in currect connection
#
# @param vio              VIO connection descriptor
# @param buffer           Character buffer in which the version is going to be placed
# @param buffer_size      Size of the character buffer
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_version(vio, version, version_size) -> None: ...

#
# Return cipher used in current connection
#
# @param vio              VIO connection descriptor
# @param buffer           Character buffer in which the cipher name is going to be placed
# @param buffer_size      Size of the character buffer
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_cipher(vio, cipher, cipher_size) -> None: ...

#
# Return cipher list that can be used for SSL
#
# @param vio                       VIO connection descriptor
# @param clipher_list              Pointer to an array of c-strings
# @param maximun_num_of_elements   Size of the pointer array
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_cipher_list(vio, clipher_list, maximun_num_of_elements) -> "long": ...

#
# Return the verification depth limit set in SSL
#
# @param vio              VIO connection descriptor
#
# @return
# -1 default values should be used
# >0 verification depth
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_verify_depth(vio) -> "long": ...

#
# Return the verification mode set in SSL
#
# @param vio              VIO connection descriptor
#
# @return
# -1 default values should be used
# >0 verification mode
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_verify_mode(vio) -> "long": ...

#
# Return issuer name form peers ssl certificate
#
# @param vio              VIO connection descriptor
# @param issuer           Character buffer in which the issuer name is going to be placed
# @param issuer_size      Size of character buffer for the issuer name
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_get_peer_certificate_issuer(vio, issuer, issuer_size) -> None: ...

#
# Return subject field form peers ssl certificate
#
# @param vio              VIO connection descriptor
# @param subject          Character buffer in which the subject is going to be placed
# @param subject_size     Size of character buffer for the subject
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_get_peer_certificate_subject(vio, subject, subject_size) -> None: ...

#
# Check is peer certificate is present and try to verify it
#
# @param vio                 VIO connection descriptor
#
# @return
# X509_V_OK verification of peer certificate succeeded
# -1        verification failed
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_get_verify_result_and_cert(vio) -> "long": ...

#
# Return the verification depth limit set in SSL context
#
# @param vio_ssl              VIO SSL contex descriptor
#
# @return
# -1 default values should be used
# >0 verification depth
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_ctx_verify_depth(vio_ssl) -> "long": ...

#
# Return the verification mode set in SSL context
#
# @param vio_ssl              VIO SSL contex descriptor
#
# @return
# -1 default values should be used
# >0 verification mode
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_ctx_verify_mode(vio_ssl) -> "long": ...

#
# Return the last day the server certificate is valid
#
# @param vio_ssl              VIO SSL contex descriptor
# @param no_after             Character buffer for to be filed with the date in human readble format
# @param no_after_size        Size of the character buffer
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_ctx_server_not_after(vio_ssl, no_after, no_after_size) -> None: ...

#
# Return the first day the server certificate is valid
#
# @param vio_ssl              VIO SSL contex descriptor
# @param no_before            Character buffer for to be filed with the date in human readble format
# @param no_before_size       Size of the character buffer
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_ctx_server_not_before(vio_ssl, no_before, no_before_size) -> None: ...

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_thread_cleanup() -> None: ...

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_sess_accept(vio_ssl) -> "long": ...

#
# Cleanup data allocated by SSL on thread stack
#
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def ssl_wrapper_sess_accept_good(vio_ssl) -> "long": ...

# #endif /* SSL_WRAPPER_INCLUDED */
