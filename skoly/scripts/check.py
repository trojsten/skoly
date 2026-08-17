import logging

import click

from skoly import districts, schools
from skoly.scripts import ROOT
from skoly.utils import normalize

logger = logging.Logger(__name__)


@click.command
def check():
    ROOT.mkdir(exist_ok=True)

    with open(ROOT / "schools.csv") as f:
        school_data = schools.load_from_ours(f)

    with open(ROOT / "districts.csv") as f:
        districts_data = districts.load_from_ours(f)

    schools.generate_short_names(school_data, districts_data)

    ok = True

    for school in school_data.values():
        normalized_name = normalize(school.name)

        if "  " in school.name:
            ok = False
            logger.warning("%s: double space in '%s'", school.eduid, school.name)

        if school.name.strip() != school.name:
            ok = False
            logger.warning(
                "%s: leading/trailing space in '%s'", school.eduid, school.name
            )

        for word in ("Skola", "skola"):
            if word in school.name:
                ok = False
                logger.warning(
                    "%s: potential hungarian word '%s' in '%s'",
                    school.eduid,
                    word,
                    school.name,
                )

        if school.official_name == school.our_name:
            ok = False
            logger.warning(
                "%s: our name is same as official name '%s'",
                school.eduid,
                school.name,
            )

        for suffix in (
            "ako org.",
            "ako sucast",
            ", organizacna",
            "ako organizacna",
            "s vyucovacim jazykom",
        ):
            if suffix in normalized_name:
                name_without_suffix = school.name[
                    : normalized_name.index(suffix)
                ].strip()
                if any(
                    s.name == name_without_suffix
                    and s.official_address == school.official_address
                    for s in school_data.values()
                ):
                    continue

                ok = False
                logger.warning(
                    "%s: potentially redundant suffix '%s' in '%s",
                    school.eduid,
                    suffix,
                    school.name,
                )
                break

        if len(school.short) < 3 or len(school.short) > 17:
            ok = False
            logger.warning(
                "%s: suboptimal short name: '%s'", school.eduid, school.short
            )

    if not ok:
        exit(1)
