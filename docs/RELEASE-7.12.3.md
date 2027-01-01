# LocalTuya v7.12.3

Fixes [#50](https://github.com/Bildass/localtuya/issues/50).

LocalTuya now checks whether a device is disabled within the Home Assistant
config entry that owns it. This prevents a matching identifier in another
entry from affecting the connection decision and avoids the device registry
deprecation warning reported on Home Assistant 2026.12.1.

Older Home Assistant versions continue to use the previous lookup when the
entry-specific API is unavailable. No configuration changes are required.
