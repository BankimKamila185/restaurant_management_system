import strawberry
from typing import List, Optional
import uuid
from app.logic import place_order_logic, process_payment_logic
from app.database.connection import get_db

@strawberry.type
class Table:
    id: str
    table_number: int
    capacity: int
    status: str

@strawberry.type
class MenuItem:
    id: str
    name: str
    category: str
    price: float
    availability_status: str
    stock: int

@strawberry.type
class OrderItem:
    id: str
    order_id: str
    menu_item_id: str
    quantity: int
    price_at_time: float
    menu_item: Optional[MenuItem] = None

@strawberry.type
class Order:
    id: str
    table_id: str
    status: str
    total_amount: float
    items: List[OrderItem]

@strawberry.type
class Payment:
    id: str
    order_id: str
    amount: float
    status: str

@strawberry.input
class OrderItemInput:
    menu_item_id: str
    quantity: int

@strawberry.input
class PlaceOrderInput:
    table_id: str
    items: Optional[List[OrderItemInput]] = None

@strawberry.type
class MutationResponse:
    success: bool
    message: Optional[str] = None
    order: Optional[Order] = None
    payment: Optional[Payment] = None

@strawberry.type
class Query:
    @strawberry.field
    def menu_items(self) -> List[MenuItem]:
        db = get_db()
        res = db.execute_query("MATCH (m:MenuItem) RETURN m {.*} as item_data")
        return [MenuItem(**r['item_data']) for r in res]

    @strawberry.field
    def tables(self) -> List[Table]:
        db = get_db()
        res = db.execute_query("MATCH (t:Table) RETURN t {.*} as table_data")
        return [Table(**r['table_data']) for r in res]

    @strawberry.field
    def order_history(self) -> List[Order]:
        db = get_db()
        # Using map projections {.*} to return plain dictionaries of properties
        res = db.execute_query("""
            MATCH (o:Order)-[:FOR_TABLE]->(t:Table)
            RETURN o {.*, table_id: t.id} as order_data
            ORDER BY o.timestamp DESC
        """)
        orders = []
        for r in res:
            o_data = r['order_data']
            # Get items and their linked menu items with map projection
            items_res = db.execute_query("""
                MATCH (o:Order {id: $order_id})-[rel:CONTAINS]->(m:MenuItem)
                RETURN rel {.*, menu_item_id: m.id} as rel_data, m {.*} as item_data
            """, {"order_id": o_data['id']})
            
            items = []
            for ir in items_res:
                rel_data = ir['rel_data']
                item_data = ir['item_data']
                
                menu_item = MenuItem(
                    id=item_data['id'],
                    name=item_data['name'],
                    category=item_data['category'],
                    price=item_data['price'],
                    availability_status=item_data['availability_status'],
                    stock=item_data['stock']
                )
                
                items.append(OrderItem(
                    id=str(uuid.uuid4()),
                    order_id=o_data['id'],
                    menu_item_id=rel_data['menu_item_id'],
                    quantity=rel_data['quantity'],
                    price_at_time=rel_data['price_at_time'],
                    menu_item=menu_item
                ))
            
            orders.append(Order(
                id=o_data['id'],
                table_id=o_data['table_id'],
                status=o_data['status'],
                total_amount=o_data['total_amount'],
                items=items
            ))
        return orders

@strawberry.type
class Mutation:
    @strawberry.mutation
    def reset_table(self, table_id: str) -> MutationResponse:
        db = get_db()
        db.execute_query("MATCH (t:Table {id: $table_id}) SET t.status = 'available'", {"table_id": table_id})
        return MutationResponse(success=True, message=f"Table {table_id} is now available.")

    @strawberry.mutation
    def place_order(self, input: PlaceOrderInput) -> MutationResponse:
        items = input.items or []
        res = place_order_logic(input.table_id, items)
        if "error" in res:
            return MutationResponse(success=False, message=res["error"])
        
        order = Order(
            id=res["id"], 
            table_id=input.table_id,
            status=res["status"], 
            total_amount=res["total_amount"],
            items=[] # We can populate this if needed, but for MutationResponse, the image's example only asks for id and status.
        )
        return MutationResponse(success=True, order=order)

    @strawberry.mutation
    def update_payment(self, order_id: str, amount: float) -> MutationResponse:
        res = process_payment_logic(order_id, amount)
        if "error" in res:
            return MutationResponse(success=False, message=res["error"])
        
        payment = Payment(id=res["id"], order_id=order_id, amount=res["amount"], status=res["status"])
        return MutationResponse(success=True, payment=payment)

schema = strawberry.Schema(query=Query, mutation=Mutation)
