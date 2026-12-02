from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import Select

from .schemas import PaginationMeta


async def paginate[I](
    session: AsyncSession,
    statement: Select[tuple[I]],
    *,
    limit: int = 10,
    offset: int = 0,
) -> tuple[list[I], PaginationMeta]:

    # Count total matching records
    count_statement = select(func.count()).select_from(
        statement.order_by(None).subquery()
    )

    total = await session.scalar(count_statement) or 0

    # Fetch records
    data_statement = statement.limit(limit).offset(offset)

    result = await session.scalars(data_statement)

    items: list[I] = list(result.unique().all())

    # Calculate metadata
    remaining = max(total - offset - len(items), 0)

    has_more = remaining > 0

    meta = PaginationMeta(
        total=total,
        remaining=remaining,
        has_more=has_more,
        next_offset=offset + limit if has_more else None,
        previous_offset=max(offset - limit, 0) if offset > 0 else None,
    )

    return items, meta
