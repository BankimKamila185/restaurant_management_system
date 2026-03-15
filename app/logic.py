from app.database.connection import get_db
import uuid

def validate_menu_items(item_ids):
    db = get_db()
    query = "MATCH (m:MenuItem) WHERE m.id IN $item_ids RETURN m"
    items = db.execute_query(query, {"item_ids": item_ids})
    
    if len(items) != len(item_ids):
        return False, "Some items not found"
        
    for item in items:
        if item['m']['availability_status'] != 'available' or item['m'].get('stock', 0) <= 0:
            return False, f"Item {item['m']['name']} is unavailable or out of stock"
            
    return True, items

def place_order_logic(table_id, items_input):
    db = get_db()
    
    # Check Table
    table_query = "MATCH (t:Table {id: $table_id}) RETURN t"
    table_res = db.execute_query(table_query, {"table_id": table_id})
    if not table_res:
        return {"error": "Table not found"}
    if table_res[0]['t']['status'] == 'occupied':
        return {"error": "Table is already occupied"}

    # Validate items
    item_ids = [item.menu_item_id for item in items_input]
    item_map = {item.menu_item_id: item.quantity for item in items_input}
    
    valid, result = validate_menu_items(item_ids)
    if not valid:
        return {"error": result}

    # Calculate Total and Create Order
    total_amount = 0
    for item_data in result:
        m = item_data['m']
        total_amount += m['price'] * item_map[m['id']]

    order_id = str(uuid.uuid4())
    
    # Cypher to create order, link items, link table, reduce stock, update table status
    cypher = """
    MATCH (t:Table {id: $table_id})
    SET t.status = 'occupied'
    CREATE (o:Order {id: $order_id, status: 'placed', total_amount: $total_amount, timestamp: datetime()})
    CREATE (o)-[:FOR_TABLE]->(t)
    WITH o
    UNWIND $items as item
    MATCH (m:MenuItem {id: item.id})
    SET m.stock = m.stock - item.quantity
    CREATE (o)-[r:CONTAINS {quantity: item.quantity, price_at_time: m.price}]->(m)
    RETURN o
    """
    
    params = {
        "table_id": table_id,
        "order_id": order_id,
        "total_amount": total_amount,
        "items": [{"id": k, "quantity": v} for k, v in item_map.items()]
    }
    
    db.execute_query(cypher, params)
    
    return {"id": order_id, "status": "placed", "total_amount": total_amount}

def process_payment_logic(order_id, amount):
    db = get_db()
    
    # Check Order
    order_query = "MATCH (o:Order {id: $order_id}) RETURN o"
    order_res = db.execute_query(order_query, {"order_id": order_id})
    if not order_res:
        return {"error": "Order not found"}
    
    payment_id = str(uuid.uuid4())
    
    # Logic: If payment is success (simplified here), complete order and free table
    cypher = """
    MATCH (o:Order {id: $order_id})-[:FOR_TABLE]->(t:Table)
    SET o.status = 'completed', t.status = 'available'
    CREATE (p:Payment {id: $payment_id, order_id: $order_id, amount: $amount, status: 'paid'})
    CREATE (p)-[:FOR_ORDER]->(o)
    RETURN p, o
    """
    
    params = {
        "order_id": order_id,
        "payment_id": payment_id,
        "amount": amount
    }
    
    db.execute_query(cypher, params)
    
    return {"id": payment_id, "status": "paid", "amount": amount}
