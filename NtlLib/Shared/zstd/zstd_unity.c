/*
 * zstd v1.6.0 (https://github.com/facebook/zstd, BSD license, see LICENSE) built as one
 * translation unit for the resource packs. Same settings as zstd's build/single_file_libs/zstd-in.c,
 * without the dictionary builder.
 */
#define DEBUGLEVEL 0
#define MEM_MODULE
#undef  XXH_NAMESPACE
#define XXH_NAMESPACE ZSTD_
#undef  XXH_PRIVATE_API
#define XXH_PRIVATE_API
#undef  XXH_INLINE_ALL
#define XXH_INLINE_ALL
#define ZSTD_LEGACY_SUPPORT 0
#define ZSTD_TRACE 0
#define ZSTD_DISABLE_ASM 1

#define ZSTD_DEPS_NEED_MALLOC
#define ZSTD_DEPS_NEED_MATH64
#include "lib/common/zstd_deps.h"

#include "lib/common/debug.c"
#include "lib/common/entropy_common.c"
#include "lib/common/error_private.c"
#include "lib/common/fse_decompress.c"
#include "lib/common/threading.c"
#include "lib/common/pool.c"
#include "lib/common/zstd_common.c"

#include "lib/compress/fse_compress.c"
#include "lib/compress/hist.c"
#include "lib/compress/huf_compress.c"
#include "lib/compress/zstd_compress_literals.c"
#include "lib/compress/zstd_compress_sequences.c"
#include "lib/compress/zstd_compress_superblock.c"
#include "lib/compress/zstd_preSplit.c"
#include "lib/compress/zstd_compress.c"
#include "lib/compress/zstd_double_fast.c"
#include "lib/compress/zstd_fast.c"
#include "lib/compress/zstd_lazy.c"
#include "lib/compress/zstd_ldm.c"
#include "lib/compress/zstd_opt.c"
#ifdef ZSTD_MULTITHREAD
#include "lib/compress/zstdmt_compress.c"
#endif

#include "lib/decompress/huf_decompress.c"
#include "lib/decompress/zstd_ddict.c"
#include "lib/decompress/zstd_decompress.c"
#include "lib/decompress/zstd_decompress_block.c"
