#!/bin/bash
# args: uuid offset size path
D=https://open-science.ub.ovgu.de/tomcat/server/api/core/bitstreams
out="data/${4#./human_phantom/}"; mkdir -p "$(dirname "$out")"
[ -f "$out" ] && [ "$(stat -c%s "$out")" = "$3" ] && exit 0
curl -sSL --retry 5 --retry-delay 3 -C - -r "$2-$(( $2 + $3 - 1 ))" -o "$out.part" "$D/$1/content" 2>/dev/null || curl -sSL --retry 5 -r "$2-$(( $2 + $3 - 1 ))" -o "$out.part" "$D/$1/content"
[ "$(stat -c%s "$out.part")" = "$3" ] && mv "$out.part" "$out" && echo "ok $out" || echo "INCOMPLETE $out"
