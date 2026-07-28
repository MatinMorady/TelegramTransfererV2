from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class Route:

    id: Optional[int] = None

    name: str = ""

    enabled: bool = True

    status: str = "stopped"

    sources: List[int] = field(
        default_factory=list
    )

    destinations: List[int] = field(
        default_factory=list
    )

    settings: Dict = field(
        default_factory=dict
    )


@dataclass
class RouteStatistics:

    route_id: int

    sent: int = 0

    failed: int = 0

    skipped: int = 0

    deleted: int = 0

    last_message: Optional[int] = None

    last_run: Optional[str] = None


@dataclass
class RouteRun:

    route_id: int

    status: str = "running"

    retry_count: int = 0

    error: Optional[str] = None
