#!/bin/sh
set -eu
# Trusted image helper. The supplied file path is passed as data, never evaluated as shell code.
export PGDATA=/tmp/fluffycode-postgres
export PGHOST=/tmp
export PGUSER=learner
export PGDATABASE=postgres
initdb --username=learner --auth=trust --no-locale --encoding=UTF8 > /tmp/initdb.log 2>&1 || {
    cat /tmp/initdb.log >&2
    exit 125
}
pg_ctl -D "$PGDATA" -l /tmp/postgres.log -w start -o "-k /tmp -c listen_addresses='' -c shared_buffers=16MB -c max_connections=5 -c fsync=off" >/dev/null || {
    cat /tmp/postgres.log >&2
    exit 125
}
trap 'pg_ctl -D "$PGDATA" -m immediate stop >/dev/null 2>&1 || true' EXIT
psql --no-psqlrc --set=ON_ERROR_STOP=1 --file="$1"
