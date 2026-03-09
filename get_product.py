import mysql.connector
import json

def get_product_by_id(product_id):
    try:
        connection = mysql.connector.connect(
            host = 'localhost',
            user = 'admin',
            password = 'psw123',
            database = 'challenge',
            port = 3307
        )

        cursor = connection.cursor(dictionary= True)


        command = '''
                    SELECT *
                    FROM products
                    WHERE id = %s
                '''
        cursor.execute(command, (product_id,))

        result = cursor.fetchone()

        cursor.close()
        connection.close()

        if result:
                result["price"] = float(result["price"])
                return json.dumps(result, indent=4)
        else:
                return json.dumps({"message": "Product not found"}, indent=4)
    except mysql.connector.Error as err:
        return json.dumps({"error": str(err)}, indent=4)

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


if __name__ == "__main__":
    product_id = int(input("Enter product id: "))
    product = get_product_by_id(product_id)
    print(product)