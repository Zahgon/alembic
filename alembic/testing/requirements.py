from sqlalchemy.testing.requirements import Requirements

from alembic import util
from ..testing import exclusions


class SuiteRequirements(Requirements):
    @property
    def schemas(self):
        """Target database must support external schemas, and have one
        named 'test_schema'."""
        pass

    @property
    def autocommit_isolation(self):
        """target database should support 'AUTOCOMMIT' isolation level"""
        pass

    @property
    def materialized_views(self):
        """needed for sqlalchemy compat"""
        pass

    @property
    def unique_constraint_reflection(self):
        pass

    @property
    def sequences(self):
        """Target database must support SEQUENCEs."""
        pass

    @property
    def foreign_key_match(self):
        pass

    @property
    def foreign_key_constraint_reflection(self):
        pass

    @property
    def check_constraints_w_enforcement(self):
        """Target database must support check constraints
        and also enforce them."""
        pass

    @property
    def reflects_pk_names(self):
        pass

    @property
    def reflects_fk_options(self):
        pass

    @property
    def sqlalchemy_1x(self):
        pass

    @property
    def sqlalchemy_2(self):
        pass

    @property
    def asyncio(self):
        pass

    @property
    def comments(self):
        return exclusions.only_if(
            lambda config: config.db.dialect.supports_comments
        )

    @property
    def alter_column(self):
        return exclusions.open()

    @property
    def computed_columns(self):
        pass

    @property
    def computed_columns_warn_no_persisted(self):
        pass

    @property
    def autoincrement_on_composite_pk(self):
        pass

    @property
    def fk_ondelete_is_reflected(self):
        pass

    @property
    def fk_onupdate_is_reflected(self):
        pass

    @property
    def fk_onupdate(self):
        pass

    @property
    def fk_ondelete_restrict(self):
        pass

    @property
    def fk_onupdate_restrict(self):
        pass

    @property
    def fk_ondelete_noaction(self):
        pass

    @property
    def fk_initially(self):
        pass

    @property
    def fk_deferrable(self):
        pass

    @property
    def fk_deferrable_is_reflected(self):
        pass

    @property
    def fk_names(self):
        pass

    @property
    def foreign_key_name_reflection(self):
        pass

    @property
    def integer_subtype_comparisons(self):
        pass

    @property
    def no_name_normalize(self):
        pass

    @property
    def identity_columns(self):
        pass

    @property
    def identity_columns_alter(self):
        pass
