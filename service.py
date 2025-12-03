from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_database_connections(
    db: Session, raw_data: schemas.PostDatabaseConnections
):
    id: str = raw_data.id
    connection_name: str = raw_data.connection_name
    db_type: str = raw_data.db_type
    host: str = raw_data.host
    username: str = raw_data.username
    encrypted_password: str = raw_data.encrypted_password
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "host": host,
        "db_type": db_type,
        "username": username,
        "is_active": is_active,
        "created_at": created_at,
        "connection_name": connection_name,
        "encrypted_password": encrypted_password,
    }
    new_database_connections = models.DatabaseConnections(**record_to_be_added)
    db.add(new_database_connections)
    db.commit()
    db.refresh(new_database_connections)
    database_connections_inserted_record = new_database_connections.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "database_connections_inserted_record": database_connections_inserted_record
        },
    }
    return res


async def put_database_connections_id(
    db: Session, raw_data: schemas.PutDatabaseConnectionsId
):
    id: str = raw_data.id
    connection_name: str = raw_data.connection_name
    db_type: str = raw_data.db_type
    host: str = raw_data.host
    username: str = raw_data.username
    encrypted_password: str = raw_data.encrypted_password
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.DatabaseConnections)
    query = query.filter(and_(models.DatabaseConnections.id == id))
    database_connections_edited_record = query.first()

    if database_connections_edited_record:
        for key, value in {
            "id": id,
            "host": host,
            "db_type": db_type,
            "username": username,
            "is_active": is_active,
            "created_at": created_at,
            "connection_name": connection_name,
            "encrypted_password": encrypted_password,
        }.items():
            setattr(database_connections_edited_record, key, value)

        db.commit()
        db.refresh(database_connections_edited_record)

        database_connections_edited_record = (
            database_connections_edited_record.to_dict()
            if hasattr(database_connections_edited_record, "to_dict")
            else vars(database_connections_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "database_connections_edited_record": database_connections_edited_record
        },
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def post_audit_runs(db: Session, raw_data: schemas.PostAuditRuns):
    id: str = raw_data.id
    triggered_by_user_id: int = raw_data.triggered_by_user_id
    target_connection_id: str = raw_data.target_connection_id
    priority_level: str = raw_data.priority_level
    status: str = raw_data.status
    is_max_load_authorized: int = raw_data.is_max_load_authorized
    start_time: str = convert_to_datetime(raw_data.start_time)
    max_cpu_utilization_pct: float = raw_data.max_cpu_utilization_pct

    record_to_be_added = {
        "id": id,
        "status": status,
        "start_time": start_time,
        "priority_level": priority_level,
        "target_connection_id": target_connection_id,
        "triggered_by_user_id": triggered_by_user_id,
        "is_max_load_authorized": is_max_load_authorized,
        "max_cpu_utilization_pct": max_cpu_utilization_pct,
    }
    new_audit_runs = models.AuditRuns(**record_to_be_added)
    db.add(new_audit_runs)
    db.commit()
    db.refresh(new_audit_runs)
    audit_runs_inserted_record = new_audit_runs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_runs_inserted_record": audit_runs_inserted_record},
    }
    return res


