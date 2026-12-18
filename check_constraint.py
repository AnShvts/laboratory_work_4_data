import os
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError

engine = create_engine(os.environ["DATABASE_URL"])

with engine.connect() as conn:
    product_id, before = conn.execute(
        text("SELECT id, stock FROM products ORDER BY id LIMIT 1")
    ).one()

    print("Остаток до изменения:", before)

    try:
        conn.execute(
            text("UPDATE products SET stock = -1 WHERE id = :id"),
            {"id": product_id}
        )
    except IntegrityError as exc:
        conn.rollback()

        if exc.orig.diag.constraint_name != "ck_products_stock_nonnegative":
            raise

        print("База данных отклонила отрицательный остаток")
        print("Транзакция отменена")
    else:
        conn.rollback()
        raise RuntimeError("Ограничение не сработало")

    after = conn.execute(
        text("SELECT stock FROM products WHERE id = :id"),
        {"id": product_id}
    ).scalar_one()

    print("Остаток после отката:", after)

    assert before == after
    print("Проверка пройдена: данные сохранены")