import sys
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import User, Product
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_database():
    Base.metadata.create_all(bind=engine)
    
    db: Session = SessionLocal()
    
    try:
        existing_admin = db.query(User).filter(User.email == "admin@ecommerce.com").first()
        if existing_admin:
            print("Admin user already exists. Skipping user creation.")
        else:
            admin_user = User(
                email="admin@ecommerce.com",
                username="admin",
                hashed_password=pwd_context.hash("admin123"),
                is_admin=True
            )
            db.add(admin_user)
            db.commit()
            print("Admin user created successfully.")
        
        existing_products = db.query(Product).count()
        if existing_products > 0:
            print(f"Database already has {existing_products} products. Skipping product creation.")
        else:
            products = [
                Product(
                    name="Wireless Headphones",
                    description="Premium noise-cancelling wireless headphones with 30-hour battery life",
                    price=199.99,
                    category="Electronics",
                    image_url="https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80",
                    stock=50
                ),
                Product(
                    name="Smart Watch",
                    description="Fitness tracking smartwatch with heart rate monitor and GPS",
                    price=299.99,
                    category="Electronics",
                    image_url="https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80",
                    stock=35
                ),
                Product(
                    name="Laptop Stand",
                    description="Ergonomic aluminum laptop stand for better posture and comfort",
                    price=49.99,
                    category="Accessories",
                    image_url="https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&q=80",
                    stock=100
                ),
                Product(
                    name="Wireless Mouse",
                    description="Ergonomic wireless mouse with precision tracking and long battery life",
                    price=39.99,
                    category="Accessories",
                    image_url="https://images.unsplash.com/photo-1527814050087-3793815479db?w=500&q=80",
                    stock=75
                ),
                Product(
                    name="USB-C Hub",
                    description="7-in-1 USB-C hub with HDMI, USB 3.0, and SD card reader",
                    price=59.99,
                    category="Accessories",
                    image_url="https://images.unsplash.com/photo-1625948515291-69613efd103f?w=500&q=80",
                    stock=60
                ),
                Product(
                    name="Bluetooth Speaker",
                    description="Portable waterproof Bluetooth speaker with 12-hour battery",
                    price=89.99,
                    category="Electronics",
                    image_url="https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=500&q=80",
                    stock=45
                ),
            ]
            
            db.add_all(products)
            db.commit()
            print(f"Successfully created {len(products)} sample products.")
        
        print("\nDatabase initialization complete!")
        print("Admin credentials: admin@ecommerce.com / admin123")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
        sys.exit(1)
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