async def put_audit_runs_id(db: Session, raw_data: schemas.PutAuditRunsId):
    id: str = raw_data.id
    triggered_by_user_id: int = raw_data.triggered_by_user_id
    target_connection_id: str = raw_data.target_connection_id
    priority_level: str = raw_data.priority_level
    status: str = raw_data.status
    is_max_load_authorized: int = raw_data.is_max_load_authorized
    start_time: str = convert_to_datetime(raw_data.start_time)
    max_cpu_utilization_pct: float = raw_data.max_cpu_utilization_pct

    query = db.query(models.AuditRuns)
    query = query.filter(and_(models.AuditRuns.id == id))
    audit_runs_edited_record = query.first()

    if audit_runs_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "start_time": start_time,
            "priority_level": priority_level,
            "target_connection_id": target_connection_id,
            "triggered_by_user_id": triggered_by_user_id,
            "is_max_load_authorized": is_max_load_authorized,
            "max_cpu_utilization_pct": max_cpu_utilization_pct,
        }.items():
            setattr(audit_runs_edited_record, key, value)

        db.commit()
        db.refresh(audit_runs_edited_record)

        audit_runs_edited_record = (
            audit_runs_edited_record.to_dict()
            if hasattr(audit_runs_edited_record, "to_dict")
            else vars(audit_runs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_runs_edited_record": audit_runs_edited_record},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {"role_name": role_name, "created_at": created_at}
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def delete_new_entry_records_id(db: Session, id: int):

    query = db.query(models.NewEntryRecords)
    query = query.filter(and_(models.NewEntryRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        new_entry_records_deleted = record_to_delete.to_dict()
    else:
        new_entry_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_entry_records_deleted": new_entry_records_deleted},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def get_schema_change_logs_id(db: Session, id: int):

    query = db.query(models.SchemaChangeLogs)
    query = query.filter(and_(models.SchemaChangeLogs.id == id))

    schema_change_logs_one = query.first()

    schema_change_logs_one = (
        (
            schema_change_logs_one.to_dict()
            if hasattr(schema_change_logs_one, "to_dict")
            else vars(schema_change_logs_one)
        )
        if schema_change_logs_one
        else schema_change_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schema_change_logs_one": schema_change_logs_one},
    }
    return res


async def post_schema_change_logs(db: Session, raw_data: schemas.PostSchemaChangeLogs):
    id: str = raw_data.id
    connection_id: str = raw_data.connection_id
    change_type: str = raw_data.change_type
    object_name: str = raw_data.object_name
    change_details: str = raw_data.change_details
    detected_at: str = convert_to_datetime(raw_data.detected_at)

    record_to_be_added = {
        "id": id,
        "change_type": change_type,
        "detected_at": detected_at,
        "object_name": object_name,
        "connection_id": connection_id,
        "change_details": change_details,
    }
    new_schema_change_logs = models.SchemaChangeLogs(**record_to_be_added)
    db.add(new_schema_change_logs)
    db.commit()
    db.refresh(new_schema_change_logs)
    schema_change_logs_inserted_record = new_schema_change_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "schema_change_logs_inserted_record": schema_change_logs_inserted_record
        },
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "role_id": role_id,
        "username": username,
        "is_active": is_active,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "role_id": role_id,
            "username": username,
            "is_active": is_active,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_schema_change_logs_id(db: Session, id: int):

    query = db.query(models.SchemaChangeLogs)
    query = query.filter(and_(models.SchemaChangeLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        schema_change_logs_deleted = record_to_delete.to_dict()
    else:
        schema_change_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schema_change_logs_deleted": schema_change_logs_deleted},
    }
    return res


async def post_new_entry_records(db: Session, raw_data: schemas.PostNewEntryRecords):
    id: str = raw_data.id
    audit_run_id: str = raw_data.audit_run_id
    schema_name: str = raw_data.schema_name
    table_name: str = raw_data.table_name
    entry_primary_key_value: str = raw_data.entry_primary_key_value
    entry_created_at: str = convert_to_datetime(raw_data.entry_created_at)
    raw_entry_data: str = raw_data.raw_entry_data
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "created_at": created_at,
        "table_name": table_name,
        "schema_name": schema_name,
        "audit_run_id": audit_run_id,
        "raw_entry_data": raw_entry_data,
        "entry_created_at": entry_created_at,
        "entry_primary_key_value": entry_primary_key_value,
    }
    new_new_entry_records = models.NewEntryRecords(**record_to_be_added)
    db.add(new_new_entry_records)
    db.commit()
    db.refresh(new_new_entry_records)
    new_entry_records_inserted_record = new_new_entry_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "new_entry_records_inserted_record": new_entry_records_inserted_record
        },
    }
    return res


async def put_new_entry_records_id(db: Session, raw_data: schemas.PutNewEntryRecordsId):
    id: str = raw_data.id
    audit_run_id: str = raw_data.audit_run_id
    schema_name: str = raw_data.schema_name
    table_name: str = raw_data.table_name
    entry_primary_key_value: str = raw_data.entry_primary_key_value
    entry_created_at: str = convert_to_datetime(raw_data.entry_created_at)
    raw_entry_data: str = raw_data.raw_entry_data
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.NewEntryRecords)
    query = query.filter(and_(models.NewEntryRecords.id == id))
    new_entry_records_edited_record = query.first()

    if new_entry_records_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "table_name": table_name,
            "schema_name": schema_name,
            "audit_run_id": audit_run_id,
            "raw_entry_data": raw_entry_data,
            "entry_created_at": entry_created_at,
            "entry_primary_key_value": entry_primary_key_value,
        }.items():
            setattr(new_entry_records_edited_record, key, value)

        db.commit()
        db.refresh(new_entry_records_edited_record)

        new_entry_records_edited_record = (
            new_entry_records_edited_record.to_dict()
            if hasattr(new_entry_records_edited_record, "to_dict")
            else vars(new_entry_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_entry_records_edited_record": new_entry_records_edited_record},
    }
    return res


async def get_audit_runs(db: Session):

    query = db.query(models.AuditRuns)

    audit_runs_all = query.all()
    audit_runs_all = (
        [new_data.to_dict() for new_data in audit_runs_all]
        if audit_runs_all
        else audit_runs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_runs_all": audit_runs_all},
    }
    return res


async def delete_database_connections_id(db: Session, id: int):

    query = db.query(models.DatabaseConnections)
    query = query.filter(and_(models.DatabaseConnections.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        database_connections_deleted = record_to_delete.to_dict()
    else:
        database_connections_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"database_connections_deleted": database_connections_deleted},
    }
    return res


async def get_new_entry_records(db: Session):

    query = db.query(models.NewEntryRecords)

    new_entry_records_all = query.all()
    new_entry_records_all = (
        [new_data.to_dict() for new_data in new_entry_records_all]
        if new_entry_records_all
        else new_entry_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_entry_records_all": new_entry_records_all},
    }
    return res


async def get_database_connections(db: Session):

    query = db.query(models.DatabaseConnections)

    database_connections_all = query.all()
    database_connections_all = (
        [new_data.to_dict() for new_data in database_connections_all]
        if database_connections_all
        else database_connections_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"database_connections_all": database_connections_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_database_connections_id(db: Session, id: int):

    query = db.query(models.DatabaseConnections)
    query = query.filter(and_(models.DatabaseConnections.id == id))

    database_connections_one = query.first()

    database_connections_one = (
        (
            database_connections_one.to_dict()
            if hasattr(database_connections_one, "to_dict")
            else vars(database_connections_one)
        )
        if database_connections_one
        else database_connections_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"database_connections_one": database_connections_one},
    }
    return res


async def delete_audit_runs_id(db: Session, id: int):

    query = db.query(models.AuditRuns)
    query = query.filter(and_(models.AuditRuns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        audit_runs_deleted = record_to_delete.to_dict()
    else:
        audit_runs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_runs_deleted": audit_runs_deleted},
    }
    return res


async def get_schema_change_logs(db: Session):

    query = db.query(models.SchemaChangeLogs)

    schema_change_logs_all = query.all()
    schema_change_logs_all = (
        [new_data.to_dict() for new_data in schema_change_logs_all]
        if schema_change_logs_all
        else schema_change_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schema_change_logs_all": schema_change_logs_all},
    }
    return res


async def put_schema_change_logs_id(
    db: Session, raw_data: schemas.PutSchemaChangeLogsId
):
    id: str = raw_data.id
    connection_id: str = raw_data.connection_id
    change_type: str = raw_data.change_type
    object_name: str = raw_data.object_name
    change_details: str = raw_data.change_details
    detected_at: str = convert_to_datetime(raw_data.detected_at)

    query = db.query(models.SchemaChangeLogs)
    query = query.filter(and_(models.SchemaChangeLogs.id == id))
    schema_change_logs_edited_record = query.first()

    if schema_change_logs_edited_record:
        for key, value in {
            "id": id,
            "change_type": change_type,
            "detected_at": detected_at,
            "object_name": object_name,
            "connection_id": connection_id,
            "change_details": change_details,
        }.items():
            setattr(schema_change_logs_edited_record, key, value)

        db.commit()
        db.refresh(schema_change_logs_edited_record)

        schema_change_logs_edited_record = (
            schema_change_logs_edited_record.to_dict()
            if hasattr(schema_change_logs_edited_record, "to_dict")
            else vars(schema_change_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"schema_change_logs_edited_record": schema_change_logs_edited_record},
    }
    return res


async def get_new_entry_records_id(db: Session, id: int):

    query = db.query(models.NewEntryRecords)
    query = query.filter(and_(models.NewEntryRecords.id == id))

    new_entry_records_one = query.first()

    new_entry_records_one = (
        (
            new_entry_records_one.to_dict()
            if hasattr(new_entry_records_one, "to_dict")
            else vars(new_entry_records_one)
        )
        if new_entry_records_one
        else new_entry_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_entry_records_one": new_entry_records_one},
    }
    return res


async def get_audit_runs_id(db: Session, id: int):

    query = db.query(models.AuditRuns)
    query = query.filter(and_(models.AuditRuns.id == id))

    audit_runs_one = query.first()

    audit_runs_one = (
        (
            audit_runs_one.to_dict()
            if hasattr(audit_runs_one, "to_dict")
            else vars(audit_runs_one)
        )
        if audit_runs_one
        else audit_runs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_runs_one": audit_runs_one},
    }
    return res
