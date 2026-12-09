from sqlalchemy import insert, update, delete, select
from create_tables import invoices_table

class InvoicesManagement:

    def __init__(self, db):
        self.engine = db.engine

    def create_new_invoice(self, user_id_input, fruit_id_input, quantity_input, price_input, invoices_date_input, conn):
        try:
            query = (insert(invoices_table).values(user_id = user_id_input, fruit_id = fruit_id_input, quantity = quantity_input, price = price_input, invoices_date = invoices_date_input).returning(invoices_table.c.id))
            result = conn.execute(query)

            invoices_id = result.scalar_one()

            return invoices_id

        except Exception as e:
            return f"Database_error: {e}"

    def modify_invoice(self, id_input, user_id_input, fruit_id_input, quantity_input, price_input, invoices_date_input, conn):
        try:
            query = (update(invoices_table).where(invoices_table.c.id == id_input).values(user_id = user_id_input, fruit_id = fruit_id_input, quantity = quantity_input, price = price_input, invoices_date = invoices_date_input))
            result = conn.execute(query)
            if result.rowcount == 0:
                return "invoices_not_found"

            return "invoices_modified"

        except Exception as e:
            return f"Database_error: {e}"

    def dele_invoice(self, id_input):
        try:
            query = delete(invoices_table).where(invoices_table.c.id == id_input)
            with self.engine.connect() as conn:
                result = conn.execute(query)
                conn.commit()

                if result.rowcount == 0:
                    return "invoices_not_found"

                return "invoices_deleted"

        except Exception as e:
            return f"Database_error: {e}"

    def select_invoices(self, id_input, user_id=None):
        try:
            query = select(
            invoices_table.c.id,
            invoices_table.c.user_id,
            invoices_table.c.fruit_id,
            invoices_table.c.quantity,
            invoices_table.c.price,
            invoices_table.c.invoices_date
        ).where(invoices_table.c.id == id_input)

            if user_id is not None:
                query = query.where(
                    invoices_table.c.user_id == user_id
                )

            with self.engine.connect() as conn:
                
                result = conn.execute(query).fetchall()

                if not result:
                    return "invoices_not_found"

                invoices = [
                    dict(row._mapping)
                    for row in result
                ]

                return invoices

        except Exception as e:
            print("Databse_error", e)
            return f"Database_error: {e}"

    def select_all_invoices(self, user_id=None):
        try:
            query = select(
                invoices_table.c.id,
                invoices_table.c.user_id,
                invoices_table.c.fruit_id,
                invoices_table.c.quantity,
                invoices_table.c.price,
                invoices_table.c.invoices_date
                )

            if user_id is not None:
                query = query.where(
                    invoices_table.c.user_id == user_id
                )

            with self.engine.connect() as conn:

                result = conn.execute(query).fetchall()

                invoices = [
                    dict(row._mapping)
                    for row in result
                ]

                return invoices

        except Exception as e:
            print (f"Error selecting invoices: {e}")
            return None