# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/sslopt_case.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/sslopt-case.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2016, Oracle and/or its affiliates. All rights reserved.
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

# #if defined(HAVE_OPENSSL) && !defined(EMBEDDED_LIBRARY)  (preprocessor? i barely know her)

# #ifndef MYSQL_CLIENT
# #error This header is supposed to be used only in the client
# #endif

case OPT_SSL_MODE:
    opt_ssl_mode= find_type_or_exit(argument, ssl_mode_typelib, opt.name)
ssl_mode_set_explicitly= True
break
case OPT_SSL_SSL:
    def CLIENT_WARN_DEPRECATED(ssl, mode): ...
if not opt_use_ssl_arg:
    opt_ssl_mode= SSL_MODE_DISABLED
elif opt_ssl_mode < SSL_MODE_REQUIRED:
    opt_ssl_mode= SSL_MODE_REQUIRED
break
case OPT_SSL_VERIFY_SERVER_CERT:
    def CLIENT_WARN_DEPRECATED(cert, mode=VERIFY_IDENTITY"): ...
if not opt_ssl_verify_server_cert_arg:
    if opt_ssl_mode >= SSL_MODE_VERIFY_IDENTITY:
        opt_ssl_mode= SSL_MODE_VERIFY_CA
else:
    opt_ssl_mode= SSL_MODE_VERIFY_IDENTITY
break
case OPT_SSL_CA:
    case OPT_SSL_CAPATH:
        # Don't change ssl-mode if set explicitly.
        if not ssl_mode_set_explicitly:
            opt_ssl_mode= SSL_MODE_VERIFY_CA
break
case OPT_SSL_KEY:
    case OPT_SSL_CERT:
        case OPT_SSL_CIPHER:
            case OPT_SSL_CRL:
                case OPT_SSL_CRLPATH:
                    case OPT_TLS_VERSION:
                        # #ifdef HAVE_YASSL
                        # crl has no effect in yaSSL.
                        opt_ssl_crl= None
opt_ssl_crlpath= None
# #endif /* HAVE_YASSL */
break
# #endif /* HAVE_OPENSSL */
