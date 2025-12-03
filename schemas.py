from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class DatabaseConnections(BaseModel):
    id: str
    connection_name: Optional[str]=None
    db_type: Optional[str]=None
    host: Optional[str]=None
    username: Optional[str]=None
    encrypted_password: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadDatabaseConnections(BaseModel):
    id: str
    connection_name: Optional[str]=None
    db_type: Optional[str]=None
    host: Optional[str]=None
    username: Optional[str]=None
    encrypted_password: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AuditRuns(BaseModel):
    id: str
    triggered_by_user_id: Optional[int]=None
    target_connection_id: Optional[str]=None
    priority_level: Optional[str]=None
    status: Optional[str]=None
    is_max_load_authorized: Optional[int]=None
    start_time: Optional[Any]=None
    max_cpu_utilization_pct: Optional[float]=None


class ReadAuditRuns(BaseModel):
    id: str
    triggered_by_user_id: Optional[int]=None
    target_connection_id: Optional[str]=None
    priority_level: Optional[str]=None
    status: Optional[str]=None
    is_max_load_authorized: Optional[int]=None
    start_time: Optional[Any]=None
    max_cpu_utilization_pct: Optional[float]=None
    class Config:
        from_attributes = True


class NewEntryRecords(BaseModel):
    id: str
    audit_run_id: Optional[str]=None
    schema_name: Optional[str]=None
    table_name: Optional[str]=None
    entry_primary_key_value: Optional[str]=None
    entry_created_at: Optional[Any]=None
    raw_entry_data: Optional[str]=None
    created_at: Optional[Any]=None


class ReadNewEntryRecords(BaseModel):
    id: str
    audit_run_id: Optional[str]=None
    schema_name: Optional[str]=None
    table_name: Optional[str]=None
    entry_primary_key_value: Optional[str]=None
    entry_created_at: Optional[Any]=None
    raw_entry_data: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class SchemaChangeLogs(BaseModel):
    id: str
    connection_id: Optional[str]=None
    change_type: Optional[str]=None
    object_name: Optional[str]=None
    change_details: Optional[str]=None
    detected_at: Optional[Any]=None


class ReadSchemaChangeLogs(BaseModel):
    id: str
    connection_id: Optional[str]=None
    change_type: Optional[str]=None
    object_name: Optional[str]=None
    change_details: Optional[str]=None
    detected_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostDatabaseConnections(BaseModel):
    id: str = Field(..., max_length=100)
    connection_name: Optional[str]=None
    db_type: Optional[str]=None
    host: Optional[str]=None
    username: Optional[str]=None
    encrypted_password: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDatabaseConnectionsId(BaseModel):
    id: str = Field(..., max_length=100)
    connection_name: Optional[str]=None
    db_type: Optional[str]=None
    host: Optional[str]=None
    username: Optional[str]=None
    encrypted_password: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: int = Field(...)
    role_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAuditRuns(BaseModel):
    id: str = Field(..., max_length=100)
    triggered_by_user_id: Optional[int]=None
    target_connection_id: Optional[str]=None
    priority_level: Optional[str]=None
    status: Optional[str]=None
    is_max_load_authorized: Optional[int]=None
    start_time: Optional[str]=None
    max_cpu_utilization_pct: Optional[Any]=None

    class Config:
        from_attributes = True



class PutAuditRunsId(BaseModel):
    id: str = Field(..., max_length=100)
    triggered_by_user_id: Optional[int]=None
    target_connection_id: Optional[str]=None
    priority_level: Optional[str]=None
    status: Optional[str]=None
    is_max_load_authorized: Optional[int]=None
    start_time: Optional[str]=None
    max_cpu_utilization_pct: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSchemaChangeLogs(BaseModel):
    id: str = Field(..., max_length=100)
    connection_id: Optional[str]=None
    change_type: Optional[str]=None
    object_name: Optional[str]=None
    change_details: Optional[str]=None
    detected_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNewEntryRecords(BaseModel):
    id: str = Field(..., max_length=100)
    audit_run_id: Optional[str]=None
    schema_name: Optional[str]=None
    table_name: Optional[str]=None
    entry_primary_key_value: Optional[str]=None
    entry_created_at: Optional[str]=None
    raw_entry_data: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNewEntryRecordsId(BaseModel):
    id: str = Field(..., max_length=100)
    audit_run_id: Optional[str]=None
    schema_name: Optional[str]=None
    table_name: Optional[str]=None
    entry_primary_key_value: Optional[str]=None
    entry_created_at: Optional[str]=None
    raw_entry_data: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSchemaChangeLogsId(BaseModel):
    id: str = Field(..., max_length=100)
    connection_id: Optional[str]=None
    change_type: Optional[str]=None
    object_name: Optional[str]=None
    change_details: Optional[str]=None
    detected_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRolesIdQueryParams(BaseModel):
    """Query parameter validation for get_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNewEntryRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_new_entry_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRolesIdQueryParams(BaseModel):
    """Query parameter validation for delete_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSchemaChangeLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_schema_change_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSchemaChangeLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_schema_change_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDatabaseConnectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_database_connections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDatabaseConnectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_database_connections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAuditRunsIdQueryParams(BaseModel):
    """Query parameter validation for delete_audit_runs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNewEntryRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_new_entry_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAuditRunsIdQueryParams(BaseModel):
    """Query parameter validation for get_audit_runs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
