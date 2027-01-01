#!/bin/bash
# Build the web site and copy it to the web server.
#
# The destination is not kept here, because this repository is public. Set
# DITD_SITE_TARGET to the account, host and directory, as scp expects them:
#
#   DITD_SITE_TARGET=user@host.example:ditd-codes ./upload.sh

set -eu

cd "$(dirname "$0")"

if [ -z "${DITD_SITE_TARGET:-}" ]; then
    echo "Set DITD_SITE_TARGET to the destination, such as user@host.example:directory" >&2
    exit 1
fi
case "$DITD_SITE_TARGET" in
    *:?*) ;;
    *)
        echo "DITD_SITE_TARGET must name a host and a directory, such as user@host.example:directory" >&2
        exit 1
        ;;
esac

python3 build.py
echo "Copying the site to the web server"
scp -q -r output/. "$DITD_SITE_TARGET"
echo "Site uploaded"
