from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Roles(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_name = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_id = Column(Integer, primary_key=False )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class DatabaseConnections(Base):
    __tablename__ = 'database_connections'
    id = Column(String, primary_key=True )
    connection_name = Column(String, primary_key=False )
    db_type = Column(String, primary_key=False )
    host = Column(String, primary_key=False )
    username = Column(String, primary_key=False )
    encrypted_password = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class AuditRuns(Base):
    __tablename__ = 'audit_runs'
    id = Column(String, primary_key=True )
    triggered_by_user_id = Column(Integer, primary_key=False )
    target_connection_id = Column(String, primary_key=False )
    priority_level = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_max_load_authorized = Column(Integer, primary_key=False )
    start_time = Column(DateTime, primary_key=False )
    max_cpu_utilization_pct = Column(Float, primary_key=False )


class NewEntryRecords(Base):
    __tablename__ = 'new_entry_records'
    id = Column(String, primary_key=True )
    audit_run_id = Column(String, primary_key=False )
    schema_name = Column(String, primary_key=False )
    table_name = Column(String, primary_key=False )
    entry_primary_key_value = Column(String, primary_key=False )
    entry_created_at = Column(DateTime, primary_key=False )
    raw_entry_data = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class SchemaChangeLogs(Base):
    __tablename__ = 'schema_change_logs'
    id = Column(String, primary_key=True )
    connection_id = Column(String, primary_key=False )
    change_type = Column(String, primary_key=False )
    object_name = Column(String, primary_key=False )
    change_details = Column(String, primary_key=False )
    detected_at = Column(DateTime, primary_key=False )


