#!/bin/bash
# SPDX-License-Identifier: Apache-2.0
# usage: gql.sh '<graphql query>'  -> prints JSON
q=$(/usr/bin/python3 -I -c 'import json,sys; print(json.dumps({"query": sys.argv[1]}))' "$1")
curl -s -m 120 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d "$q"
