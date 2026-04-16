from __future__ import annotations

import logging
from typing import Any
from typing import Optional
from typing import TYPE_CHECKING
from typing import Union

from sqlalchemy import types as sqltypes

from ...util import DispatchPriority
from ...util import PriorityDispatchResult

if TYPE_CHECKING:
    from sqlalchemy.sql.elements import quoted_name
    from sqlalchemy.sql.schema import Column

    from ...autogenerate.api import AutogenContext
    from ...operations.ops import AlterColumnOp
    from ...runtime.plugins import Plugin


log = logging.getLogger(__name__)


def _compare_type_setup(
    alter_column_op: AlterColumnOp,
    tname: Union[quoted_name, str],
    cname: Union[quoted_name, str],
    conn_col: Column[Any],
    metadata_col: Column[Any],
) -> bool:

    pass


def _user_compare_type(
    autogen_context: AutogenContext,
    alter_column_op: AlterColumnOp,
    schema: Optional[str],
    tname: Union[quoted_name, str],
    cname: Union[quoted_name, str],
    conn_col: Column[Any],
    metadata_col: Column[Any],
) -> PriorityDispatchResult:

    pass


def _dialect_impl_compare_type(
    autogen_context: AutogenContext,
    alter_column_op: AlterColumnOp,
    schema: Optional[str],
    tname: Union[quoted_name, str],
    cname: Union[quoted_name, str],
    conn_col: Column[Any],
    metadata_col: Column[Any],
) -> PriorityDispatchResult:

    pass


def setup(plugin: Plugin) -> None:
    plugin.add_autogenerate_comparator(
        _user_compare_type,
        "column",
        "types",
        priority=DispatchPriority.FIRST,
    )
    plugin.add_autogenerate_comparator(
        _dialect_impl_compare_type,
        "column",
        "types",
        priority=DispatchPriority.LAST,
    )
