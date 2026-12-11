# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/keycache.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/keycache.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2003, 2015, Oracle and/or its affiliates. All rights reserved.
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

# Key cache variable structures

# #ifndef _keycache_h  (preprocessor? i barely know her)
_keycache_h = True

from my_sys.h_____________________________.__flush_type__. import *  # noqa: F403 (it is fine)

C_MODE_START

# declare structures that is used by st_key_cache

st_block_link = object  # forward declaration (python: "what is a forward declaration")
BLOCK_LINK = struct st_block_link
st_hash_link = object  # forward declaration (python: "what is a forward declaration")
HASH_LINK = struct st_hash_link

# Thread specific variables
@dataclass  # was a struct
class st_keycache_thread_var:
    self.suspend: "mysql_cond_t" = None
    struct st_keycache_thread_var *next,**prev
    self.opt_info: "void" = None

# info about requests in a waiting queue
@dataclass  # was a struct
class st_keycache_wqueue:
    self.last_thread: "st_keycache_thread_var" = None
    /* circular list of waiting threads */

CHANGED_BLOCKS_HASH = 128 /* must be power of 2 */

#
# The key cache structure
# It also contains read-only statistics parameters.

@dataclass  # was a struct
class st_key_cache:
    self.key_cache_inited: "my_bool" = None
    self.in_resize: "my_bool" = None
    /* True during resize operation */
    self.resize_in_flush: "my_bool" = None
    /* True during flush of resize operation */
    self.can_be_used: "my_bool" = None
    /* usage of cache for read/write is allowed */
    self.key_cache_mem_size: "size_t" = None
    /* specified size of the cache memory */
    self.key_cache_block_size: "uint" = None
    /* size of the page buffer of a cache block */
    self.min_warm_blocks: "ulonglong" = None
    /* min number of warm blocks
    */
    self.age_threshold: "ulonglong" = None
    /* age threshold for hot blocks */
    self.keycache_time: "ulonglong" = None
    /* total number of block link operations */
    self.hash_entries: "uint" = None
    /* max number of entries in the hash table */
    self.hash_links: "int" = None
    /* max number of hash links */
    self.hash_links_used: "int" = None
    /* number of hash links currently used */
    self.disk_blocks: "int" = None
    /* max number of blocks in the cache */
    self.blocks_used: "ulong" = None
    /* maximum number of concurrently used blocks */
    self.blocks_unused: "ulong" = None
    /* number of currently unused blocks */
    self.blocks_changed: "ulong" = None
    /* number of currently dirty blocks */
    self.warm_blocks: "ulong" = None
    /* number of blocks in warm sub-chain */
    self.cnt_for_resize_op: "ulong" = None
    /* counter to block resize operation */
    self.blocks_available: "long" = None
    /* number of blocks available in the LRU chain */
    self.hash_root: "HASH_LINK" = None
    /* arr. of entries into hash table buckets */
    self.hash_link_root: "HASH_LINK" = None
    /* memory for hash table links */
    self.free_hash_list: "HASH_LINK" = None
    /* list of free hash links */
    self.free_block_list: "BLOCK_LINK" = None
    /* list of free blocks */
    self.block_root: "BLOCK_LINK" = None
    /* memory for block links */
    self.block_mem: "uchar" = None
    /* memory for block buffers */
    self.used_last: "BLOCK_LINK" = None
    /* ptr to the last block of the LRU chain */
    self.used_ins: "BLOCK_LINK" = None
    /* ptr to the insertion block in LRU chain */
    self.cache_lock: "mysql_mutex_t" = None
    /* to lock access to the cache structure */
    self.resize_queue: "KEYCACHE_WQUEUE" = None
    /* threads waiting during resize operation */
    #
    # Waiting for a zero resize count. Using a queue for symmetry though
    # only one thread can wait here.
    self.waiting_for_resize_cnt: "KEYCACHE_WQUEUE" = None
    self.waiting_for_hash_link: "KEYCACHE_WQUEUE" = None
    /* waiting for a free hash link */
    self.waiting_for_block: "KEYCACHE_WQUEUE" = None
    /* requests waiting for a free block */
    self.changed_blocks = [None] * CHANGED_BLOCKS_HASH  # was BLOCK_LINK[CHANGED_BLOCKS_HASH]
    /* hash for dirty file bl.*/
    self.file_blocks = [None] * CHANGED_BLOCKS_HASH  # was BLOCK_LINK[CHANGED_BLOCKS_HASH]
    /* hash for other file bl.*/

    #
    # The following variables are and variables used to hold parameters for
    # initializing the key cache.

    self.param_buff_size: "ulonglong" = None
    /* size the memory allocated for the cache */
    self.param_block_size: "ulonglong" = None
    /* size of the blocks in the key cache */
    self.param_division_limit: "ulonglong" = None
    /* min. percentage of warm blocks */
    self.param_age_threshold: "ulonglong" = None
    /* determines when hot block is downgraded */

    # Statistics variables. These are reset in reset_key_cache_counters().
    self.global_blocks_changed: "ulong" = None
    /* number of currently dirty blocks */
    ulonglong global_cache_w_requests;/* number of write requests (write hits) */
    self.global_cache_write: "ulonglong" = None
    /* number of writes from cache to files */
    ulonglong global_cache_r_requests;/* number of read requests (read hits) */
    self.global_cache_read: "ulonglong" = None
    /* number of reads from files to cache */

    self.blocks: "int" = None
    /* max number of blocks in the cache */
    self.in_init: "my_bool" = None
    /* Set to 1 in MySQL during init/resize */

# The default key cache
extern KEY_CACHE dflt_key_cache_var, *dflt_key_cache

def init_key_cache(keycache, key_cache_block_size, use_mem, division_limit, age_threshold) -> "int": ...
def resize_key_cache(keycache, thread_var, key_cache_block_size, use_mem, division_limit, age_threshold) -> "int": ...
def key_cache_read(keycache, thread_var, file, filepos, level, buff, length, block_length, return_buffer) -> "uchar": ...
def key_cache_insert(keycache, thread_var, file, filepos, level, buff, length) -> "int": ...
def key_cache_write(keycache, thread_var, file, filepos, level, buff, length, block_length, force_write) -> "int": ...
def flush_key_blocks(keycache, thread_var, file, type) -> "int": ...
def end_key_cache(keycache, cleanup) -> None: ...

# Functions to handle multiple key caches
def multi_keycache_init() -> "my_bool": ...
def multi_keycache_free() -> None: ...
def multi_key_cache_search(key, length) -> "KEY_CACHE": ...
def multi_key_cache_set(key, length, key_cache) -> "my_bool": ...
def multi_key_cache_change(old_data, new_data) -> None: ...
def reset_key_cache_counters(name, key_cache) -> "int": ...
C_MODE_END
# #endif /* _keycache_h */
