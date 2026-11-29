#!/usr/bin/env bash
# Booking API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Booking API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search Tokyo
#   bash examples/curl.sh profile "<hotel url>" # search 结果里的 url / the url from a search result
#   bash examples/curl.sh reviews "<hotel url>" # search 结果里的 url / the url from a search result
#   bash examples/curl.sh prices "<hotel url>"  # search 结果里的 url / the url from a search result
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|profile|reviews|prices> <value>"}
value=${2:?"value: a destination or a hotel url"}

case "$action" in
  search)                     params="{\"keyword\":\"$value\"}" ;;
  profile | reviews | prices) params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, profile, reviews or prices)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"booking\",\"action\":\"$action\",\"params\":$params}"
echo
