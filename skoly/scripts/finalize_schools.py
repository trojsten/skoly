import click

from skoly import districts, schools
from skoly.scripts import ROOT


@click.command
def finalize():
    ROOT.mkdir(exist_ok=True)

    with open(ROOT / "schools.csv") as f:
        school_data = schools.load_from_ours(f)

    with open(ROOT / "districts.csv") as f:
        districts_data = districts.load_from_ours(f)

    schools.generate_short_names(school_data, districts_data)

    with open(ROOT / "final.csv", "w") as f:
        schools.write_to_final(school_data, f)
