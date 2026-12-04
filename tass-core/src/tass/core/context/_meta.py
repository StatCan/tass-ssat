from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Paths():

    screenshots: Path = Path("./screenshots")
    results: Path = Path("./results")
    pages: Path = Path("./pages")
    jobs: Path = Path("./scenarios")


@dataclass(frozen=True)
class Includes():

    hooks: tuple[Path, ...] = ()
    commands: tuple[Path, ...] = ()


@dataclass(frozen=True)
class Meta():

    paths: Paths = field(default_factory=Paths())
    includes: Includes = field(default_factory=Includes())
