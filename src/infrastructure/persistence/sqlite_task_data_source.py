import json
import sqlite3
from datetime import datetime, date

from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.task_status import TaskStatus


class SQLiteTaskDataSource:
    """Gestiona las operaciones SQL de las tareas."""

    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection
        self._connection.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self) -> None:
        self._connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                due_date TEXT,
                estimated_hours REAL NOT NULL,
                tags TEXT NOT NULL,
                metadata TEXT NOT NULL
            )
            """
        )
        self._connection.commit()

    def insert(self, task: Task) -> int:
        cursor = self._connection.execute(
            """
            INSERT INTO tasks (title,
                               description,
                               priority,
                               status,
                               created_at,
                               due_date,
                               estimated_hours,
                               tags,
                               metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                task.title,
                task.description,
                task.priority.name,
                task.status.name,
                task.created_at.isoformat(),
                task.due_date.isoformat() if task.due_date else None,
                task.estimated_hours,
                json.dumps(list(task.tags)),
                json.dumps(task.metadata),
            ),
        )

        self._connection.commit()

        if cursor.lastrowid is None:
            raise RuntimeError("No se pudo obtener el ID de la tarea.")

        return cursor.lastrowid

    def update(self, task: Task) -> bool:
        cursor = self._connection.execute(
            """
            UPDATE tasks
            SET title           = ?,
                description     = ?,
                priority        = ?,
                status          = ?,
                due_date        = ?,
                estimated_hours = ?,
                tags            = ?,
                metadata        = ?
            WHERE id = ?
            """,
            (
                task.title,
                task.description,
                task.priority.name,
                task.status.name,
                task.due_date.isoformat() if task.due_date else None,
                task.estimated_hours,
                json.dumps(list(task.tags)),
                json.dumps(task.metadata),
                task.id,
            ),
        )

        self._connection.commit()
        return cursor.rowcount > 0

    def get_by_id(self, task_id: int) -> Task | None:
        cursor = self._connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return self._row_to_task(row)

    def get_all(self) -> list[Task]:
        cursor = self._connection.execute(
            "SELECT * FROM tasks"
        )
        rows = cursor.fetchall()
        return [self._row_to_task(row) for row in rows]

    def delete(self, task_id: int) -> bool:
        cursor = self._connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
        self._connection.commit()
        return cursor.rowcount > 0

    def _row_to_task(self, row: sqlite3.Row) -> Task:
        return Task(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            priority=Priority[row["priority"]],
            status=TaskStatus[row["status"]],
            created_at=datetime.fromisoformat(row["created_at"]),
            due_date=(
                date.fromisoformat(row["due_date"])
                if row["due_date"] is not None
                else None
            ),
            estimated_hours=row["estimated_hours"],
            tags=set(json.loads(row["tags"])),
            metadata=json.loads(row["metadata"]),
        )