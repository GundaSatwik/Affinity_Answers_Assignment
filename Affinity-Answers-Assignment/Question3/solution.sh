#!/bin/sh

# --------------------------------------------------
# Affinity Answers - Question 3
#
# Downloads a CSV file containing S&P 500 company
# information and outputs:
#
# Company Name | Location | Founded Year
#
# sorted by founding year.
# --------------------------------------------------

set -eu

if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <csv-url>"
    exit 1
fi

URL="$1"

TMP_FILE="$(mktemp)"

cleanup() {
    rm -f "$TMP_FILE"
}

trap cleanup EXIT

echo "Downloading CSV..."

if ! curl -fsSL "$URL" -o "$TMP_FILE"; then
    echo "Error: Unable to download CSV."
    exit 1
fi

echo
printf "%-40s %-25s %-10s\n" "Company" "Location" "Founded"

awk -F',' '
NR==1 { next }

{
    company=$1
    location=$4
    founded=$6

    if(founded!="")
        print company "|" location "|" founded
}
' "$TMP_FILE" |
sort -t'|' -k3,3n |
awk -F'|' '
{
    printf "%-40s %-25s %-10s\n",
           $1,
           $2,
           $3
}'