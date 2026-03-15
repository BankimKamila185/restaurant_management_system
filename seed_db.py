from app.database.connection import get_db
import uuid

def seed_data():
    db = get_db()
    
    # Delete existing data for a clean start (optional, careful in prod)
    # db.execute_query("MATCH (n) DETACH DELETE n")
    
    # Seed Tables
    tables = [
        {"id": "1", "table_number": 1, "capacity": 2, "status": "available"},
        {"id": "2", "table_number": 2, "capacity": 4, "status": "available"},
        {"id": "3", "table_number": 3, "capacity": 6, "status": "available"}
    ]
    
    for table in tables:
        db.execute_query("""
            MERGE (t:Table {id: $id})
            SET t.table_number = $table_number, t.capacity = $capacity, t.status = $status
        """, table)
        
    # Seed Menu Items
    menu_items = [
        {"id": "1", "name": "Paneer Butter Masala", "category": "Main Course", "price": 260.0, "availability_status": "available", "stock": 50},
        {"id": "2", "name": "Butter Naan", "category": "Bread", "price": 40.0, "availability_status": "available", "stock": 50},
        {"id": "3", "name": "Garlic Naan", "category": "Bread", "price": 50.0, "availability_status": "available", "stock": 50},
        {"id": "4", "name": "Chicken Biryani", "category": "Main Course", "price": 320.0, "availability_status": "available", "stock": 50},
        {"id": "5", "name": "Veg Biryani", "category": "Main Course", "price": 220.0, "availability_status": "available", "stock": 50},
        {"id": "6", "name": "Masala Dosa", "category": "South Indian", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "7", "name": "Plain Dosa", "category": "South Indian", "price": 90.0, "availability_status": "available", "stock": 50},
        {"id": "8", "name": "Idli Sambar", "category": "South Indian", "price": 80.0, "availability_status": "available", "stock": 50},
        {"id": "9", "name": "Medu Vada", "category": "South Indian", "price": 70.0, "availability_status": "available", "stock": 50},
        {"id": "10", "name": "Chole Bhature", "category": "North Indian", "price": 150.0, "availability_status": "unavailable", "stock": 50},
        {"id": "11", "name": "Rajma Chawal", "category": "North Indian", "price": 140.0, "availability_status": "available", "stock": 50},
        {"id": "12", "name": "Dal Tadka", "category": "Main Course", "price": 180.0, "availability_status": "available", "stock": 50},
        {"id": "13", "name": "Dal Makhani", "category": "Main Course", "price": 210.0, "availability_status": "available", "stock": 50},
        {"id": "14", "name": "Paneer Tikka", "category": "Starter", "price": 260.0, "availability_status": "available", "stock": 50},
        {"id": "15", "name": "Tandoori Chicken", "category": "Starter", "price": 350.0, "availability_status": "available", "stock": 50},
        {"id": "16", "name": "Chicken Tikka", "category": "Starter", "price": 300.0, "availability_status": "available", "stock": 50},
        {"id": "17", "name": "Fish Fry", "category": "Starter", "price": 280.0, "availability_status": "available", "stock": 50},
        {"id": "18", "name": "Veg Manchurian", "category": "Chinese", "price": 170.0, "availability_status": "available", "stock": 50},
        {"id": "19", "name": "Chicken Manchurian", "category": "Chinese", "price": 220.0, "availability_status": "available", "stock": 50},
        {"id": "20", "name": "Veg Fried Rice", "category": "Chinese", "price": 180.0, "availability_status": "available", "stock": 50},
        {"id": "21", "name": "Chicken Fried Rice", "category": "Chinese", "price": 220.0, "availability_status": "available", "stock": 50},
        {"id": "22", "name": "Hakka Noodles", "category": "Chinese", "price": 160.0, "availability_status": "available", "stock": 50},
        {"id": "23", "name": "Chicken Noodles", "category": "Chinese", "price": 200.0, "availability_status": "available", "stock": 50},
        {"id": "24", "name": "Paneer Fried Rice", "category": "Chinese", "price": 200.0, "availability_status": "available", "stock": 50},
        {"id": "25", "name": "Veg Spring Roll", "category": "Starter", "price": 150.0, "availability_status": "available", "stock": 50},
        {"id": "26", "name": "Chicken Spring Roll", "category": "Starter", "price": 190.0, "availability_status": "available", "stock": 50},
        {"id": "27", "name": "Aloo Paratha", "category": "Bread", "price": 90.0, "availability_status": "available", "stock": 50},
        {"id": "28", "name": "Gobi Paratha", "category": "Bread", "price": 95.0, "availability_status": "available", "stock": 50},
        {"id": "29", "name": "Paneer Paratha", "category": "Bread", "price": 110.0, "availability_status": "available", "stock": 50},
        {"id": "30", "name": "Tandoori Roti", "category": "Bread", "price": 30.0, "availability_status": "available", "stock": 50},
        {"id": "31", "name": "Jeera Rice", "category": "Rice", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "32", "name": "Steam Rice", "category": "Rice", "price": 100.0, "availability_status": "available", "stock": 50},
        {"id": "33", "name": "Veg Pulao", "category": "Rice", "price": 180.0, "availability_status": "available", "stock": 50},
        {"id": "34", "name": "Chicken Pulao", "category": "Rice", "price": 220.0, "availability_status": "available", "stock": 50},
        {"id": "35", "name": "Paneer Pulao", "category": "Rice", "price": 200.0, "availability_status": "available", "stock": 50},
        {"id": "36", "name": "Kadai Paneer", "category": "Main Course", "price": 240.0, "availability_status": "available", "stock": 50},
        {"id": "37", "name": "Shahi Paneer", "category": "Main Course", "price": 250.0, "availability_status": "available", "stock": 50},
        {"id": "38", "name": "Matar Paneer", "category": "Main Course", "price": 220.0, "availability_status": "available", "stock": 50},
        {"id": "39", "name": "Aloo Gobi", "category": "Main Course", "price": 180.0, "availability_status": "available", "stock": 50},
        {"id": "40", "name": "Bhindi Masala", "category": "Main Course", "price": 190.0, "availability_status": "available", "stock": 50},
        {"id": "41", "name": "Chicken Curry", "category": "Main Course", "price": 300.0, "availability_status": "available", "stock": 50},
        {"id": "42", "name": "Butter Chicken", "category": "Main Course", "price": 340.0, "availability_status": "available", "stock": 50},
        {"id": "43", "name": "Egg Curry", "category": "Main Course", "price": 200.0, "availability_status": "available", "stock": 50},
        {"id": "44", "name": "Fish Curry", "category": "Main Course", "price": 320.0, "availability_status": "available", "stock": 50},
        {"id": "45", "name": "Prawn Masala", "category": "Main Course", "price": 360.0, "availability_status": "available", "stock": 50},
        {"id": "46", "name": "Veg Thali", "category": "Combo", "price": 220.0, "availability_status": "available", "stock": 50},
        {"id": "47", "name": "Non Veg Thali", "category": "Combo", "price": 320.0, "availability_status": "available", "stock": 50},
        {"id": "48", "name": "Mini Thali", "category": "Combo", "price": 150.0, "availability_status": "available", "stock": 50},
        {"id": "49", "name": "Gulab Jamun", "category": "Dessert", "price": 90.0, "availability_status": "available", "stock": 50},
        {"id": "50", "name": "Rasgulla", "category": "Dessert", "price": 80.0, "availability_status": "available", "stock": 50},
        {"id": "51", "name": "Rasmalai", "category": "Dessert", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "52", "name": "Kheer", "category": "Dessert", "price": 100.0, "availability_status": "available", "stock": 50},
        {"id": "53", "name": "Ice Cream Vanilla", "category": "Dessert", "price": 70.0, "availability_status": "available", "stock": 50},
        {"id": "54", "name": "Ice Cream Chocolate", "category": "Dessert", "price": 80.0, "availability_status": "available", "stock": 50},
        {"id": "55", "name": "Ice Cream Strawberry", "category": "Dessert", "price": 80.0, "availability_status": "available", "stock": 50},
        {"id": "56", "name": "Mango Lassi", "category": "Beverage", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "57", "name": "Sweet Lassi", "category": "Beverage", "price": 100.0, "availability_status": "available", "stock": 50},
        {"id": "58", "name": "Salted Lassi", "category": "Beverage", "price": 90.0, "availability_status": "available", "stock": 50},
        {"id": "59", "name": "Masala Chaas", "category": "Beverage", "price": 70.0, "availability_status": "available", "stock": 50},
        {"id": "60", "name": "Cold Coffee", "category": "Beverage", "price": 140.0, "availability_status": "available", "stock": 50},
        {"id": "61", "name": "Hot Coffee", "category": "Beverage", "price": 90.0, "availability_status": "available", "stock": 50},
        {"id": "62", "name": "Masala Chai", "category": "Beverage", "price": 40.0, "availability_status": "available", "stock": 50},
        {"id": "63", "name": "Green Tea", "category": "Beverage", "price": 60.0, "availability_status": "available", "stock": 50},
        {"id": "64", "name": "Lemon Tea", "category": "Beverage", "price": 70.0, "availability_status": "available", "stock": 50},
        {"id": "65", "name": "Fresh Lime Soda", "category": "Beverage", "price": 80.0, "availability_status": "available", "stock": 50},
        {"id": "66", "name": "Orange Juice", "category": "Beverage", "price": 100.0, "availability_status": "available", "stock": 50},
        {"id": "67", "name": "Apple Juice", "category": "Beverage", "price": 110.0, "availability_status": "available", "stock": 50},
        {"id": "68", "name": "Pineapple Juice", "category": "Beverage", "price": 110.0, "availability_status": "available", "stock": 50},
        {"id": "69", "name": "Water Bottle", "category": "Beverage", "price": 20.0, "availability_status": "available", "stock": 50},
        {"id": "70", "name": "Mineral Water", "category": "Beverage", "price": 30.0, "availability_status": "available", "stock": 50},
        {"id": "71", "name": "Veg Sandwich", "category": "Fast Food", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "72", "name": "Grilled Sandwich", "category": "Fast Food", "price": 150.0, "availability_status": "available", "stock": 50},
        {"id": "73", "name": "Cheese Sandwich", "category": "Fast Food", "price": 140.0, "availability_status": "available", "stock": 50},
        {"id": "74", "name": "Veg Burger", "category": "Fast Food", "price": 130.0, "availability_status": "available", "stock": 50},
        {"id": "75", "name": "Chicken Burger", "category": "Fast Food", "price": 160.0, "availability_status": "available", "stock": 50},
        {"id": "76", "name": "French Fries", "category": "Fast Food", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "77", "name": "Peri Peri Fries", "category": "Fast Food", "price": 140.0, "availability_status": "available", "stock": 50},
        {"id": "78", "name": "Cheese Pizza", "category": "Fast Food", "price": 220.0, "availability_status": "available", "stock": 50},
        {"id": "79", "name": "Veg Pizza", "category": "Fast Food", "price": 200.0, "availability_status": "available", "stock": 50},
        {"id": "80", "name": "Chicken Pizza", "category": "Fast Food", "price": 260.0, "availability_status": "available", "stock": 50},
        {"id": "81", "name": "Paneer Pizza", "category": "Fast Food", "price": 240.0, "availability_status": "available", "stock": 50},
        {"id": "82", "name": "Margherita Pizza", "category": "Fast Food", "price": 180.0, "availability_status": "available", "stock": 50},
        {"id": "83", "name": "Farmhouse Pizza", "category": "Fast Food", "price": 250.0, "availability_status": "available", "stock": 50},
        {"id": "84", "name": "Tandoori Paneer Pizza", "category": "Fast Food", "price": 270.0, "availability_status": "available", "stock": 50},
        {"id": "85", "name": "Chicken Sausage Pizza", "category": "Fast Food", "price": 280.0, "availability_status": "available", "stock": 50},
        {"id": "86", "name": "Veg Momos", "category": "Starter", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "87", "name": "Chicken Momos", "category": "Starter", "price": 150.0, "availability_status": "available", "stock": 50},
        {"id": "88", "name": "Fried Momos", "category": "Starter", "price": 160.0, "availability_status": "available", "stock": 50},
        {"id": "89", "name": "Paneer Momos", "category": "Starter", "price": 150.0, "availability_status": "available", "stock": 50},
        {"id": "90", "name": "Chocolate Brownie", "category": "Dessert", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "91", "name": "Chocolate Cake", "category": "Dessert", "price": 150.0, "availability_status": "available", "stock": 50},
        {"id": "92", "name": "Black Forest Cake", "category": "Dessert", "price": 160.0, "availability_status": "available", "stock": 50},
        {"id": "93", "name": "Red Velvet Cake", "category": "Dessert", "price": 180.0, "availability_status": "available", "stock": 50},
        {"id": "94", "name": "Fruit Salad", "category": "Dessert", "price": 110.0, "availability_status": "available", "stock": 50},
        {"id": "95", "name": "Falooda", "category": "Dessert", "price": 140.0, "availability_status": "available", "stock": 50},
        {"id": "96", "name": "Kulfi", "category": "Dessert", "price": 90.0, "availability_status": "available", "stock": 50},
        {"id": "97", "name": "Paan Ice Cream", "category": "Dessert", "price": 120.0, "availability_status": "available", "stock": 50},
        {"id": "98", "name": "Badam Milk", "category": "Beverage", "price": 100.0, "availability_status": "available", "stock": 50},
        {"id": "99", "name": "Rose Milk", "category": "Beverage", "price": 90.0, "availability_status": "available", "stock": 50},
        {"id": "100", "name": "Tender Coconut Water", "category": "Beverage", "price": 60.0, "availability_status": "available", "stock": 50},
    ]
    
    for item in menu_items:
        db.execute_query("""
            MERGE (m:MenuItem {id: $id})
            SET m.name = $name, m.category = $category, m.price = $price, 
                m.availability_status = $availability_status, m.stock = $stock
        """, item)
        
    print(f"Database seeded with {len(menu_items)} items successfully!")

if __name__ == "__main__":
    seed_data()
