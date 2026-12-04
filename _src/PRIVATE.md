# Password-protected pages

Pages with `encrypt: yes` in their front matter (the Equativ case studies, and the unpublished Attribution draft)
have their clear-text sources in `_src/private/`, which is git-ignored. The repo only holds:
- the encrypted pages at the site root (StatiCrypt, AES-256, images embedded),
- `_src/private-sources.tar.enc`, an encrypted backup of `_src/private/`.

Restore the sources:  openssl enc -d -aes-256-cbc -pbkdf2 -in _src/private-sources.tar.enc -pass pass:<password> | tar xz -C _src
Rebuild:  npm i staticrypt (in /home/claude/sc or STATICRYPT_DIR), then PAGE_PASSWORD=<password> python3 _src/build.py
Without PAGE_PASSWORD the encrypted pages are skipped and left untouched.
