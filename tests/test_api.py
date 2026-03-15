from app.graphql.schema import schema
from app.database.connection import get_db

def test_mutations():
    # 1. Place an order for an available item
    mutation_place = """
    mutation {
      placeOrder(input: {
        tableId: "1",
        items: [{menuItemId: "1", quantity: 2}]
      }) {
        success
        message
        order { id status totalAmount }
      }
    }
    """
    
    print("Testing placeOrder...")
    result = schema.execute_sync(mutation_place)
    print(result.data)
    
    if result.data['placeOrder']['success']:
        order_id = result.data['placeOrder']['order']['id']
        
        # 2. Try to order an unavailable item (Chole Bhature id:10)
        mutation_fail = """
        mutation {
          placeOrder(input: {
            tableId: "2",
            items: [{menuItemId: "10", quantity: 1}]
          }) {
            success
            message
          }
        }
        """
        print("\nTesting unavailability validation...")
        result_fail = schema.execute_sync(mutation_fail)
        print(result_fail.data)
        
        # 3. Process payment
        mutation_pay = f"""
        mutation {{
          updatePayment(orderId: "{order_id}", amount: 520.0) {{
            success
            payment {{ id status amount }}
          }}
        }}
        """
        print("\nTesting updatePayment...")
        result_pay = schema.execute_sync(mutation_pay)
        print(result_pay.data)
        
    # 4. Check Order History
    query_history = """
    query {
      orderHistory { id status totalAmount }
    }
    """
    print("\nChecking Order History...")
    result_history = schema.execute_sync(query_history)
    print(result_history.data)

if __name__ == "__main__":
    test_mutations()
