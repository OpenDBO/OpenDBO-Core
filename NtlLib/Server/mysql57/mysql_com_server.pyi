# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql_com_server.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql_com_server.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2011, Oracle and/or its affiliates. All rights reserved.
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

#
# Definitions private to the server,
# used in the networking layer to notify specific events.

# #ifndef _mysql_com_server_h  (preprocessor? i barely know her)
_mysql_com_server_h = True

st_net_server = object  # forward declaration (python: "what is a forward declaration")

# typedef void (*before_header_callback_fn)
(struct st_net *net, void *user_data, size_t count)

# typedef void (*after_header_callback_fn)
(struct st_net *net, void *user_data, size_t count, my_bool rc)

@dataclass  # was a struct
class st_net_server:
    self.m_before_header: "before_header_callback_fn" = None
    self.m_after_header: "after_header_callback_fn" = None
    self.m_user_data: "void" = None

NET_SERVER = struct st_net_server

# #endif
