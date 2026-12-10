#!/bin/sh
# Builds the web root for the Exposed .git challenge.
# Usage: build-repo.sh <site-template-dir> <output-dir>
# The output dir becomes a git repo whose HISTORY contains the flag, while the
# working tree (what the web server shows) does not.
set -eu

SRC="$1"
OUT="$2"
if [ -z "${FLAG:-}" ]; then
  FLAG='SPA{g1t_n3v3r_f0rg3ts}'
fi

rm -rf "$OUT"
mkdir -p "$OUT"
cd "$OUT"

git init -q -b main
git config user.name "Dev Intern"
git config user.email "intern@acme.local"

commit() {
  # $1 = message, $2 = date
  GIT_AUTHOR_DATE="$2" GIT_COMMITTER_DATE="$2" git commit -q -m "$1"
}

# 1. Initial site
cp "$SRC/index.html" index.html
git add index.html
commit "Initial commit: coming soon page" "2024-03-01T10:00:00"

# 2. Oops: config with secrets (decoy values plus the real flag)
cat > config.env <<EOF
APP_ENV=production
DB_HOST=db.acme.local
DB_USER=webapp
DB_PASSWORD=hunter2
ADMIN_TOKEN=${FLAG}
EOF
git add config.env
commit "Add production config" "2024-03-02T14:30:00"

# 3. Cleanup: remove the secrets, but git remembers
git rm -q config.env
printf 'config.env\n.env\n' > .gitignore
git add .gitignore
commit "Remove secrets from repo (oops)" "2024-03-02T14:45:00"

# 4. Harmless later commit
sed -i 's#Nothing to see here.#Nothing to see here, really.#' index.html
git add index.html
commit "Tweak homepage text" "2024-03-05T09:15:00"

# Lets plain `git clone http://host/.git` work over the dumb HTTP protocol
git update-server-info
