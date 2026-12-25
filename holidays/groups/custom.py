#  holidays
#  --------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Authors: Vacanza Team and individual contributors (see CONTRIBUTORS file)
#           dr-prodigy <dr.prodigy.github@gmail.com> (c) 2017-2023
#           ryanss <ryanssdev@icloud.com> (c) 2014-2017
#  Website: https://github.com/vacanza/holidays
#  License: MIT (see LICENSE file)

import warnings
from collections.abc import Iterable
from datetime import date

from holidays.helpers import _normalize_tuple


class StaticHolidays:
    """Helper class for special and substituted holidays support.

    Populates special and substituted holidays related data from one or more
    external classes.

    When multiple classes are provided, `special_*` dictionaries are merged by
    year (entries are appended), starting from a copy of the entity
    class-level dictionary of the same name, if there is one.

    Removal entries remove the special holidays merged before them:

    * `(month, day, None)` removes every entry for that date, whatever its
      name, including substituted holidays.
    * `(month, day, None, name)` removes only the `(month, day, name)` entry,
      leaving other entries for that date in place. `name` must be the same
      (untranslated) name the entry was declared with.

    The following applies to both forms:

    * Classes are processed in order, so a class that removes entries of
      another one must go after it, and a later class may add the date again.
      A child entity removing special holidays of its parent should therefore
      pass its class to the parent (`static_holidays_classes`) instead of calling
      `StaticHolidays.__init__` on its own before the parent does.
    * Only the dictionary it is declared in is affected. Companion entries in
      other dictionaries (e.g. `special_public_holidays_observed` or
      `special_<subdiv>_public_holidays`) need a removal entry of their own.
    * An entry that matches nothing is ignored, with a `UserWarning` issued.
    * Regular (non-special) holidays are never removed.

    Dictionaries of the provided classes are copied onto the instance and
    never mutated. `weekend_workdays` and `has_substituted_holidays` are
    derived from `special_public_holidays` after all classes have been merged.
    """

    def __init__(self, cls: type | Iterable[type]) -> None:
        """
        Args:
            cls:
                A static-holidays class, or an iterable of such classes to load
                and merge in order.
        """
        classes = (cls,) if isinstance(cls, type) else tuple(cls)
        for holiday_cls in classes:
            for attribute_name in holiday_cls.__dict__:
                # Special holidays.
                if (
                    attribute_name.startswith("special_")
                    and (value := getattr(holiday_cls, attribute_name, None))
                    and isinstance(value, dict)
                ):
                    # Start from a copy of the class-level dictionary, so it is not mutated.
                    if attribute_name not in self.__dict__:
                        inherited = getattr(self, attribute_name, None)
                        setattr(
                            self,
                            attribute_name,
                            dict(inherited) if isinstance(inherited, dict) else {},
                        )
                    special_holidays = self.__dict__[attribute_name]

                    for year, holidays_tuple in value.items():
                        entries = list(_normalize_tuple(special_holidays.get(year, ())))
                        for entry in _normalize_tuple(holidays_tuple):
                            match entry:
                                case (month, day, None, *name):  # Remove entry.
                                    # Drop entries starting with (month, day) or, when
                                    # the name is given, equal to (month, day, name).
                                    target = (month, day, *name)
                                    remaining = [
                                        item for item in entries if item[: len(target)] != target
                                    ]
                                    if len(remaining) == len(entries):
                                        warnings.warn(
                                            f"{holiday_cls.__name__}.{attribute_name}[{year}]: "
                                            f"removal entry {entry} does not match any "
                                            "special holiday.",
                                            UserWarning,
                                        )
                                    entries = remaining
                                case _:
                                    entries.append(entry)

                        # A year with no entries left is dropped.
                        if entries:
                            special_holidays[year] = tuple(entries)
                        else:
                            special_holidays.pop(year, None)

                    self.has_special_holidays = True

                # "Substituted" labels.
                elif attribute_name.startswith("substituted_") and (
                    value := getattr(holiday_cls, attribute_name, None)
                ):
                    setattr(self, attribute_name, value)

        # Derive weekend workdays and substituted holidays presence after merging all classes.
        self.weekend_workdays: set[date] = set()
        has_substituted_holidays = False
        for special_public_holidays in getattr(self, "special_public_holidays", {}).values():
            for special_public_holiday in _normalize_tuple(special_public_holidays):
                # Normally, special holiday is a (month, day, name) tuple.
                match special_public_holiday:
                    case (_, _, _, _):  # Same-year.
                        has_substituted_holidays = True
                    case (_, _, from_month, from_day, from_year):  # Cross-year.
                        self.weekend_workdays.add(date(from_year, from_month, from_day))
                        has_substituted_holidays = True

        # Assigned once (`__setattr__` is slow) and reset when no substituted holidays are left.
        self.has_substituted_holidays = has_substituted_holidays
