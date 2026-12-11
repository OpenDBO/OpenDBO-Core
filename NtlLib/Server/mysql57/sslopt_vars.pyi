# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/sslopt_vars.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/sslopt-vars.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef SSLOPT_VARS_INCLUDED  (preprocessor? i barely know her)
SSLOPT_VARS_INCLUDED = True

# #if defined(HAVE_OPENSSL) && !defined(EMBEDDED_LIBRARY)

# #ifndef MYSQL_CLIENT
# #error This header is supposed to be used only in the client
# #endif

const char *ssl_mode_names_lib[] =
{"DISABLED", "PREFERRED", "REQUIRED", "VERIFY_CA", "VERIFY_IDENTITY",
NullS }
ssl_mode_typelib = [array_elements(ssl_mode_names_lib) - 1, "",
ssl_mode_names_lib, None}

opt_ssl_mode = SSL_MODE_PREFERRED
opt_ssl_ca = 0
opt_ssl_capath = 0
opt_ssl_cert = 0
opt_ssl_cipher = 0
opt_ssl_key = 0
opt_ssl_crl = 0
opt_ssl_crlpath = 0
opt_tls_version = 0
ssl_mode_set_explicitly = False
opt_use_ssl_arg = True
opt_ssl_verify_server_cert_arg = False

def set_client_ssl_options(mysql) -> None:
    #
    # Print a warning if explicitly defined combination of --ssl-mode other than
    # VERIFY_CA or VERIFY_IDENTITY with explicit --ssl-ca or --ssl-capath values.
    if ssl_mode_set_explicitly and opt_ssl_mode < SSL_MODE_VERIFY_CA and (opt_ssl_ca or opt_ssl_capath):
        print("WARNING: no verification of server certificate will be done. " "Use --ssl-mode=VERIFY_CA or VERIFY_IDENTITY.\n")

    # Set SSL parameters: key, cert, ca, capath, cipher, clr, clrpath.
    if opt_ssl_mode >= SSL_MODE_VERIFY_CA:
        mysql_ssl_set(mysql, opt_ssl_key, opt_ssl_cert, opt_ssl_ca, opt_ssl_capath, opt_ssl_cipher)
    else:
        mysql_ssl_set(mysql, opt_ssl_key, opt_ssl_cert, None, None, opt_ssl_cipher)
    mysql_options(mysql, MYSQL_OPT_SSL_CRL, opt_ssl_crl)
    mysql_options(mysql, MYSQL_OPT_SSL_CRLPATH, opt_ssl_crlpath)
    mysql_options(mysql, MYSQL_OPT_TLS_VERSION, opt_tls_version)
    mysql_options(mysql, MYSQL_OPT_SSL_MODE, opt_ssl_mode)

SSL_SET_OPTIONS = lambda mysql: set_client_ssl_options(mysql);
# #else
SSL_SET_OPTIONS = lambda mysql: do { } while(0)
# #endif
# #endif /* SSLOPT_VARS_INCLUDED */
