from __future__ import annotations

import logging
from typing import Any
from typing import Optional
from typing import TYPE_CHECKING
from typing import Union

from ...operations import ops
from ...util import PriorityDispatchResult

if TYPE_CHECKING:

    from sqlalchemy.sql.elements import quoted_name
    from sqlalchemy.sql.schema import Column
    from sqlalchemy.sql.schema import Table

    from ..api import AutogenContext
    from ...operations.ops import AlterColumnOp
    from ...operations.ops import ModifyTableOps
    from ...runtime.plugins import Plugin

log = logging.getLogger(__name__)


def _compare_column_comment(
    autogen_context: AutogenContext,
    alter_column_op: AlterColumnOp,
    schema: Optional[str],
    tname: Union[quoted_name, str],
    cname: quoted_name,
    conn_col: Column[Any],
    metadata_col: Column[Any],
) -> PriorityDispatchResult:
    pass


def _compare_table_comment(
    autogen_context: AutogenContext,
    modify_table_ops: ModifyTableOps,
    schema: Optional[str],
    tname: Union[quoted_name, str],
    conn_table: Optional[Table],
    metadata_table: Optional[Table],
) -> PriorityDispatchResult:
    pass


def setup(plugin: Plugin) -> None:
    plugin.add_autogenerate_comparator(
        _compare_column_comment,
        "column",
        "comments",
    )
    plugin.add_autogenerate_comparator(
        _compare_table_comment,
        "table",
        "comments",
    )
