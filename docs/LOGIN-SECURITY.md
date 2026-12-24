# Login security

- **Stored passwords.** `accounts.password_hash` and `accounts.del_char_pw` hold a salted record made with PBKDF2-HMAC-SHA256.
  A record can check a login but can't be used to log in.
- **Login proof.** The client doesn't send the password or its hash. The server sends a random nonce and the client answers
  with a proof for that nonce, so a recorded login is worth nothing afterwards (SCRAM, RFC 5802, with SHA-256).

The code is in `NtlLib/Shared/Util/NtlLoginProof.h`.

## Existing servers

- **Accounts keep working, with the same password.** The columns held `sha3-256(password)`; the AuthServer turns that into a
  record when the account logs in. The table itself does not change.
- **Clients have to update.** The login came with client version 1.70, and the AuthServer refuses older ones with the
  wrong-version message. The old login, which sent `sha3-256(password)`, is gone.
- **Update the AuthServer and the CharServer together.** An older CharServer can't read the records, so players couldn't delete
  characters.
- **Older servers can't read the records.** Going back to one means resetting the passwords of upgraded accounts, or restoring
  a backup of the `accounts` table.
- **Websites.** Writing `sha3-256(password)` on registration or a password change keeps working. Checking a login by comparing
  with `password_hash` has to change to:

```
hash      = hex(sha3_256(password))              # lowercase; still what the column holds before the first login
data      = base64_decode(record without "$d1$") # no padding; 12 bytes of salt, then 32 bytes of key
salted    = pbkdf2_hmac_sha256(hash, salt, 120000 iterations, 32 bytes)
clientKey = hmac_sha256(key = salted, "Client Key")
valid     = sha256(clientKey) == key
```

## What it does not do

- It does not encrypt the connection. The rest of the traffic, the one-time key for the character server and the
  password typed to delete a character included, is still readable on the network.
- Someone who copies the table can still guess weak passwords, at 120000 iterations per guess and account.
