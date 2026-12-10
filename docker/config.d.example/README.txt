Example of DBO_CONFIG_EXTRA_DIR (mounted read-only at /etc/dbo/config.d).

files/   copied verbatim into config/ before rendering (side files a server reads from config/).
         With DBO_CONFIG_MODE=copy the 6 main INIs also come from here, unchanged.
extra/   merged into the rendered INI with the same name (same [section] + key = this value wins,
         new keys/sections are appended). GameServer-all.ini is merged into every GameServer*.ini first.
Never put DB passwords here: they come from the environment (or *_FILE variables).
