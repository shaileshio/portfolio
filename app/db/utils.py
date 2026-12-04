from enum import Enum


def enum_values[E: Enum](enum_cls: type[E]) -> list[str]:
    return [member.value for member in enum_cls.__members__.values()]
