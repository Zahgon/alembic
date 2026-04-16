from __future__ import annotations

from typing import Any
from typing import Dict
from typing import Literal
from typing import overload
from typing import Set

from sqlalchemy import CHAR
from sqlalchemy import CheckConstraint
from sqlalchemy import Column
from sqlalchemy import event
from sqlalchemy import ForeignKey
from sqlalchemy import Index
from sqlalchemy import inspect
from sqlalchemy import Integer
from sqlalchemy import MetaData
from sqlalchemy import Numeric
from sqlalchemy import PrimaryKeyConstraint
from sqlalchemy import String
from sqlalchemy import Table
from sqlalchemy import Text
from sqlalchemy import text
from sqlalchemy import UniqueConstraint

from ... import autogenerate
from ... import util
from ...autogenerate import api
from ...ddl.base import _fk_spec
from ...migration import MigrationContext
from ...operations import ops
from ...testing import config
from ...testing import eq_
from ...testing.env import clear_staging_env
from ...testing.env import staging_env

names_in_this_test: Set[Any] = set()


@event.listens_for(Table, "after_parent_attach")
def new_table(table, parent):
    pass


def _default_include_object(obj, name, type_, reflected, compare_to):
    if type_ == "table":
        return name in names_in_this_test
    else:
        return True


_default_object_filters: Any = _default_include_object

_default_name_filters: Any = None


class ModelOne:
    __requires__ = ("unique_constraint_reflection",)

    schema: Any = None

    @classmethod
    def _get_db_schema(cls):
        pass

    @classmethod
    def _get_model_schema(cls):
        pass


class NamingConvModel:
    __requires__ = ("unique_constraint_reflection",)
    configure_opts = {"conv_all_constraint_names": True}
    naming_convention = {
        "ix": "ix_%(column_0_label)s",
        "uq": "uq_%(table_name)s_%(constraint_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    }

    @classmethod
    def _get_db_schema(cls):
        # database side - assume all constraints have a name that
        # we would assume here is a "db generated" name.  need to make
        # sure these all render with op.f().
        pass

    @classmethod
    def _get_model_schema(cls):
        pass


class _ComparesFKs:
    def _assert_fk_diff(
        self,
        diff,
        type_,
        source_table,
        source_columns,
        target_table,
        target_columns,
        name=None,
        conditional_name=None,
        source_schema=None,
        onupdate=None,
        ondelete=None,
        initially=None,
        deferrable=None,
    ):
        # the public API for ForeignKeyConstraint was not very rich
        # in 0.7, 0.8, so here we use the well-known but slightly
        # private API to get at its elements
        pass


class AutogenTest(_ComparesFKs):
    def _flatten_diffs(self, diffs):
        pass

    @classmethod
    def _get_bind(cls):
        pass

    configure_opts: Dict[Any, Any] = {}

    @classmethod
    def setup_class(cls):
        pass

    @classmethod
    def teardown_class(cls):
        pass

    def setUp(self):
        pass

    def tearDown(self):
        pass

    def _update_context(
        self, object_filters=None, name_filters=None, include_schemas=None
    ):
        pass


class AutogenFixtureTest(_ComparesFKs):

    @overload
    def _fixture(
        self,
        m1: MetaData,
        m2: MetaData,
        include_schemas=...,
        opts=...,
        object_filters=...,
        name_filters=...,
        *,
        return_ops: Literal[True],
        max_identifier_length=...,
    ) -> ops.UpgradeOps: ...

    @overload
    def _fixture(
        self,
        m1: MetaData,
        m2: MetaData,
        include_schemas=...,
        opts=...,
        object_filters=...,
        name_filters=...,
        *,
        return_ops: Literal[False] = ...,
        max_identifier_length=...,
    ) -> list[Any]: ...

    def _fixture(
        self,
        m1: MetaData,
        m2: MetaData,
        include_schemas=False,
        opts=None,
        object_filters=_default_object_filters,
        name_filters=_default_name_filters,
        return_ops: bool = False,
        max_identifier_length=None,
    ) -> ops.UpgradeOps | list[Any]:
        pass

    def setUp(self):
        pass

    def tearDown(self):
        pass
