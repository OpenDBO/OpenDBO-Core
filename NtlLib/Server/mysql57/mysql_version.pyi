# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql_version.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql_version.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright Abandoned 1996,1999 TCX DataKonsult AB & Monty Program KB
# & Detron HB, 1996, 1999-2004, 2007 MySQL AB.
# This file is public domain and comes with NO WARRANTY of any kind

# Version numbers for protocol & mysqld

# #ifndef _mysql_version_h  (preprocessor? i barely know her)
_mysql_version_h = True

PROTOCOL_VERSION = 10
MYSQL_SERVER_VERSION = "5.7.18"
MYSQL_BASE_VERSION = "mysqld-5.7"
MYSQL_SERVER_SUFFIX_DEF = ""
FRM_VER = 6
MYSQL_VERSION_ID = 50718
MYSQL_PORT = 3306
MYSQL_PORT_DEFAULT = 0
MYSQL_UNIX_ADDR = "/tmp/mysql.sock"
MYSQL_CONFIG_NAME = "my"
MYSQL_COMPILATION_COMMENT = "MySQL Community Server (GPL)"
LIBMYSQL_VERSION = "5.7.18"
LIBMYSQL_VERSION_ID = 50718
SYS_SCHEMA_VERSION = "1.5.1"

# #ifndef LICENSE
LICENSE = GPL
# #endif /* LICENSE */

# #endif /* _mysql_version_h */
