import csv
import typing

DistrictsDict = dict[str, str]


def load_from_ours(file: typing.IO) -> DistrictsDict:
    districts = {}

    reader = csv.DictReader(file)

    for row in reader:
        districts[row["district"]] = row["short"]

    return districts
