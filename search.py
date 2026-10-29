from sqlalchemy import text

from database import get_session


def search(query_embedding, limit=10):

    session = get_session()

    sql = text("""
        SELECT
            p.external_id,
            te.postcard_id,
            te.embedding <=> CAST(:embedding AS vector) AS distance
        FROM text_embeddings te
        JOIN postcards p
            ON p.id = te.postcard_id
        ORDER BY
            te.embedding <=> CAST(:embedding AS vector)
        LIMIT :limit
    """)

    result = session.execute(
        sql,
        {
            "embedding": str(query_embedding),
            "limit": limit
        }
    )

    rows = []

    for row in result:
        rows.append(
            {
                "external_id": row.external_id,
                "distance": float(row.distance)
            }
        )

    session.close()

    return rows