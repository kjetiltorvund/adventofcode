#!/usr/bin/env python3

import sys

def readData(filename: str) -> str:
    with open(filename, "r", encoding="utf-8") as f:
        data = f.read().strip().replace("\r\n", "\n")
    print(data)
    return data

def cleanData(data: str) -> list[str]:
    return [line.strip() for line in data.split("\n")]

def part_one(data: dict[str, int]) -> int:
    sortedDesc = dict(sorted(data.items(), key=lambda item: item[1], reverse=True))
    nr1 = int(list(sortedDesc.keys())[0])
    nr2 = int(list(sortedDesc.keys())[1])
    nr3 = int(list(sortedDesc.keys())[2])
    return nr1 * nr2 * nr3


def part_two(data: dict[str, int]) -> int:
    sortedDesc = dict(sorted(data.items(), key=lambda item: item[1], reverse=False))
    nr1 = int(list(sortedDesc.keys())[0])
    nr2 = int(list(sortedDesc.keys())[1])
    nr3 = int(list(sortedDesc.keys())[2])
    return nr1 * nr2 * nr3

def main() -> int:
    print("Hello, World!")

    from pathlib import Path

    print(list(Path(".").iterdir()))  # List the files in the current directory

    data = readData("day1/inputdata.txt")

    data = cleanData(data)

    mappedData = {}

    for line in data:
        if len(mappedData.keys()) == 0:
            mappedData[line] = 1
        else:
            mappedData[line] = mappedData.get(line, 0) + 1

    print(part_one(mappedData))
    print(part_two(mappedData))

    return 0

if __name__ == "__main__":
    sys.exit(main())