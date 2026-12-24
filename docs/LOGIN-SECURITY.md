# Login security (SecureLogin)

By default the game client sends `sha3-256(password)` and the AuthServer compares it with `accounts.password_hash`,
which holds the same value. Whoever sees that value, on the network or in a copy of the `accounts` table, can log in
with it.

`SecureLogin` closes both. It is **off by default**, and off means nothing changes: no new packets, no database writes.

## What it does

| `[CONFIG]` `SecureLogin` in `AuthServer.ini` | Stored passwords | Clients with the login proof | Older clients |
|---|---|---|---|
| `0`, or missing | as they are | log in as before | log in as before |
| `1` | upgraded when the account next logs in | send a proof, never the hash | log in as before, still sending the hash |
| `2` | upgraded when the account next logs in | send a proof, never the hash | refused with the wrong-version message |

- **Stored passwords.** `password_hash` and `del_char_pw` become a salted record, `$dbo1$<iterations>$<salt>$<key>`, made with
  PBKDF2-HMAC-SHA256. A record can check a login but can't be used to log in.
- **Login proof.** The scheme is SCRAM (RFC 5802) with SHA-256. The server sends a random nonce, the client answers with a
  proof for that nonce, and a recorded proof is worth nothing afterwards.

The code is in `NtlLib/Shared/Util/NtlLoginProof.h`, tested by `tests/login_proof_regression.cpp`.

## Turning it on

1. Update the AuthServer **and the CharServer**. An old CharServer can't read the new `del_char_pw` records, so deleting a
   character would fail.
2. Existing databases: run `DboServer/Database/scripts/add_secure_login.sql` on the account database. The AuthServer
   refuses to start with `SecureLogin` on while the columns are too short.
3. Check your website or launcher. One that only **writes** `sha3-256(password)` on registration or a password change keeps
   working, because plain values are still accepted and upgraded at the next login. One that **reads** `password_hash` to check
   a login stops working for upgraded accounts, until it learns to check the records.
4. Set `SecureLogin = 1` under `[CONFIG]` in `AuthServer.ini` (Docker and systemd: `DBO_AUTH_SECURE_LOGIN=1`).
5. When every player has a client with the login proof, set it to `2`. Until then someone on the network can still
   capture the login of an older client.

Going back to `0` is safe: upgraded accounts still work, with every client. They keep their records; only a password reset
that writes `sha3-256(password)` makes a value plain again.

To check a login against a record, for example in a website:

```
hash      = hex(sha3_256(password))                                   # lowercase, 64 characters
salted    = pbkdf2_hmac_sha256(hash, unhex(salt), iterations, 32)
clientKey = hmac_sha256(key = salted, "Client Key")
valid     = hex(sha256(clientKey)) == key                             # the last field of the record
```

## What it does not do

- It does not encrypt the connection. The rest of the traffic, the one-time key for the character server and the
  password typed to delete a character included, is still readable on the network.
- Someone who records a login or copies the table can still try to guess weak passwords offline. Each guess now costs 120000
  iterations, and one guess no longer tests every account at once.
