# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/plugin_keyring.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/plugin_keyring.h` (110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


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

# #ifndef MYSQL_PLUGIN_KEYRING_INCLUDED  (preprocessor? i barely know her)
MYSQL_PLUGIN_KEYRING_INCLUDED = True

#
# API for keyring plugin. (MYSQL_KEYRING_PLUGIN)

from plugin import *  # noqa: F403 (it is fine)
MYSQL_KEYRING_INTERFACE_VERSION = 0x0100

#
# The descriptor structure for the plugin, that is referred from
# st_mysql_plugin.

@dataclass  # was a struct
class st_mysql_keyring:
    self.interface_version: "int" = None
    # !
    # Add key to the keyring.
    #
    # Obfuscates and adds the key to the keyring. The key is associated with
    # key_id and user_id (unique key identifier).
    #
    # @param[in] key_id   id of the key to store
    # @param[in] key_type type of the key to store
    # @param[in] user_id  id of the owner of the key
    # @param[in] key      the key itself to be stored. The memory of the key is
    # copied by the keyring, thus the key itself can be freed
    # after it was stored in the keyring.
    # @param[in] key_len  the length of the key to be stored
    #
    # @return Operation status
    # @retval 0 OK
    # @retval 1 ERROR
    def my_bool(self, key_id, key_type, user_id, key, key_len): ...
    # !
    # Fetches key from the keyring.
    #
    # De-obfuscates and retrieves key associated with key_id and user_id from the
    # keyring.
    #
    # @param[in]  key_id   id of the key to fetch
    # @param[out] key_type type of the fetched key
    # @param[in]  user_id  id of the owner of the key
    # @param[out] key      the fetched key itself. The memory for this key is
    # allocated by the keyring and needs to be freed by the
    # user when no longer needed. Prior to freeing the memory
    # it needs to be obfuscated or zeroed.
    # @param[out] key_len  the length of the fetched key
    #
    # @return Operation status
    # @retval 0 OK
    # @retval 1 ERROR
    def my_bool(self, key_id, key_type, user_id, key, key_len): ...

    # !
    # Removes key from the keyring.
    #
    # Removes the key associated with key_id and user_id from the
    # keyring.
    #
    # @param[in]  key_id   id of the key to remove
    # @param[in]  user_id  id of the owner of the key to remove
    #
    # @return Operation status
    # @retval 0 OK
    # @retval 1 ERROR
    def my_bool(self, key_id, user_id): ...

    # !
    # Generates and stores the key.
    #
    # Generates a random key of length key_len, associates it with key_id, user_id
    # and stores it in the keyring.
    #
    # @param[in] key_id   id of the key to generate
    # @param[in] key_type type of the key to generate
    # @param[in] user_id  id of the owner of the generated key
    # @param[in] key_len  length of the key to generate
    #
    # @return Operation status
    # @retval 0 OK
    # @retval 1 ERROR
    def my_bool(self, key_id, key_type, user_id, key_len): ...
# #endif
